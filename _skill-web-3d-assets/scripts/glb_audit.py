"""Dependency-free GLB audit: structure counts and delivery budget checks.

Usage:
  python glb_audit.py model.glb [--profile product|scene] [--max-mb N] [--max-tris N]
                       [--max-draw-calls N] [--out report.json]

Reads only the GLB header and JSON chunk with the Python standard library.
Exit codes: 0 = no failed check; 2 = at least one failed check; 1 = file unreadable.
Measurements are upper bounds from the file structure. This script does not prove
visual quality, correctness (use glTF-Validator), runtime performance, or licence clearance.
"""
import argparse
import json
import struct
import sys
from pathlib import Path

MIB = 1024 * 1024
PROFILES = {
    # Khronos 3D Commerce targets as defaults for a single product model
    "product": {"mb_warn": 3.0, "mb_fail": 5.0, "tris_warn": 150_000, "tris_fail": 250_000,
                "draw_warn": 20, "draw_fail": 100},
    # Larger scene or world: starting points only
    "scene": {"mb_warn": 15.0, "mb_fail": 40.0, "tris_warn": 1_000_000, "tris_fail": 3_000_000,
              "draw_warn": 150, "draw_fail": 500},
}


def read_glb(path):
    data = Path(path).read_bytes()
    if len(data) < 20 or data[:4] != b"glTF":
        raise ValueError("not a GLB file (missing glTF magic)")
    version, total = struct.unpack_from("<II", data, 4)
    if version != 2:
        raise ValueError(f"unsupported GLB version {version} (only glTF 2.0 supported)")
    if total != len(data):
        raise ValueError(f"header length {total} does not match file size {len(data)}")
    offset = 12
    doc, bin_len = None, 0
    while offset + 8 <= len(data):
        clen, ctype = struct.unpack_from("<II", data, offset)
        chunk = data[offset + 8: offset + 8 + clen]
        if ctype == 0x4E4F534A:  # 'JSON'
            doc = json.loads(chunk.decode("utf-8"))
        elif ctype == 0x004E4942:  # 'BIN\0'
            bin_len = clen
        offset += 8 + clen + ((4 - clen % 4) % 4)
    if doc is None:
        raise ValueError("GLB has no JSON chunk")
    return doc, len(data), bin_len


def is_data_uri(uri):
    return uri.startswith("data:")


