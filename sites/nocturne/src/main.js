// Nocturne — kinetic 3D motion studio study (vanilla ES module + Three.js r170)
import * as THREE from '../vendor/three.module.js';

const canvas = document.getElementById('scene');
const fallback = document.getElementById('fallback');
const toggleBtn = document.getElementById('toggle-motion');
const tempoInput = document.getElementById('tempo');
const tempoOut = document.getElementById('tempo-out');

const reduceQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
const MOBILE_MAX = 860;

const state = {
  motionOn: !reduceQuery.matches,
  speed: 1,
  t: 0,
  spin: 0,
  spinVel: 0,
  dragging: false,
  lastX: 0,
  px: 0, py: 0,   // raw pointer, -1..1
  tx: 0, ty: 0,   // eased pointer
};

/* ---------------- DOM motion: kinetic type, reveals, chapters ---------------- */

function splitKinetic() {
  document.querySelectorAll('.kinetic').forEach((el) => {
    const words = el.textContent.trim().split(/\s+/);
    el.textContent = '';
    let index = 0;
    words.forEach((word, wi) => {
      const w = document.createElement('span');
      w.className = 'word';
      for (const ch of word) {
        const s = document.createElement('span');
        s.className = 'char';
        s.textContent = ch;
        s.style.setProperty('--i', index++);
        w.appendChild(s);
      }
      el.appendChild(w);
      // Keep real spaces between words so textContent and screen readers get whole words.
      if (wi < words.length - 1) el.appendChild(document.createTextNode(' '));
    });
    el.classList.add('ready');
  });
}

function observeKinetic() {
  const items = document.querySelectorAll('.kinetic');
  if (!('IntersectionObserver' in window)) {
    items.forEach((el) => el.classList.add('go'));
    return;
  }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('go');
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.18, rootMargin: '0px 0px -6% 0px' });
  items.forEach((el) => io.observe(el));
  // The hero headline should never wait for an observer callback.
  const heroTitle = document.getElementById('hero-title');
  if (heroTitle) heroTitle.classList.add('go');
}

function applyReveals() {
  if (reduceQuery.matches) return;
  const targets = document.querySelectorAll('.lead, .actions, .cards, .rhythm, .record, .contact');
  if (!('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('in');
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  targets.forEach((el) => {
    el.classList.add('reveal');
    io.observe(el);
  });
  // Anything already on screen at load should settle immediately.
  requestAnimationFrame(() => targets.forEach((el) => {
    const r = el.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.95) el.classList.add('in');
  }));
}

const ACCENTS = {
  hero: '#d9ff3a',
  work: '#ff5d7a',
  motion: '#a78bff',
  studio: '#d9ff3a',
};
const MORPH = {
  hero: { spread: 0.02, scale: 1.0 },
  work: { spread: 0.44, scale: 0.94 },
  motion: { spread: 0.18, scale: 1.03 },
  studio: { spread: 0.3, scale: 0.97 },
};

const world = {
  accentTarget: new THREE.Color(ACCENTS.hero),
  accentCur: new THREE.Color(ACCENTS.hero),
  morphTarget: { ...MORPH.hero },
  morphCur: { ...MORPH.hero },
  baseScale: 0.92,
};

function setChapter(name) {
  if (!ACCENTS[name]) return;
  document.body.dataset.chapter = name;
  document.body.style.setProperty('--accent', ACCENTS[name]);
  world.accentTarget.set(ACCENTS[name]);
  Object.assign(world.morphTarget, MORPH[name]);
}

function observeChapters() {
  const sections = Array.from(document.querySelectorAll('section[data-chapter]'));
  if (!('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) setChapter(entry.target.dataset.chapter);
    });
  }, { rootMargin: '-45% 0px -45% 0px', threshold: 0 });
  sections.forEach((s) => io.observe(s));
}

/* ---------------- Controls ---------------- */

function syncToggle() {
  toggleBtn.textContent = state.motionOn ? 'Pause motion' : 'Play motion';
  toggleBtn.setAttribute('aria-pressed', String(!state.motionOn));
  document.body.classList.toggle('paused', !state.motionOn);
}

toggleBtn.addEventListener('click', () => {
  state.motionOn = !state.motionOn;
  syncToggle();
});

tempoInput.addEventListener('input', () => {
  state.speed = parseFloat(tempoInput.value) || 1;
  tempoOut.textContent = `${state.speed.toFixed(1)}×`;
});

reduceQuery.addEventListener('change', (e) => {
  state.motionOn = !e.matches;
  syncToggle();
});

/* ---------------- Pointer: lean, drag spin, magnetic buttons ---------------- */

function magneticButtons(e) {
  if (reduceQuery.matches || !state.motionOn || e.pointerType !== 'mouse') return;
  document.querySelectorAll('.btn').forEach((btn) => {
    const r = btn.getBoundingClientRect();
    const dx = e.clientX - (r.left + r.width / 2);
    const dy = e.clientY - (r.top + r.height / 2);
    const near = Math.abs(dx) < r.width / 2 + 22 && Math.abs(dy) < r.height / 2 + 22;
    btn.style.setProperty('--mx', near ? `${(dx * 0.14).toFixed(1)}px` : '0px');
    btn.style.setProperty('--my', near ? `${(dy * 0.22).toFixed(1)}px` : '0px');
  });
}

