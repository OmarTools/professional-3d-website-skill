// Procedural Haldon tide clock: geometry, printed dial, materials, and articulated parts.
// Everything is built from Three.js primitives and a canvas texture; no external models.

import * as THREE from '../vendor/three.module.js';

const SIZE = 1024;

function makeDialCanvas() {
  const c = document.createElement('canvas');
  c.width = SIZE; c.height = SIZE;
  const g = c.getContext('2d');
  const cx = SIZE / 2, cy = SIZE / 2;

  // Paper ground with a slight vignette
  const bg = g.createRadialGradient(cx, cy * 0.86, 80, cx, cy, SIZE * 0.72);
  bg.addColorStop(0, '#f3ecdb');
  bg.addColorStop(1, '#e4dbc6');
  g.fillStyle = bg;
  g.fillRect(0, 0, SIZE, SIZE);

  g.strokeStyle = '#16211e';
  g.fillStyle = '#16211e';

  // Outer rules
  g.lineWidth = 3; g.beginPath(); g.arc(cx, cy, 470, 0, Math.PI * 2); g.stroke();
  g.lineWidth = 1; g.beginPath(); g.arc(cx, cy, 458, 0, Math.PI * 2); g.stroke();

  // Minute track and numerals
  for (let i = 0; i < 60; i++) {
    const a = (i / 60) * Math.PI * 2;
    const major = i % 5 === 0;
    const r0 = major ? 400 : 420;
    g.lineWidth = major ? 5 : 2;
    g.beginPath();
    g.moveTo(cx + Math.sin(a) * r0, cy - Math.cos(a) * r0);
    g.lineTo(cx + Math.sin(a) * 448, cy - Math.cos(a) * 448);
    g.stroke();
  }
  g.font = '400 84px Georgia, "Times New Roman", serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  for (let n = 1; n <= 12; n++) {
    const a = (n / 12) * Math.PI * 2;
    g.fillText(String(n), cx + Math.sin(a) * 346, cy - Math.cos(a) * 346 + 4);
  }

  // Sea-green tide ring
  g.strokeStyle = '#1e4a42';
  g.lineWidth = 4; g.beginPath(); g.arc(cx, cy, 252, 0, Math.PI * 2); g.stroke();
  g.lineWidth = 1.5; g.beginPath(); g.arc(cx, cy, 214, 0, Math.PI * 2); g.stroke();
  for (let i = 0; i < 24; i++) {
    const a = (i / 24) * Math.PI * 2;
    const long = i % 6 === 0;
    g.lineWidth = long ? 4 : 2;
    g.beginPath();
    g.moveTo(cx + Math.sin(a) * (long ? 222 : 234), cy - Math.cos(a) * (long ? 222 : 234));
    g.lineTo(cx + Math.sin(a) * 250, cy - Math.cos(a) * 250);
    g.stroke();
  }
  g.fillStyle = '#1e4a42';
  g.font = '600 30px ui-monospace, Consolas, monospace';
  g.fillText('HIGH', cx, cy - 190);
  g.fillText('LOW', cx, cy + 194);
  g.font = '400 22px ui-monospace, Consolas, monospace';
  g.fillText('T I D E', cx, cy - 158);

  // Lettering on the face
  g.fillStyle = '#16211e';
  g.font = '400 27px ui-monospace, Consolas, monospace';
  g.fillText('O R R I N  ·  T I D A L  I N S T R U M E N T S', cx, 104);
  g.font = '400 24px ui-monospace, Consolas, monospace';
  g.fillText('H A L D O N   ·   N o .  0 4 1 7', cx, 932);

  // Fine scratches: deterministic, so the face never flickers between loads
  let seed = 417;
  const rnd = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
  g.strokeStyle = 'rgba(22, 33, 30, 0.05)';
  g.lineWidth = 1;
  for (let i = 0; i < 90; i++) {
    const a = rnd() * Math.PI * 2, r = 60 + rnd() * 390;
    const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
    const l = 4 + rnd() * 16, d = rnd() * Math.PI;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(d) * l, y + Math.sin(d) * l); g.stroke();
  }
  return c;
}