def audit(path, profile, overrides):
    doc, size, bin_len = read_glb(path)
    acc = doc.get("accessors", [])
    meshes = doc.get("meshes", [])
    nodes = doc.get("nodes", [])
    images = doc.get("images", [])
    buffers = doc.get("buffers", [])

    def acc_count(i):
        try:
            return int(acc[i].get("count", 0))
        except (IndexError, TypeError, ValueError):
            return 0

    tris_total = 0
    verts_total = 0
    prims_total = 0
    bbox_min = [None, None, None]
    bbox_max = [None, None, None]
    non_triangle_prims = 0

    for mesh in meshes:
        for prim in mesh.get("primitives", []):
            prims_total += 1
            mode = prim.get("mode", 4)
            attrs = prim.get("attributes", {})
            if "POSITION" in attrs:
                pa = attrs["POSITION"]
                verts_total += acc_count(pa)
                try:
                    a = acc[pa]
                    if "min" in a and "max" in a and len(a["min"]) == 3:
                        for k in range(3):
                            bbox_min[k] = a["min"][k] if bbox_min[k] is None else min(bbox_min[k], a["min"][k])
                            bbox_max[k] = a["max"][k] if bbox_max[k] is None else max(bbox_max[k], a["max"][k])
                except (IndexError, TypeError):
                    pass
            if mode != 4:
                non_triangle_prims += 1
                continue
            if "indices" in prim:
                tris_total += acc_count(prim["indices"]) // 3
            elif "POSITION" in attrs:
                tris_total += acc_count(attrs["POSITION"]) // 3

    # Draw calls: count scene node instances that carry a mesh
    mesh_prims = [len(m.get("primitives", [])) for m in meshes]
    instanced_draw = 0
    mesh_instances = 0
    mesh_nodes_seen = 0
    for n in nodes:
        if "mesh" in n:
            mesh_nodes_seen += 1
            mi = n["mesh"]
            if 0 <= mi < len(mesh_prims):
                instanced_draw += mesh_prims[mi]
                mesh_instances += 1

    # Images
    image_info = []
    ext_uris = []
    embedded_image_bytes = 0
    for img in images:
        mime = img.get("mimeType", "unknown")
        if "uri" in img and not is_data_uri(img["uri"]):
            ext_uris.append({"type": "image", "uri": img["uri"][:160]})
            image_info.append({"mimeType": mime, "stored": "external"})
        else:
            stored = "embedded"
            if "bufferView" in img:
                try:
                    bv = doc["bufferViews"][img["bufferView"]]
                    embedded_image_bytes += int(bv.get("byteLength", 0))
                except (IndexError, KeyError, TypeError):
                    pass
            image_info.append({"mimeType": mime, "stored": stored})
    for i, buf in enumerate(buffers):
        if "uri" in buf and not is_data_uri(buf["uri"]):
            ext_uris.append({"type": "buffer", "uri": buf["uri"][:160]})

    mime_counts = {}
    for im in image_info:
        mime_counts[im["mimeType"]] = mime_counts.get(im["mimeType"], 0) + 1

    # Animations
    anims = doc.get("animations", [])
    anim_info = []
    longest = 0.0
    for a in anims:
        dur = 0.0
        for s in a.get("samplers", []):
            try:
                inp = acc[s["input"]]
                if "max" in inp and inp["max"]:
                    dur = max(dur, float(inp["max"][0]))
            except (IndexError, KeyError, TypeError):
                pass
        longest = max(longest, dur)
        anim_info.append({"name": a.get("name", ""), "channels": len(a.get("channels", [])), "durationSec": round(dur, 3)})

    used = doc.get("extensionsUsed", []) or []
    required = doc.get("extensionsRequired", []) or []
    compression = "none"
    if "KHR_draco_mesh_compression" in used:
        compression = "draco"
    elif "EXT_meshopt_compression" in used:
        compression = "meshopt"
    ktx2 = any(im.get("mimeType") == "image/ktx2" for im in image_info)

    asset = doc.get("asset", {})
    stats = {
        "file": str(path), "fileMiB": round(size / MIB, 3), "binChunkMiB": round(bin_len / MIB, 3),
        "generator": asset.get("generator", ""), "gltfVersion": asset.get("version", ""),
        "scenes": len(doc.get("scenes", [])), "nodes": len(nodes), "meshes": len(meshes),
        "uniquePrimitives": prims_total, "sceneMeshInstances": mesh_instances,
        "drawCallsEstimate": instanced_draw, "meshNodesUnreferencedByScene": max(0, mesh_nodes_seen - mesh_instances),
        "trianglesTotal": tris_total, "verticesTotal": verts_total, "nonTrianglePrimitives": non_triangle_prims,
        "materials": len(doc.get("materials", [])), "textures": len(doc.get("textures", [])),
        "images": len(images), "imageMimeTypes": mime_counts, "embeddedImageMiB": round(embedded_image_bytes / MIB, 3),
        "externalUris": ext_uris, "animations": anim_info, "longestAnimationSec": round(longest, 3),
        "skins": len(doc.get("skins", [])), "cameras": len(doc.get("cameras", [])),
        "extensionsUsed": used, "extensionsRequired": required,
        "geometryCompression": compression, "ktx2Textures": ktx2,
        "bboxLocalMin": [round(v, 4) for v in bbox_min] if bbox_min[0] is not None else None,
        "bboxLocalMax": [round(v, 4) for v in bbox_max] if bbox_max[0] is not None else None,
        "bboxNote": "union of POSITION accessor min/max in local space; node transforms not applied",
    }

    checks = []

    def add(cid, status, detail):
        checks.append({"id": cid, "status": status, "detail": detail})

    add("glb_structure", "pass", f"GLB v2, {len(doc.get('scenes', []))} scene(s), generator: {stats['generator'] or 'not stated'}")

    def budget(cid, value, warn, fail, unit):
        if value > fail:
            add(cid, "fail", f"{value:,} {unit} > fail limit {fail:,}")
        elif value > warn:
            add(cid, "warn", f"{value:,} {unit} > warn limit {warn:,} (fail at {fail:,})")
        else:
            add(cid, "pass", f"{value:,} {unit} (warn {warn:,}, fail {fail:,})")

    budget("file_size", round(size / MIB, 3), overrides["mb_warn"], overrides["mb_fail"], "MiB")
    budget("triangles", tris_total, overrides["tris_warn"], overrides["tris_fail"], "triangles")
    budget("draw_calls", instanced_draw, overrides["draw_warn"], overrides["draw_fail"], "draw calls (nodes x primitives)")

    if ext_uris:
        add("external_dependencies", "warn", f"{len(ext_uris)} external URI(s) must be served, CORS-enabled, and kept in sync: {ext_uris[:5]}")
    else:
        add("external_dependencies", "pass", "all buffers and images embedded in the GLB")
    if required:
        add("required_extensions", "warn", f"extensionsRequired must be supported by the loader: {required}")
    else:
        add("required_extensions", "pass", "no required extensions" + (f"; used: {used}" if used else ""))
    if non_triangle_prims:
        add("primitive_modes", "warn", f"{non_triangle_prims} non-triangle primitive(s) (points/lines) not counted in triangle total")
    if ktx2 and not used:
        add("texture_format", "pass", "KTX2 textures present; loader needs KTX2Loader and a transcoder path")
    elif ktx2:
        add("texture_format", "pass", "KTX2 textures present; loader needs KTX2Loader and a transcoder path")
    return {"stats": stats, "checks": checks}


