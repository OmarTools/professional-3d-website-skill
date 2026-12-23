// Application: document model, commands, camera states, pointer input, and the render loop.

import * as THREE from '../vendor/three.module.js';
import { buildClock, FINISHES } from './clock.js';

const PART_NOTES = {
  dial: {
    title: 'Dial',
    body: 'Two scales share one face: ordinary hours for the working day, and a tide ring marked high and low for the water. The ring is printed in sea green so the two readings never argue.',
  },
  drum: {
    title: 'Drum',
    body: 'The case is lathed from a single billet of metal. A shallow bezel throws a thin shadow onto the paper face, so the dial reads like a sheet laid under glass. The crown at three o’clock is the only control.',
  },
  movement: {
    title: 'Movement',
    body: 'Turn the instrument over and the train is open to view. Three wheels carry the hour hand and the slower tide hand; the largest wheel turns once for every tide cycle you see on the face.',
  },
};

const CHAPTERS = ['hero', 'parts', 'movement', 'finish', 'record'];
const STORAGE_KEY = 'orrin-tide-clock-document';
const FINISH_KEYS = Object.keys(FINISHES);

// ---------- Document model ----------
const doc = {
  version: 1,
  chapter: 'hero',
  part: 'dial',
  finish: 'brass',
  exploded: false,
  running: false,
  speed: 1,
};

let clock3d = null; // null when WebGL is unavailable
// Test mode: deterministic, low-cost rendering for headless or software-GL capture
const QA = new URLSearchParams(window.location.search).has('qa');
if (QA) document.documentElement.style.scrollBehavior = 'auto';
const ui = {};
let isMobile = window.innerWidth <= 760;
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

function loadFinish() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return;
    const saved = JSON.parse(raw);
    if (!saved || saved.documentVersion !== 1) return; // unknown version: keep defaults
    if (FINISH_KEYS.includes(saved.finish)) doc.finish = saved.finish;
  } catch (_) { /* storage can be unavailable; the page still works */ }
}

function saveFinish() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ documentVersion: 1, finish: doc.finish }));
  } catch (_) { /* ignore */ }
}

// Commands validate before they change the document
function dispatch(command) {
  switch (command.type) {
    case 'SELECT_PART': {
      if (!PART_NOTES[command.part]) return false;
      doc.part = command.part;
      break;
    }
    case 'SET_CHAPTER': {
      if (!CHAPTERS.includes(command.chapter)) return false;
      const previousChapter = doc.chapter;
      doc.chapter = command.chapter;
      if (command.chapter === 'movement' && previousChapter !== 'movement' && !reduceMotion.matches) doc.running = true;
      if (view.camera) {
        chapterCamera(command.chapter);
        // The back view sits on the other side of the instrument: never fly through it
        if (Math.sign(view.pos.z) !== Math.sign(view.desiredPos.z)) view.snap = true;
      }
      break;
    }
    case 'TOGGLE_EXPLODED':
      doc.exploded = typeof command.value === 'boolean' ? command.value : !doc.exploded;
      if (view.camera) chapterCamera(doc.chapter);
      break;
    case 'SET_FINISH': {
      if (!FINISH_KEYS.includes(command.finish)) return false;
      doc.finish = command.finish;
      saveFinish();
      break;
    }
    case 'SET_RUNNING': doc.running = typeof command.value === 'boolean' ? command.value : !doc.running; break;
    case 'SET_SPEED': {
      const v = Number(command.speed);
      if (!Number.isFinite(v)) return false;
      doc.speed = Math.min(4, Math.max(0.5, v));
      break;
    }
    default: return false;
  }
  applyDocument();
  return true;
}