function makeEnvironmentCanvas() {
  const c = document.createElement('canvas');
  c.width = 1024; c.height = 512;
  const g = c.getContext('2d');
  const grad = g.createLinearGradient(0, 0, 0, 512);
  grad.addColorStop(0.0, '#fff7e6');
  grad.addColorStop(0.42, '#d9cdb6');
  grad.addColorStop(0.55, '#7d6f5c');
  grad.addColorStop(1.0, '#2c2620');
  g.fillStyle = grad; g.fillRect(0, 0, 1024, 512);

  // Window-like key light
  const win = g.createRadialGradient(250, 140, 10, 250, 140, 220);
  win.addColorStop(0, 'rgba(255,252,240,1)');
  win.addColorStop(1, 'rgba(255,252,240,0)');
  g.fillStyle = win; g.fillRect(0, 0, 560, 360);

  // Cool fill opposite
  const fill = g.createRadialGradient(800, 200, 10, 800, 200, 180);
  fill.addColorStop(0, 'rgba(190,214,220,0.75)');
  fill.addColorStop(1, 'rgba(190,214,220,0)');
  g.fillStyle = fill; g.fillRect(560, 0, 464, 420);
  return c;
}

function makeShadowTexture() {
  const c = document.createElement('canvas');
  c.width = 256; c.height = 256;
  const g = c.getContext('2d');
  const grad = g.createRadialGradient(128, 128, 8, 128, 128, 126);
  grad.addColorStop(0, 'rgba(16, 22, 19, 0.42)');
  grad.addColorStop(0.55, 'rgba(16, 22, 19, 0.2)');
  grad.addColorStop(1, 'rgba(16, 22, 19, 0)');
  g.fillStyle = grad; g.fillRect(0, 0, 256, 256);
  return c;
}

function pointerHand(length, width) {
  const s = new THREE.Shape();
  s.moveTo(0, length);
  s.lineTo(width * 0.62, length * 0.16);
  s.lineTo(width, -length * 0.1);
  s.lineTo(width * 0.5, -length * 0.16);
  s.lineTo(-width * 0.5, -length * 0.16);
  s.lineTo(-width, -length * 0.1);
  s.lineTo(-width * 0.62, length * 0.16);
  s.closePath();
  return s;
}

function gearShape(teeth, outer, root, hole) {
  const s = new THREE.Shape();
  for (let i = 0; i < teeth * 2; i++) {
    const a = (i / (teeth * 2)) * Math.PI * 2;
    const r = i % 2 === 0 ? outer : root;
    const x = Math.cos(a) * r, y = Math.sin(a) * r;
    if (i === 0) s.moveTo(x, y); else s.lineTo(x, y);
  }
  s.closePath();
  const h = new THREE.Path();
  h.absarc(0, 0, hole, 0, Math.PI * 2, true);
  s.holes.push(h);
  return s;
}

export const FINISHES = {
  brass: {
    label: 'Aged brass',
    summary: 'Aged brass · warm highlights. The choice is remembered on this device.',
    case: { color: 0xb28a50, roughness: 0.3 },
    dark: { color: 0x2e2c26, roughness: 0.42 },
    tide: { color: 0x1f5a4e, roughness: 0.4 },
    gear: { color: 0x9c7a45, roughness: 0.34 },
  },
  steel: {
    label: 'Blackened steel',
    summary: 'Blackened steel · graphite with a low sheen. The choice is remembered on this device.',
    case: { color: 0x2c3031, roughness: 0.4 },
    dark: { color: 0x17191a, roughness: 0.38 },
    tide: { color: 0x3f8174, roughness: 0.42 },
    gear: { color: 0x4b5152, roughness: 0.44 },
  },
  nickel: {
    label: 'Nickel silver',
    summary: 'Nickel silver · pale and precise. The choice is remembered on this device.',
    case: { color: 0xd3d3cb, roughness: 0.24 },
    dark: { color: 0x363b3d, roughness: 0.36 },
    tide: { color: 0x2b7466, roughness: 0.4 },
    gear: { color: 0xc2c3bb, roughness: 0.3 },
  },
};