function bindPointer() {
  window.addEventListener('pointermove', (e) => {
    state.px = (e.clientX / window.innerWidth) * 2 - 1;
    state.py = (e.clientY / window.innerHeight) * 2 - 1;
    if (state.dragging) {
      const dx = e.clientX - state.lastX;
      state.lastX = e.clientX;
      state.spin += dx * 0.007;
      state.spinVel = Math.max(-9, Math.min(9, dx * 0.42));
    }
    magneticButtons(e);
  }, { passive: true });

  window.addEventListener('pointerdown', (e) => {
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    if (e.target.closest('a, button, input, label, select, textarea')) return;
    state.dragging = true;
    state.lastX = e.clientX;
    document.body.style.cursor = 'grabbing';
  });

  const endDrag = () => {
    state.dragging = false;
    document.body.style.cursor = '';
  };
  window.addEventListener('pointerup', endDrag);
  window.addEventListener('pointercancel', endDrag);
  window.addEventListener('blur', endDrag);
}

/* ---------------- 3D scene ---------------- */

function showFallback() {
  fallback.hidden = false;
  canvas.style.display = 'none';
  document.body.classList.add('no-webgl');
}

function buildEnvironment(renderer) {
  const c = document.createElement('canvas');
  c.width = 1024; c.height = 512;
  const g = c.getContext('2d');
  const base = g.createLinearGradient(0, 0, c.width, c.height);
  base.addColorStop(0, '#120f2b');
  base.addColorStop(0.45, '#2a1b4d');
  base.addColorStop(1, '#0c0c16');
  g.fillStyle = base;
  g.fillRect(0, 0, c.width, c.height);
  const blobs = [
    [220, 170, 210, 'rgba(217, 255, 58, 0.85)'],
    [640, 140, 250, 'rgba(255, 93, 122, 0.8)'],
    [860, 360, 230, 'rgba(143, 123, 255, 0.85)'],
    [420, 420, 180, 'rgba(255, 244, 214, 0.55)'],
  ];
  for (const [x, y, r, color] of blobs) {
    const rg = g.createRadialGradient(x, y, 0, x, y, r);
    rg.addColorStop(0, color);
    rg.addColorStop(1, 'rgba(0, 0, 0, 0)');
    g.fillStyle = rg;
    g.fillRect(0, 0, c.width, c.height);
  }
  const tex = new THREE.CanvasTexture(c);
  tex.mapping = THREE.EquirectangularReflectionMapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  const pmrem = new THREE.PMREMGenerator(renderer);
  const env = pmrem.fromEquirectangular(tex).texture;
  pmrem.dispose();
  tex.dispose();
  return env;
}