def main():
    ap = argparse.ArgumentParser(description="Dependency-free GLB audit and delivery budget check.")
    ap.add_argument("glb")
    ap.add_argument("--profile", choices=sorted(PROFILES), default="product")
    ap.add_argument("--max-mb", type=float, help="override the fail file-size limit in MiB (warn = 60%% of it)")
    ap.add_argument("--max-tris", type=int, help="override the fail triangle limit (warn = 60%% of it)")
    ap.add_argument("--max-draw-calls", type=int, help="override the fail draw-call limit (warn = 60%% of it)")
    ap.add_argument("--out", default="", help="write the full JSON result to this path")
    args = ap.parse_args()

    ov = dict(PROFILES[args.profile])
    if args.max_mb is not None:
        ov["mb_fail"], ov["mb_warn"] = args.max_mb, round(args.max_mb * 0.6, 3)
    if args.max_tris is not None:
        ov["tris_fail"], ov["tris_warn"] = args.max_tris, int(args.max_tris * 0.6)
    if args.max_draw_calls is not None:
        ov["draw_fail"], ov["draw_warn"] = args.max_draw_calls, int(args.max_draw_calls * 0.6)

    try:
        result = audit(args.glb, args.profile, ov)
    except Exception as e:  # noqa: BLE001
        print(f"ERROR: cannot audit {args.glb}: {e}")
        return 1

    st = result["stats"]
    print(f"GLB audit: {st['file']}  ({st['fileMiB']} MiB, profile {args.profile})")
    print(f"  triangles total (upper bound): {st['trianglesTotal']:,}   vertices: {st['verticesTotal']:,}   draw calls: {st['drawCallsEstimate']}")
    print(f"  meshes {st['meshes']}  nodes {st['nodes']}  materials {st['materials']}  textures {st['textures']}  images {st['images']} {st['imageMimeTypes']}")
    print(f"  compression: {st['geometryCompression']}  ktx2: {st['ktx2Textures']}  animations: {len(st['animations'])} (longest {st['longestAnimationSec']} s)")
    print(f"  bbox local: {st['bboxLocalMin']} .. {st['bboxLocalMax']}")
    for c in result["checks"]:
        print(f"  [{c['status'].upper():4}] {c['id']}: {c['detail']}")
    fails = sum(1 for c in result["checks"] if c["status"] == "fail")
    warns = sum(1 for c in result["checks"] if c["status"] == "warn")
    print(f"SUMMARY: {fails} fail, {warns} warn")
    result["summary"] = {"fail": fails, "warn": warns}
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"written: {args.out}")
    return 2 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