function applyDocument() {
  // DOM
  for (const btn of document.querySelectorAll('[data-command-part]')) {
    if (btn.classList.contains('part')) btn.setAttribute('aria-pressed', String(btn.dataset.commandPart === doc.part));
  }
  const note = PART_NOTES[doc.part];
  if (ui.noteTitle) ui.noteTitle.textContent = note.title;
  if (ui.noteBody) ui.noteBody.textContent = note.body;
  if (ui.explode) ui.explode.checked = doc.exploded;
  for (const radio of ui.finishRadios) radio.checked = radio.value === doc.finish;
  if (ui.finishSummary) ui.finishSummary.textContent = FINISHES[doc.finish].summary;
  if (ui.run) {
    ui.run.textContent = doc.running ? 'Pause the movement' : 'Run the movement';
    ui.run.setAttribute('aria-pressed', String(doc.running));
  }
  if (ui.speed) ui.speed.value = String(doc.speed);
  if (ui.speedOut) ui.speedOut.textContent = `${doc.speed.toFixed(1)}×`;
  document.body.dataset.chapter = doc.chapter;

  // 3D
  if (clock3d) {
    clock3d.setFinish(doc.finish);
    clock3d.setHighlight(doc.part);
  }
}

function selectPart(part, scroll) {
  dispatch({ type: 'SELECT_PART', part });
  if (scroll && (doc.chapter === 'hero' || doc.chapter === 'record')) {
    document.getElementById('instrument')?.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
  }
}

// ---------- UI wiring ----------
function initUi() {
  ui.note = document.getElementById('part-note');
  ui.noteTitle = ui.note?.querySelector('h3') || null;
  ui.noteBody = ui.note?.querySelector('p') || null;
  ui.explode = document.getElementById('explode');
  ui.finishRadios = Array.from(document.querySelectorAll('input[name="finish"]'));
  ui.finishSummary = document.getElementById('finish-summary');
  ui.run = document.getElementById('run');
  ui.speed = document.getElementById('speed');
  ui.speedOut = document.getElementById('speed-out');

  for (const btn of document.querySelectorAll('[data-command-part]')) {
    btn.addEventListener('click', () => selectPart(btn.dataset.commandPart, true));
  }
  ui.explode?.addEventListener('change', () => dispatch({ type: 'TOGGLE_EXPLODED', value: ui.explode.checked }));
  for (const radio of ui.finishRadios) {
    radio.addEventListener('change', () => { if (radio.checked) dispatch({ type: 'SET_FINISH', finish: radio.value }); });
  }
  ui.run?.addEventListener('click', () => dispatch({ type: 'SET_RUNNING' }));
  ui.speed?.addEventListener('input', () => dispatch({ type: 'SET_SPEED', speed: ui.speed.value }));

  // Chapter tracking through the middle of the viewport
  const sections = Array.from(document.querySelectorAll('[data-chapter]'));
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) dispatch({ type: 'SET_CHAPTER', chapter: entry.target.dataset.chapter });
      }
    }, { rootMargin: '-45% 0px -45% 0px', threshold: 0 });
    for (const section of sections) io.observe(section);
  }
  reduceMotion.addEventListener?.('change', () => {
    if (reduceMotion.matches) dispatch({ type: 'SET_RUNNING', value: false });
  });
}

// ---------- 3D stage ----------
const CAMERA = {
  // desktop: [position], [target]
  hero: [[0.35, 0.42, 4.9], [-0.92, 0.02, 0]],
  parts: [[0.55, 0.26, 4.35], [-0.62, 0.02, 0]],
  exploded: [[1.3, 0.42, 6.2], [-0.86, 0.0, 0.1]],
  movement: [[1.6, 0.72, -5.9], [1.32, 0.0, 0.1]],
  finish: [[1.2, 0.4, 4.4], [-0.62, 0.04, 0]],
  record: [[0.5, 0.34, 5.8], [-1.15, 0.0, 0]],
};
const MOBILE_CAMERA = {
  // mobile: the clock sits in a short band above the scrolling text; targets lower it below the header
  hero: [[0, 0.1, 4.9], [0, 0.32, 0]],
  parts: [[0.25, 0.12, 4.9], [0.02, 0.34, 0]],
  exploded: [[0.55, 0.15, 5.9], [0.03, 0.34, 0.05]],
  movement: [[0.75, 0.2, -5.3], [0.05, 0.32, -0.05]],
  finish: [[0.4, 0.12, 4.9], [0.05, 0.32, 0]],
  record: [[0.15, 0.12, 5.2], [0.02, 0.34, 0]],
};