function startScene() {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (err) {
    showFallback();
    return;
  }
  renderer.setClearColor(0x000000, 0);

  const scene = new THREE.Scene();
  scene.environment = buildEnvironment(renderer);

  const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 100);
  camera.position.set(0, 0, 6.4);

  // Lights: warm key, accent fill that follows the chapter colour
  const key = new THREE.DirectionalLight(0xfff4dc, 2.2);
  key.position.set(3.5, 4.5, 5);
  const fill = new THREE.DirectionalLight(0xffffff, 1.3);
  fill.position.set(-4, -2, 3);
  fill.color.copy(world.accentCur);
  scene.add(key, fill, new THREE.AmbientLight(0x30304a, 0.9));

  const group = new THREE.Group();
  scene.add(group);

  // Core sculpture: iridescent knot
  const knotMat = new THREE.MeshPhysicalMaterial({
    color: 0xf2eee2,
    metalness: 0.62,
    roughness: 0.2,
    clearcoat: 1,
    clearcoatRoughness: 0.18,
    iridescence: 0.85,
    iridescenceIOR: 1.5,
    envMapIntensity: 1.15,
  });
  const knot = new THREE.Mesh(new THREE.TorusKnotGeometry(1.02, 0.34, 220, 36, 2, 3), knotMat);
  group.add(knot);

  // Two thin orbital rings in the chapter accent colour
  const ringMatA = new THREE.MeshStandardMaterial({ color: 0xd9ff3a, emissive: 0xd9ff3a, emissiveIntensity: 0.9, metalness: 0.2, roughness: 0.3 });
  const ringMatB = new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: 0xd9ff3a, emissiveIntensity: 0.35, metalness: 0.6, roughness: 0.25 });
  const ringA = new THREE.Mesh(new THREE.TorusGeometry(1.74, 0.028, 12, 160), ringMatA);
  const ringB = new THREE.Mesh(new THREE.TorusGeometry(1.98, 0.018, 12, 160), ringMatB);
  group.add(ringA, ringB);

  // Particle shell: 380 instanced octahedra on a jittered sphere
  const COUNT = 380;
  const pts = [];
  const golden = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < COUNT; i++) {
    const y = 1 - (i / (COUNT - 1)) * 2;
    const rad = Math.sqrt(Math.max(0, 1 - y * y));
    const theta = golden * i;
    const jitterR = 1.82 + ((i * 37) % 23) / 23 * 0.24;
    pts.push({
      x: Math.cos(theta) * rad,
      y,
      z: Math.sin(theta) * rad,
      r: jitterR,
      ph: (i * 0.618) % (Math.PI * 2),
      spd: 0.6 + ((i * 13) % 17) / 17 * 0.9,
    });
  }
  const particleMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.35, metalness: 0.4 });
  const particles = new THREE.InstancedMesh(new THREE.OctahedronGeometry(0.052, 0), particleMat, COUNT);
  particles.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  group.add(particles);
  const cream = new THREE.Color(0xf2eee2);
  const colorScratch = new THREE.Color();
  const dummy = new THREE.Object3D();
  for (let i = 0; i < COUNT; i++) particles.setColorAt(i, cream);

  function layout() {
    const mobile = window.innerWidth <= MOBILE_MAX;
    world.baseScale = mobile ? 0.86 : 0.92;
    group.position.set(mobile ? 0 : 2.06, mobile ? 0.02 : 0.04, 0);
    camera.position.z = mobile ? 6.0 : 6.4;
  }

  function resize() {
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    if (!w || !h) return;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    layout();
  }

  if ('ResizeObserver' in window) new ResizeObserver(resize).observe(canvas);
  window.addEventListener('resize', resize);
  resize();

  const clock = new THREE.Clock();
  let firstFrame = true;

  function frame() {
    const dt = Math.min(clock.getDelta(), 0.05);
    if (state.motionOn) state.t += dt * state.speed;
    const t = state.t;

    // Spin: user drag throws it; idle adds a slow drift; friction slows it
    if (!state.dragging) {
      if (state.motionOn) state.spin += state.spinVel * dt;
      state.spinVel *= Math.exp(-1.5 * dt);
      if (Math.abs(state.spinVel) < 0.01) state.spinVel = 0;
    }
    if (state.motionOn) state.spin += 0.16 * dt * state.speed;

    // Eased pointer
    const k = Math.min(1, dt * 5);
    state.tx += (state.px - state.tx) * k;
    state.ty += (state.py - state.ty) * k;

    // Morph and accent easing
    const mk = Math.min(1, dt * 2.4);
    world.morphCur.spread += (world.morphTarget.spread - world.morphCur.spread) * mk;
    world.morphCur.scale += (world.morphTarget.scale - world.morphCur.scale) * mk;
    world.accentCur.lerp(world.accentTarget, Math.min(1, dt * 3.2));

    group.scale.setScalar(world.baseScale * world.morphCur.scale);
    group.rotation.x = state.ty * 0.22;
    group.rotation.z = -state.tx * 0.1;

    knot.rotation.set(
      0.3 * Math.sin(t * 0.45) + state.ty * 0.2,
      state.spin + state.tx * 0.45,
      0.2 * Math.sin(t * 0.35),
    );
    ringA.rotation.set(t * 0.42, t * 0.31, 0.5);
    ringB.rotation.set(-t * 0.3, 0.5, t * 0.24);
    ringMatA.color.copy(world.accentCur);
    ringMatA.emissive.copy(world.accentCur);
    ringMatB.emissive.copy(world.accentCur);
    fill.color.copy(world.accentCur);

    particles.rotation.y = t * 0.07;
    particles.rotation.x = Math.sin(t * 0.2) * 0.15;
    const spread = world.morphCur.spread;
    for (let i = 0; i < COUNT; i++) {
      const p = pts[i];
      const r = p.r * (1 + spread * 0.52) + Math.sin(t * 1.35 * p.spd + p.ph) * 0.05;
      dummy.position.set(p.x * r, p.y * r, p.z * r);
      dummy.rotation.set(t * p.spd + p.ph, t * 0.6 * p.spd, 0);
      dummy.scale.setScalar(1 + 0.38 * Math.sin(t * 1.7 * p.spd + p.ph));
      dummy.updateMatrix();
      particles.setMatrixAt(i, dummy.matrix);
      if (i % 3 === 0) colorScratch.copy(cream);
      else colorScratch.copy(world.accentCur);
      particles.setColorAt(i, colorScratch);
    }
    particles.instanceMatrix.needsUpdate = true;
    if (particles.instanceColor) particles.instanceColor.needsUpdate = true;

    renderer.render(scene, camera);
    firstFrame = false;
  }

  // Context loss and restore (skill 9.5): pause, show the static message, resume on restore.
  canvas.addEventListener('webglcontextlost', (e) => {
    e.preventDefault();
    renderer.setAnimationLoop(null);
    fallback.hidden = false;
  });
  canvas.addEventListener('webglcontextrestored', () => {
    fallback.hidden = true;
    clock.getDelta();
    renderer.setAnimationLoop(frame);
  });

  renderer.setAnimationLoop(frame);
  return firstFrame;
}

/* ---------------- Boot ---------------- */

splitKinetic();
observeKinetic();
applyReveals();
observeChapters();
bindPointer();
syncToggle();
startScene();
