"""Temporary self-test for _skill-web-3d-assets/scripts/glb_audit.py. Writes test GLBs to reports/_audit-test/."""
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TMP = ROOT / "reports" / "_audit-test"
TMP.mkdir(parents=True, exist_ok=True)

faces = [((1, 0, 0), (0, 1, 0), (0, 0, 1)), ((-1, 0, 0), (0, 1, 0), (0, 0, -1)), ((0, 1, 0), (0, 0, 1), (1, 0, 0)),
         ((0, -1, 0), (0, 0, 1), (-1, 0, 0)), ((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((0, 0, -1), (-1, 0, 0), (0, 1, 0))]
pos, idx = [], []
for f, (n, u, v) in enumerate(faces):
    for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        pos += [n[0] + su * u[0] + sv * v[0], n[1] + su * u[1] + sv * v[1], n[2] + su * u[2] + sv * v[2]]
    b = f * 4
    idx += [b, b + 1, b + 2, b, b + 2, b + 3]
pbytes = struct.pack("<%df" % len(pos), *pos)
ibytes = struct.pack("<%dH" % len(idx), *idx)
ibytes += b"\x00" * ((4 - len(ibytes) % 4) % 4)
binblob = pbytes + ibytes


def make(path, images=None):
    doc = {
        "asset": {"version": "2.0", "generator": "glb-audit self-test"}, "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0}], "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1, "mode": 4}]}],
        "buffers": [{"byteLength": len(binblob)}],
        "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(pbytes), "target": 34962},
                        {"buffer": 0, "byteOffset": len(pbytes), "byteLength": len(ibytes), "target": 34963}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": 24, "type": "VEC3", "min": [-1, -1, -1], "max": [1, 1, 1]},
                      {"bufferView": 1, "componentType": 5123, "count": 36, "type": "SCALAR"}],
    }
    if images:
        doc["images"] = images
    js = json.dumps(doc).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    out = struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(js) + 8 + len(binblob))
    out += struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(binblob), 0x004E4942) + binblob
    path.write_bytes(out)


make(TMP / "cube.glb")
make(TMP / "cube-external.glb", [{"uri": "textures/albedo.png", "mimeType": "image/png"}])
(TMP / "bad.glb").write_bytes(b"not a glb")
print("test files:", sorted(p.name for p in TMP.iterdir()))