const view = {
  camera: null, renderer: null, canvas: null,
  pos: new THREE.Vector3(), target: new THREE.Vector3(),
  desiredPos: new THREE.Vector3(), desiredTarget: new THREE.Vector3(),
  yaw: -0.36, yawTarget: -0.36, pitch: 0.06, pitchTarget: 0.06,
  dragYaw: 0, dragPitch: 0, dragging: false, pointerId: null,
  lastX: 0, lastY: 0, moved: 0,
  explode: 0, shadow: 1, simHours: 4.2, snap: false, paused: false,
  raycaster: new THREE.Raycaster(), pointer: new THREE.Vector2(),
};

function chapterCamera(chapter) {
  const table = isMobile ? MOBILE_CAMERA : CAMERA;
  const key = (chapter === 'parts' && doc.exploded) ? 'exploded' : chapter;
  const [p, t] = table[key] || table.hero;
  view.desiredPos.set(p[0], p[1], p[2]);
  view.desiredTarget.set(t[0], t[1], t[2]);
}

function init3d() {
  view.canvas = document.getElementById('scene');
  try {
    view.renderer = new THREE.WebGLRenderer({ canvas: view.canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (err) {
    showFallback();
    return;
  }
  if (!view.renderer || !view.renderer.getContext()) { showFallback(); return; }

  view.renderer.setClearColor(0x000000, 0);
  view.renderer.outputColorSpace = THREE.SRGBColorSpace;
  view.renderer.toneMapping = THREE.ACESFilmicToneMapping;
  view.renderer.toneMappingExposure = 1.06;

  clock3d = buildClock(view.renderer);
  view.camera = new THREE.PerspectiveCamera(30, 1, 0.1, 60);

  const applySize = () => {
    isMobile = window.innerWidth <= 760;
    // The canvas may be a band (mobile) or the full viewport (desktop): always use its own box
    const w = view.canvas.clientWidth || window.innerWidth;
    const h = view.canvas.clientHeight || window.innerHeight;
    view.renderer.setPixelRatio(QA ? 1 : Math.min(window.devicePixelRatio || 1, isMobile ? 1.5 : 2));
    view.renderer.setSize(w, h, false);
    view.camera.aspect = w / h;
    // On narrow portrait screens widen the vertical field so the clock fits
    view.camera.fov = isMobile ? 34 : 30;
    view.camera.updateProjectionMatrix();
  };
  applySize();
  window.addEventListener('resize', () => { applySize(); chapterCamera(doc.chapter); });

  chapterCamera(doc.chapter);
  view.pos.copy(view.desiredPos);
  view.target.copy(view.desiredTarget);
  if (reduceMotion.matches) { view.pos.copy(view.desiredPos); view.target.copy(view.desiredTarget); }

  // Pointer: drag to tilt the instrument, click to select a part
  const canvas = view.canvas;
  canvas.addEventListener('pointerdown', (e) => {
    view.dragging = true; view.pointerId = e.pointerId; view.lastX = e.clientX; view.lastY = e.clientY; view.moved = 0;
    canvas.classList.add('dragging');
    try { canvas.setPointerCapture(e.pointerId); } catch (_) { /* ignore */ }
  });
  canvas.addEventListener('pointermove', (e) => {
    if (view.dragging && e.pointerId === view.pointerId) {
      const dx = e.clientX - view.lastX, dy = e.clientY - view.lastY;
      view.lastX = e.clientX; view.lastY = e.clientY;
      view.moved += Math.abs(dx) + Math.abs(dy);
      if (!reduceMotion.matches) {
        view.dragYaw = THREE.MathUtils.clamp(view.dragYaw + dx * 0.0045, -0.55, 0.55);
        view.dragPitch = THREE.MathUtils.clamp(view.dragPitch + dy * 0.003, -0.2, 0.2);
      }
    } else if (e.pointerType === 'mouse' && !reduceMotion.matches) {
      canvas.classList.toggle('pointing', hoverPart(e) !== null);
    }
  });
  const endDrag = (e) => {
    if (!view.dragging || e.pointerId !== view.pointerId) return;
    view.dragging = false;
    canvas.classList.remove('dragging');
    try { canvas.releasePointerCapture(e.pointerId); } catch (_) { /* ignore */ }
    if (e.type === 'pointerup' && view.moved < 7) {
      const part = hoverPart(e);
      if (part) {
        if (doc.chapter === 'hero' || doc.chapter === 'record') {
          document.getElementById('instrument')?.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
        }
        dispatch({ type: 'SELECT_PART', part });
      }
    }
  };
  canvas.addEventListener('pointerup', endDrag);
  canvas.addEventListener('pointercancel', endDrag);
  canvas.addEventListener('pointerleave', () => canvas.classList.remove('pointing'));

  document.addEventListener('visibilitychange', () => { view.lastTime = 0; });
  view.lastTime = 0;
  window.__qaPause = () => { view.paused = true; };
  window.__qaResume = () => { if (view.paused) { view.paused = false; view.lastTime = 0; requestAnimationFrame(frame); } };
  requestAnimationFrame(frame);
}

function rayFromEvent(e) {
  const rect = view.canvas.getBoundingClientRect();
  view.pointer.set(((e.clientX - rect.left) / rect.width) * 2 - 1, -((e.clientY - rect.top) / rect.height) * 2 + 1);
  view.raycaster.setFromCamera(view.pointer, view.camera);
  return view.raycaster.intersectObjects(clock3d.pickables, false);
}

function hoverPart(e) {
  if (!clock3d || !view.camera) return null;
  const hits = rayFromEvent(e);
  for (const hit of hits) {
    let node = hit.object;
    while (node) {
      if (node.userData && node.userData.part) return node.userData.part;
      node = node.parent;
    }
  }
  return null;
}

function showFallback() {
  clock3d = null;
  const canvas = document.getElementById('scene');
  const fallback = document.getElementById('fallback');
  if (canvas) canvas.style.display = 'none';
  if (fallback) fallback.hidden = false;
}

function frame(time) {
  if (!view.paused) requestAnimationFrame(frame);
  if (document.hidden || !view.renderer || !clock3d) return;
  if (!view.lastTime) view.lastTime = time;
  const dt = Math.min(0.05, (time - view.lastTime) / 1000);
  view.lastTime = time;

  // Camera
  const still = QA || reduceMotion.matches;
  const k = still ? 1 : 1 - Math.exp(-dt * 3.6);
  if (view.snap) {
    view.pos.copy(view.desiredPos); view.target.copy(view.desiredTarget); view.snap = false;
  } else {
    view.pos.lerp(view.desiredPos, k);
    view.target.lerp(view.desiredTarget, k);
  }
  view.camera.position.copy(view.pos);
  view.camera.lookAt(view.target);

  // Instrument tilt: base pose per chapter plus drag offset
  const baseYaw = doc.chapter === 'movement' ? 0 : (doc.exploded ? -0.98 : -0.36);
  view.yawTarget = baseYaw + view.dragYaw;
  view.pitchTarget = (doc.chapter === 'movement' ? 0.04 : 0.06) + view.dragPitch;
  const rk = still ? 1 : 1 - Math.exp(-dt * 6);
  view.yaw += (view.yawTarget - view.yaw) * rk;
  view.pitch += (view.pitchTarget - view.pitch) * rk;
  clock3d.root.rotation.set(view.pitch, view.yaw, 0);

  // Explode / shadow
  const ek = still ? 1 : 1 - Math.exp(-dt * 6);
  view.explode += ((doc.exploded ? 1 : 0) - view.explode) * ek;
  clock3d.setExploded(view.explode);
  const shadowTarget = (doc.chapter === 'movement' || doc.exploded) ? 0 : 1;
  view.shadow += (shadowTarget - view.shadow) * ek;
  clock3d.setShadowOpacity(view.shadow);

  // Movement
  if (doc.running) {
    view.simHours += dt * 0.5 * doc.speed; // speed 1: 12 simulated hours every 24 s
    const h = view.simHours;
    clock3d.setHands(-(h / 12) * Math.PI * 2, -(h % 12) * (Math.PI * 2), -(h / 12.4167) * Math.PI * 2);
    clock3d.setGears(-(h / 12) * Math.PI * 2);
  }

  view.renderer.render(clock3d.scene, view.camera);
}

// ---------- Start ----------
initUi();
loadFinish();
applyDocument();
init3d();
if (clock3d) { clock3d.setFinish(doc.finish); clock3d.setHighlight(doc.part); }
window.addEventListener('error', (e) => {
  // A late module or WebGL failure still leaves readable content; reveal the drawing fallback
  if (!clock3d && document.getElementById('fallback')) showFallback();
});