export function buildClock(renderer) {
  const scene = new THREE.Scene();

  // Image-based lighting from a small painted environment
  const envSource = new THREE.CanvasTexture(makeEnvironmentCanvas());
  envSource.mapping = THREE.EquirectangularReflectionMapping;
  envSource.colorSpace = THREE.SRGBColorSpace;
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envRT = pmrem.fromEquirectangular(envSource);
  scene.environment = envRT.texture;
  envSource.dispose();
  pmrem.dispose();

  const key = new THREE.DirectionalLight(0xfff1d8, 2.4);
  key.position.set(3.2, 3.8, 5.2);
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xbfd6dc, 0.7);
  fill.position.set(-4, 0.6, 2.4);
  scene.add(fill);
  const rim = new THREE.DirectionalLight(0xfff6e6, 1.7);
  rim.position.set(-1.5, 2.5, -4.5);
  scene.add(rim);
  scene.add(new THREE.AmbientLight(0xffffff, 0.18));

  const materials = {
    case: new THREE.MeshStandardMaterial({ color: 0xb28a50, metalness: 1, roughness: 0.3, envMapIntensity: 1.15 }),
    dark: new THREE.MeshStandardMaterial({ color: 0x2e2c26, metalness: 0.9, roughness: 0.42, envMapIntensity: 1.0 }),
    tide: new THREE.MeshStandardMaterial({ color: 0x1f5a4e, metalness: 0.85, roughness: 0.4, envMapIntensity: 1.0 }),
    gear: new THREE.MeshStandardMaterial({ color: 0x9c7a45, metalness: 1, roughness: 0.34, envMapIntensity: 1.1 }),
  };

  const dialTexture = new THREE.CanvasTexture(makeDialCanvas());
  dialTexture.colorSpace = THREE.SRGBColorSpace;
  dialTexture.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());
  materials.dial = new THREE.MeshStandardMaterial({ map: dialTexture, roughness: 0.9, metalness: 0.0 });
  materials.dial.emissive = new THREE.Color(0x000000);

  const root = new THREE.Group();
  scene.add(root);

  const pickables = [];
  const parts = { dial: [], drum: [], movement: [] };
  const register = (mesh, part) => {
    mesh.userData.part = part;
    parts[part].push(mesh);
    pickables.push(mesh);
    return mesh;
  };

  // --- Drum group: case, bezel, lip, crown ---
  const gDrum = new THREE.Group();
  root.add(gDrum);

  const body = new THREE.Mesh(new THREE.CylinderGeometry(1.02, 1.02, 0.3, 96, 1, false), materials.case);
  body.rotation.x = Math.PI / 2;
  gDrum.add(register(body, 'drum'));

  const bezel = new THREE.Mesh(new THREE.TorusGeometry(0.965, 0.062, 28, 128), materials.case);
  bezel.position.z = 0.176;
  gDrum.add(register(bezel, 'drum'));

  const lip = new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.022, 16, 112), materials.case);
  lip.position.z = 0.18;
  gDrum.add(register(lip, 'drum'));

  const backRim = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.05, 20, 112), materials.case);
  backRim.position.z = -0.156;
  gDrum.add(register(backRim, 'drum'));

  const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.085, 0.085, 0.18, 32), materials.case);
  crown.rotation.z = Math.PI / 2;
  crown.position.set(1.1, 0, 0);
  gDrum.add(register(crown, 'drum'));

  const crownCap = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.02, 24), materials.dark);
  crownCap.rotation.z = Math.PI / 2;
  crownCap.position.set(1.195, 0, 0);
  gDrum.add(register(crownCap, 'drum'));

  // --- Dial group ---
  const gDial = new THREE.Group();
  root.add(gDial);
  const dial = new THREE.Mesh(new THREE.CircleGeometry(0.925, 112), materials.dial);
  dial.position.z = 0.158;
  gDial.add(register(dial, 'dial'));

  // --- Hands group ---
  const gHands = new THREE.Group();
  root.add(gHands);
  const handHour = new THREE.Mesh(
    new THREE.ExtrudeGeometry(pointerHand(0.5, 0.052), { depth: 0.012, bevelEnabled: false }),
    materials.dark
  );
  handHour.position.z = 0.174;
  gHands.add(register(handHour, 'dial'));
  const handMinute = new THREE.Mesh(
    new THREE.ExtrudeGeometry(pointerHand(0.72, 0.038), { depth: 0.012, bevelEnabled: false }),
    materials.dark
  );
  handMinute.position.z = 0.19;
  gHands.add(register(handMinute, 'dial'));
  const handTide = new THREE.Mesh(
    new THREE.ExtrudeGeometry(pointerHand(0.63, 0.05), { depth: 0.012, bevelEnabled: false }),
    materials.tide
  );
  handTide.position.z = 0.206;
  gHands.add(register(handTide, 'dial'));
  const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.062, 0.06, 32), materials.dark);
  cap.rotation.x = Math.PI / 2;
  cap.position.z = 0.202;
  gHands.add(register(cap, 'dial'));

  // --- Movement group: skeleton back with a small gear train ---
  const gMovement = new THREE.Group();
  root.add(gMovement);
  const backRing = new THREE.Mesh(new THREE.RingGeometry(0.3, 0.94, 96), materials.dark);
  backRing.position.z = -0.164;
  gMovement.add(register(backRing, 'movement'));
  // A ring needs a back face to be visible from behind
  materials.dark.side = THREE.DoubleSide;

  const gearDefs = [
    { x: 0.02, y: 0.34, outer: 0.3, teeth: 24, ratio: 1 },
    { x: 0.5, y: -0.02, outer: 0.22, teeth: 18, ratio: -(0.3 / 0.22) },
    { x: -0.42, y: -0.16, outer: 0.26, teeth: 20, ratio: -(0.3 / 0.26) },
    { x: 0.06, y: -0.5, outer: 0.15, teeth: 12, ratio: 0.3 / 0.15 },
  ];
  const gears = [];
  for (const d of gearDefs) {
    const shape = gearShape(d.teeth, d.outer, d.outer * 0.84, 0.045);
    const mesh = new THREE.Mesh(
      new THREE.ExtrudeGeometry(shape, { depth: 0.03, bevelEnabled: false }),
      materials.gear
    );
    mesh.position.set(d.x, d.y, -0.206);
    mesh.userData.part = 'movement';
    mesh.userData.ratio = d.ratio;
    parts.movement.push(mesh);
    pickables.push(mesh);
    gMovement.add(mesh);
    gears.push(mesh);
  }
  const hubs = [
    [0.02, 0.34], [0.5, -0.02], [-0.42, -0.16], [0.06, -0.5], [0, 0],
  ];
  for (const [hx, hy] of hubs) {
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.058, 0.058, 0.06, 24), materials.dark);
    hub.rotation.x = Math.PI / 2;
    hub.position.set(hx, hy, -0.214);
    gMovement.add(register(hub, 'movement'));
  }

  // Shadow card placed behind the clock, in world space
  const shadowTex = new THREE.CanvasTexture(makeShadowTexture());
  const shadow = new THREE.Mesh(
    new THREE.CircleGeometry(2.05, 64),
    new THREE.MeshBasicMaterial({ map: shadowTex, transparent: true, depthWrite: false })
  );
  shadow.position.set(0.22, -0.18, -0.62);
  shadow.renderOrder = -1;
  scene.add(shadow);

  const baseZ = { dial: 0, hands: 0, movement: 0 };
  const explodeZ = { dial: 0.44, hands: 0.84, movement: -0.62 };

  let highlightPart = null;
  function setHighlight(part) {
    highlightPart = part;
    const glow = { dial: [0x33290f, 0], drum: [0x2b1f0a, 0], movement: [0x2b1f0a, 0] };
    for (const keyName of ['dial', 'case', 'gear']) {
      const partName = keyName === 'case' ? 'drum' : keyName;
      const hex = highlightPart === partName ? glow[partName][0] : 0x000000;
      materials[keyName].emissive.setHex(hex);
    }
    // Hands share dial highlight through dark/tide materials: keep them neutral
  }

  function setFinish(name) {
    const f = FINISHES[name] || FINISHES.brass;
    materials.case.color.setHex(f.case.color);
    materials.case.roughness = f.case.roughness;
    materials.dark.color.setHex(f.dark.color);
    materials.dark.roughness = f.dark.roughness;
    materials.tide.color.setHex(f.tide.color);
    materials.tide.roughness = f.tide.roughness;
    materials.gear.color.setHex(f.gear.color);
    materials.gear.roughness = f.gear.roughness;
  }

  function setExploded(t) {
    gDial.position.z = THREE.MathUtils.lerp(baseZ.dial, explodeZ.dial, t);
    gHands.position.z = THREE.MathUtils.lerp(baseZ.hands, explodeZ.hands, t);
    gMovement.position.z = THREE.MathUtils.lerp(baseZ.movement, explodeZ.movement, t);
  }

  function setHands(hourAngle, minuteAngle, tideAngle) {
    handHour.rotation.z = hourAngle;
    handMinute.rotation.z = minuteAngle;
    handTide.rotation.z = tideAngle;
  }

  function setGears(angle) {
    for (const gear of gears) gear.rotation.z = angle * gear.userData.ratio;
  }

  setFinish('brass');
  // A composed resting pose: about 10:09 on the dial, tide hand near HIGH
  setHands(-(10.15 / 12) * Math.PI * 2, -(9 / 60) * Math.PI * 2, -0.35);

  return {
    scene, root, shadow, parts, pickables, materials,
    setHighlight, setFinish, setExploded, setHands, setGears,
    setShadowOpacity(v) { shadow.material.opacity = v; shadow.visible = v > 0.01; },
  };
}
