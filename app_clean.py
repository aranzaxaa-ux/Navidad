import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Árbol ASCII & Música",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    #MainMenu, footer, header {visibility: hidden;}
    .stApp {
        background-color: #05070d;
        overflow: hidden;
    }
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe[title="streamlit_components_v1.html_v1"], iframe {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        height: 100dvh !important;
        border: none !important;
        z-index: 1 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Cormorant+Garamond:ital,wght@0,600;1,700&family=Dancing+Script:wght@700&family=Great+Vibes&family=JetBrains+Mono:wght@400;700&family=Playfair+Display:ital,wght@0,600;1,700&family=Plus+Jakarta+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%;
    height: 100%;
    height: 100dvh;
    overflow: hidden;
    background: radial-gradient(circle at 30% 48%, #0d1424 0%, #04060b 85%);
    color: #e2e8f0;
    font-family: 'Plus Jakarta Sans', sans-serif;
    user-select: none;
  }

  #asciiCanvas {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
    z-index: 1;
  }

  /* Botón flotante minimalista para abrir/ocultar la barra de controles */
  .menu-toggle-btn {
    position: fixed;
    top: 16px;
    right: 16px;
    z-index: 200;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: rgba(15, 23, 42, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.18);
    color: #f8fafc;
    font-size: 1.15rem;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    backdrop-filter: blur(10px);
    transition: all 0.25s ease;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.45);
  }
  .menu-toggle-btn:hover {
    background: rgba(30, 41, 59, 0.85);
    border-color: #ffd166;
    transform: scale(1.06);
  }

  /* Barra oculta desplegable (Drawer superior derecho) */
  .hidden-drawer {
    position: fixed;
    top: 64px;
    right: 16px;
    z-index: 190;
    display: flex;
    flex-direction: column;
    gap: 8px;
    background: rgba(10, 15, 28, 0.88);
    border: 1px solid rgba(255, 209, 102, 0.28);
    padding: 12px;
    border-radius: 16px;
    backdrop-filter: blur(14px);
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.7);
    opacity: 0;
    pointer-events: none;
    transform: translateY(-10px) scale(0.96);
    transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
  }
  .hidden-drawer.open {
    opacity: 1;
    pointer-events: auto;
    transform: translateY(0) scale(1);
  }

  .drawer-btn {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.14);
    color: #f8fafc;
    padding: 9px 14px;
    border-radius: 10px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    text-align: left;
    transition: all 0.2s ease;
    white-space: nowrap;
  }
  .drawer-btn:hover {
    background: rgba(255, 209, 102, 0.16);
    border-color: #ffd166;
  }
  .drawer-btn.playing {
    background: linear-gradient(135deg, rgba(255, 196, 90, 0.28), rgba(244, 114, 182, 0.28));
    border-color: #ffd166;
    color: #fffbeb;
  }

  /* Escenario de letras: lado derecho en computadora, gran tamaño */
  .lyrics-stage {
    position: fixed;
    top: 0;
    right: 0;
    width: 55%;
    height: 100%;
    z-index: 15;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 32px 44px 32px 20px;
    pointer-events: none;
    opacity: 0;
    transform: translateX(35px);
    transition: opacity 1.1s cubic-bezier(0.22, 1, 0.36, 1), transform 1.1s cubic-bezier(0.22, 1, 0.36, 1);
  }
  .lyrics-stage.visible {
    opacity: 1;
    transform: translateX(0);
  }

  .lyrics-box {
    width: 100%;
    max-width: 680px;
    text-align: center;
    display: flex;
    flex-direction: column;
    gap: 22px;
  }

  .lyric-prev, .lyric-next {
    font-size: clamp(1.15rem, 2.1vw, 1.65rem);
    color: rgba(226, 232, 240, 0.28);
    transition: all 0.5s ease;
    min-height: 1.5em;
    font-family: 'Cormorant Garamond', serif;
    font-style: italic;
  }

  .lyric-current {
    font-size: clamp(2.1rem, 4.2vw, 3.6rem);
    line-height: 1.32;
    color: #ffffff;
    text-shadow:
      0 0 22px rgba(255, 214, 102, 0.5),
      0 0 42px rgba(147, 197, 253, 0.35);
    min-height: 2.6em;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: baseline;
    gap: 0.22em 0.32em;
  }

  .word-token {
    display: inline-block;
    opacity: 0.14;
    transform: translateY(10px) scale(0.95);
    filter: blur(3px);
    transition: opacity 0.38s ease, transform 0.38s cubic-bezier(0.22, 1, 0.36, 1), filter 0.38s ease, color 0.38s ease;
  }
  .word-token.sung {
    opacity: 1;
    transform: translateY(0) scale(1);
    filter: blur(0);
    color: #fffbeb;
  }
  .word-token.active-beat {
    color: #ffd166;
    transform: translateY(-3px) scale(1.07);
  }

  /* En teléfono: árbol arriba a la izquierda y letra grande abajo/derecha cubriendo buen espacio */
  @media (max-width: 820px) {
    .lyrics-stage {
      top: auto;
      bottom: 0;
      left: 0;
      right: 0;
      width: 100%;
      height: 54%;
      padding: 16px 20px 28px 20px;
      background: linear-gradient(to top, rgba(4, 6, 11, 0.92) 72%, rgba(4, 6, 11, 0) 100%);
      transform: translateY(25px);
    }
    .lyrics-stage.visible {
      transform: translateY(0);
    }
    .lyrics-box {
      gap: 12px;
    }
    .lyric-prev, .lyric-next {
      font-size: clamp(1rem, 4vw, 1.25rem);
    }
    .lyric-current {
      font-size: clamp(1.75rem, 7.2vw, 2.5rem);
      line-height: 1.28;
      min-height: 2.4em;
    }
  }

  /* Modal para editar letra */
  .modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(3, 5, 10, 0.85);
    backdrop-filter: blur(8px);
    z-index: 1000;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 16px;
  }
  .modal-backdrop.open {
    display: flex;
  }
  .modal-card {
    background: #0b101d;
    border: 1px solid rgba(255, 209, 102, 0.4);
    border-radius: 20px;
    padding: 20px;
    width: 100%;
    max-width: 460px;
    box-shadow: 0 0 45px rgba(0, 0, 0, 0.85);
  }
  .modal-card h3 {
    color: #ffd166;
    font-size: 1.05rem;
    margin-bottom: 8px;
    text-align: center;
  }
  .modal-card p {
    color: #94a3b8;
    font-size: 0.78rem;
    margin-bottom: 12px;
    text-align: center;
  }
  .modal-textarea {
    width: 100%;
    height: 180px;
    padding: 10px 12px;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    background: rgba(255, 255, 255, 0.06);
    color: #f8fafc;
    font-size: 0.92rem;
    line-height: 1.5;
    resize: none;
    outline: none;
    margin-bottom: 14px;
  }
  .modal-actions {
    display: flex;
    gap: 10px;
    justify-content: center;
  }
  .btn-secondary {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.2);
    color: #fff;
    padding: 9px 18px;
    border-radius: 999px;
    font-weight: 600;
    cursor: pointer;
  }
  .btn-primary {
    background: linear-gradient(135deg, #f59e0b, #ec4899);
    border: none;
    color: #fff;
    padding: 9px 18px;
    border-radius: 999px;
    font-weight: 700;
    cursor: pointer;
  }
</style>
</head>
<body>
  <canvas id="asciiCanvas"></canvas>

  <!-- Botón discreto y barra oculta desplegable -->
  <button class="menu-toggle-btn" id="menuToggleBtn" onclick="toggleDrawer()" title="Controles">☰</button>
  <div class="hidden-drawer" id="hiddenDrawer">
    <button class="drawer-btn" id="playBtn" onclick="togglePlay()">▶️ Reproducir música</button>
    <button class="drawer-btn" onclick="openLyricsModal()">✏️ Editar letra</button>
    <button class="drawer-btn" onclick="document.getElementById('audioUpload').click()">🎵 Subir canción (MP3)</button>
    <button class="drawer-btn" onclick="resetExperience()">🔄 Reiniciar</button>
  </div>

  <!-- Área limpia únicamente para la letra de la canción -->
  <div class="lyrics-stage" id="lyricsStage">
    <div class="lyrics-box" id="lyricsBox">
      <div class="lyric-prev" id="lyricPrev"></div>
      <div class="lyric-current" id="lyricCurrent"></div>
      <div class="lyric-next" id="lyricNext"></div>
    </div>
  </div>

  <div class="modal-backdrop" id="lyricsModal">
    <div class="modal-card">
      <h3>Letra de la canción</h3>
      <p>Escribe cada verso en una línea nueva. Cada palabra aparecerá con un estilo de escritura distinto.</p>
      <textarea id="lyricsTextarea" class="modal-textarea" placeholder="Escribe aquí la letra línea por línea..."></textarea>
      <div class="modal-actions">
        <button class="btn-secondary" onclick="closeLyricsModal()">Cancelar</button>
        <button class="btn-primary" onclick="saveCustomLyrics()">Guardar y Reproducir</button>
      </div>
    </div>
  </div>

  <input type="file" id="audioUpload" accept="audio/*" style="display:none;">
  <audio id="customAudioPlayer" preload="auto"></audio>

<script>
  // Estilos de escritura distintos que se combinan palabra por palabra
  const wordTypefaces = [
    { family: "'Great Vibes', cursive", weight: "400", style: "normal", sizeMult: 1.24 },
    { family: "'Playfair Display', serif", weight: "700", style: "italic", sizeMult: 0.96 },
    { family: "'Dancing Script', cursive", weight: "700", style: "normal", sizeMult: 1.12 },
    { family: "'Cormorant Garamond', serif", weight: "600", style: "italic", sizeMult: 1.05 },
    { family: "'Cinzel', serif", weight: "600", style: "normal", sizeMult: 0.86 },
    { family: "'Plus Jakarta Sans', sans-serif", weight: "500", style: "normal", sizeMult: 0.88 }
  ];

  function toggleDrawer() {
    document.getElementById("hiddenDrawer").classList.toggle("open");
  }

  // Cerrar barra desplegable al tocar fuera de ella
  document.addEventListener("click", (e) => {
    const drawer = document.getElementById("hiddenDrawer");
    const btn = document.getElementById("menuToggleBtn");
    if (drawer.classList.contains("open") && !drawer.contains(e.target) && !btn.contains(e.target)) {
      drawer.classList.remove("open");
    }
  });

  let lyricsLines = [
    "Hey snow, it's coming today",
    "What should I prepare?",
    "I'm ready to welcome you",
    "Among the gray falling snow",
    "White flowers bloom in the sky",
    "Are you coming down to me?",
    "In this cold winter night",
    "You make the whole world warm",
    "Falling softly like a dream",
    "Snow flower, bloom for us tonight",
    "Every streetlight shines so bright",
    "With you beside me in the snow"
  ];

  function openLyricsModal() {
    document.getElementById("hiddenDrawer").classList.remove("open");
    document.getElementById("lyricsTextarea").value = lyricsLines.join("\n");
    document.getElementById("lyricsModal").classList.add("open");
  }

  function closeLyricsModal() {
    document.getElementById("lyricsModal").classList.remove("open");
  }

  function saveCustomLyrics() {
    const rawLines = document.getElementById("lyricsTextarea").value
      .split("\n")
      .map(l => l.trim())
      .filter(l => l.length > 0);

    if (rawLines.length > 0) {
      lyricsLines = rawLines;
    }
    closeLyricsModal();
    activeLineIndex = -1;
    if (!isPlaying) {
      togglePlay();
    } else {
      elapsedPlayTime = 3.2;
    }
  }

  let audioCtx = null;
  let synthTimer = null;
  let isPlaying = false;
  let usingUploadedAudio = false;
  let elapsedPlayTime = 0;
  let lastTickTime = 0;
  let beatPulse = 0;

  const melodySequence = [
    { note: 329.63, chord: [130.81, 196.00, 246.94], dur: 650 },
    { note: 392.00, chord: null, dur: 650 },
    { note: 493.88, chord: [146.83, 220.00, 261.63], dur: 900 },
    { note: 440.00, chord: null, dur: 450 },
    { note: 392.00, chord: [164.81, 246.94, 293.66], dur: 900 },
    { note: 329.63, chord: null, dur: 450 },
    { note: 293.66, chord: [174.61, 220.00, 261.63], dur: 1100 },
    { note: 329.63, chord: null, dur: 550 },
    { note: 392.00, chord: [130.81, 196.00, 246.94], dur: 700 },
    { note: 523.25, chord: null, dur: 700 },
    { note: 493.88, chord: [146.83, 220.00, 261.63], dur: 850 },
    { note: 392.00, chord: null, dur: 500 },
    { note: 329.63, chord: [196.00, 246.94, 293.66], dur: 1200 }
  ];
  let seqStep = 0;

  function playPianoTone(freq, durationSec, volume = 0.08) {
    if (!audioCtx) return;
    const now = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const osc2 = audioCtx.createOscillator();
    const gain = audioCtx.createGain();

    osc.type = "sine";
    osc.frequency.setValueAtTime(freq, now);

    osc2.type = "triangle";
    osc2.frequency.setValueAtTime(freq * 2, now);

    const subGain = audioCtx.createGain();
    subGain.gain.setValueAtTime(0.15, now);

    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.exponentialRampToValueAtTime(volume, now + 0.04);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + durationSec);

    osc.connect(gain);
    osc2.connect(subGain);
    subGain.connect(gain);
    gain.connect(audioCtx.destination);

    osc.start(now);
    osc2.start(now);
    osc.stop(now + durationSec + 0.05);
    osc2.stop(now + durationSec + 0.05);
  }

  function stepSynthMelody() {
    if (!isPlaying || usingUploadedAudio) return;
    const step = melodySequence[seqStep % melodySequence.length];
    seqStep++;
    beatPulse = 1.0;

    playPianoTone(step.note, step.dur / 1000 * 1.35, 0.09);
    if (step.chord) {
      step.chord.forEach(cFreq => playPianoTone(cFreq, 1.8, 0.035));
    }

    synthTimer = setTimeout(stepSynthMelody, step.dur);
  }

  const audioEl = document.getElementById("customAudioPlayer");
  document.getElementById("audioUpload").addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const url = URL.createObjectURL(file);
    audioEl.src = url;
    usingUploadedAudio = true;
    if (synthTimer) clearTimeout(synthTimer);
    isPlaying = false;
    document.getElementById("hiddenDrawer").classList.remove("open");
    togglePlay();
  });

  function togglePlay() {
    const btn = document.getElementById("playBtn");
    if (!isPlaying) {
      isPlaying = true;
      lastTickTime = performance.now();
      btn.textContent = "⏸️ Pausar música";
      btn.classList.add("playing");

      if (usingUploadedAudio) {
        audioEl.play();
      } else {
        if (!audioCtx) {
          audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        }
        if (audioCtx.state === "suspended") {
          audioCtx.resume();
        }
        stepSynthMelody();
      }
    } else {
      isPlaying = false;
      btn.textContent = "▶️ Reproducir música";
      btn.classList.remove("playing");
      if (usingUploadedAudio) {
        audioEl.pause();
      } else if (synthTimer) {
        clearTimeout(synthTimer);
      }
    }
  }

  function resetExperience() {
    if (synthTimer) clearTimeout(synthTimer);
    if (usingUploadedAudio) {
      audioEl.pause();
      audioEl.currentTime = 0;
    }
    isPlaying = false;
    elapsedPlayTime = 0;
    seqStep = 0;
    activeLineIndex = -1;
    document.getElementById("playBtn").textContent = "▶️ Reproducir música";
    document.getElementById("playBtn").classList.remove("playing");
    document.getElementById("lyricsStage").classList.remove("visible");
    document.getElementById("hiddenDrawer").classList.remove("open");
  }

  let activeLineIndex = -1;
  let currentWordTokens = [];

  function renderLyricLine(index) {
    const prevEl = document.getElementById("lyricPrev");
    const currEl = document.getElementById("lyricCurrent");
    const nextEl = document.getElementById("lyricNext");

    const total = lyricsLines.length;
    const prevIdx = (index - 1 + total) % total;
    const nextIdx = (index + 1) % total;

    prevEl.textContent = index > 0 ? lyricsLines[prevIdx] : "";
    nextEl.textContent = lyricsLines[nextIdx] || "";

    currEl.innerHTML = "";
    currentWordTokens = [];

    const words = lyricsLines[index].split(" ");
    words.forEach((word, wIdx) => {
      const span = document.createElement("span");
      span.className = "word-token";
      span.textContent = word;

      // Asignar una tipografía estética distinta a cada palabra de la frase
      const tf = wordTypefaces[(index * 2 + wIdx) % wordTypefaces.length];
      span.style.fontFamily = tf.family;
      span.style.fontWeight = tf.weight;
      span.style.fontStyle = tf.style;
      span.style.fontSize = `${tf.sizeMult}em`;

      currEl.appendChild(span);
      currentWordTokens.push(span);
    });
  }

  function updateLyricsSync() {
    const stage = document.getElementById("lyricsStage");
    if (elapsedPlayTime < 3.0) {
      stage.classList.remove("visible");
      return;
    }

    stage.classList.add("visible");

    const lyricTime = elapsedPlayTime - 3.0;
    const secondsPerLine = 3.8;
    const lineIdx = Math.floor(lyricTime / secondsPerLine) % lyricsLines.length;
    const lineProgress = (lyricTime % secondsPerLine) / secondsPerLine;

    if (lineIdx !== activeLineIndex) {
      activeLineIndex = lineIdx;
      renderLyricLine(activeLineIndex);
    }

    const totalWords = currentWordTokens.length;
    const wordsToReveal = Math.min(totalWords, Math.floor(lineProgress * (totalWords + 0.6)) + 1);

    currentWordTokens.forEach((token, idx) => {
      if (idx < wordsToReveal) {
        token.classList.add("sung");
        if (idx === wordsToReveal - 1 && beatPulse > 0.35) {
          token.classList.add("active-beat");
        } else {
          token.classList.remove("active-beat");
        }
      } else {
        token.classList.remove("sung", "active-beat");
      }
    });
  }

  // Permitir iniciar la música tocando el lienzo si aún no ha empezado
  const canvas = document.getElementById("asciiCanvas");
  canvas.addEventListener("click", () => {
    if (!isPlaying && elapsedPlayTime === 0) {
      togglePlay();
    }
  });

  const ctx = canvas.getContext("2d");
  let W = 0, H = 0;

  function updateDimensions() {
    const rect = canvas.getBoundingClientRect();
    const newW = Math.max(rect.width || window.innerWidth || document.documentElement.clientWidth, 300);
    const newH = Math.max(rect.height || window.innerHeight || document.documentElement.clientHeight, 400);
    if (newW !== W || newH !== H) {
      W = canvas.width = newW;
      H = canvas.height = newH;
    }
  }
  updateDimensions();
  window.addEventListener("resize", updateDimensions);
  if (typeof ResizeObserver !== "undefined") {
    new ResizeObserver(updateDimensions).observe(document.body);
  }

  const ASCII_CHARS = ["#", "%", "W", "X", "*", "+", "=", "~", "v", "o", "@"];
  const STAR_CHARS = ["*", "+", ".", "·", "❄"];

  const snowParticles = Array.from({ length: 150 }, () => ({
    x: Math.random(),
    y: Math.random(),
    speed: 0.0008 + Math.random() * 0.0018,
    drift: (Math.random() - 0.5) * 0.0008,
    char: STAR_CHARS[Math.floor(Math.random() * STAR_CHARS.length)],
    alpha: 0.25 + Math.random() * 0.65
  }));

  const treePoints = [];

  // Estrella superior
  for (let i = 0; i < 28; i++) {
    const angle = (i / 28) * Math.PI * 2;
    const r = (i % 2 === 0) ? 1.15 : 0.48;
    treePoints.push({
      x: Math.cos(angle) * r,
      y: -11.4 + Math.sin(angle) * r,
      z: (Math.random() - 0.5) * 0.4,
      type: "STAR",
      char: i % 2 === 0 ? "#" : "*"
    });
  }

  // Follaje cónico con luces
  const layers = 36;
  for (let l = 0; l < layers; l++) {
    const progress = l / layers;
    const y = -9.8 + progress * 16.5;
    const wave = 1 + 0.14 * Math.sin(progress * Math.PI * 7);
    const maxRadius = (0.4 + progress * 7.4) * wave;
    const pointsInRing = Math.floor(10 + progress * 44);

    for (let p = 0; p < pointsInRing; p++) {
      const theta = (p / pointsInRing) * Math.PI * 2 + l * 0.45;
      const r = maxRadius * (0.82 + Math.random() * 0.22);
      const isOrnament = Math.random() < 0.17;
      const ornamentColors = ["#ff2a5f", "#ffd166", "#38bdf8", "#f472b6", "#fb923c"];

      treePoints.push({
        x: Math.cos(theta) * r,
        y: y,
        z: Math.sin(theta) * r,
        type: isOrnament ? "LIGHT" : "LEAF",
        color: isOrnament
          ? ornamentColors[(l + p) % ornamentColors.length]
          : (Math.random() > 0.35 ? "#22c55e" : "#15803d"),
        char: isOrnament ? "O" : ASCII_CHARS[(l + p) % ASCII_CHARS.length],
        phase: Math.random() * Math.PI * 2
      });
    }
  }

  // Tronco
  for (let ty = 6.8; ty <= 8.6; ty += 0.45) {
    for (let a = 0; a < 12; a++) {
      const ang = (a / 12) * Math.PI * 2;
      treePoints.push({
        x: Math.cos(ang) * 1.15,
        y: ty,
        z: Math.sin(ang) * 1.15,
        type: "TRUNK",
        color: "#b45309",
        char: "#"
      });
    }
  }

  // Regalos en la base
  const giftBoxes = [
    { cx: -5.4, cy: 7.7, cz: 1.5, w: 2.3, h: 1.7, d: 2.1, color: "#3b82f6" },
    { cx: 5.5,  cy: 7.6, cz: 1.2, w: 2.5, h: 1.8, d: 2.2, color: "#ef4444" },
    { cx: -2.4, cy: 8.0, cz: 3.1, w: 1.8, h: 1.4, d: 1.8, color: "#f59e0b" },
    { cx: 2.6,  cy: 8.0, cz: 3.0, w: 1.9, h: 1.4, d: 1.8, color: "#10b981" }
  ];

  giftBoxes.forEach((g) => {
    for (let gx = -g.w / 2; gx <= g.w / 2; gx += 0.55) {
      for (let gy = -g.h / 2; gy <= g.h / 2; gy += 0.55) {
        for (let gz = -g.d / 2; gz <= g.d / 2; gz += 0.65) {
          if (Math.abs(gx) > g.w / 2 - 0.5 || Math.abs(gy) > g.h / 2 - 0.5 || Math.abs(gz) > g.d / 2 - 0.5) {
            const isRibbon = Math.abs(gx) < 0.32 || Math.abs(gy) < 0.32;
            treePoints.push({
              x: g.cx + gx,
              y: g.cy + gy,
              z: g.cz + gz,
              type: "GIFT",
              color: isRibbon ? "#fef08a" : g.color,
              char: isRibbon ? "+" : "X"
            });
          }
        }
      }
    }
  });

  let rotAngle = 0;
  let treeShiftX = 0;
  let treeShiftY = 0;
  let treeScaleFactor = 1.0;
  let frame = 0;

  function animate(now) {
    frame++;
    if (frame % 30 === 0) updateDimensions();

    if (isPlaying) {
      const dt = (now - lastTickTime) / 1000;
      lastTickTime = now;
      if (usingUploadedAudio && !audioEl.paused) {
        elapsedPlayTime = audioEl.currentTime;
      } else {
        elapsedPlayTime += dt;
      }
    } else {
      lastTickTime = now;
    }

    beatPulse *= 0.91;
    updateLyricsSync();

    ctx.clearRect(0, 0, W, H);

    const isShifted = elapsedPlayTime >= 3.0;
    const isMobile = W <= 820;

    // Arbolito fijo en el lado izquierdo en computadora, y arriba-izquierda en teléfono cuando inicia la letra
    const targetX = isShifted
      ? (isMobile ? W * 0.34 : W * 0.24)
      : (isMobile ? W * 0.5 : W * 0.26);
    const targetY = isShifted
      ? (isMobile ? H * 0.26 : H * 0.5)
      : (isMobile ? H * 0.48 : H * 0.5);
    const targetScale = isShifted
      ? (isMobile ? 0.58 : 0.92)
      : (isMobile ? 0.92 : 0.98);

    if (treeShiftX === 0) {
      treeShiftX = targetX;
      treeShiftY = targetY;
      treeScaleFactor = targetScale;
    }
    treeShiftX += (targetX - treeShiftX) * 0.06;
    treeShiftY += (targetY - treeShiftY) * 0.06;
    treeScaleFactor += (targetScale - treeScaleFactor) * 0.06;

    // Nieve y estrellas
    ctx.font = "12px 'JetBrains Mono', monospace";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";

    for (const s of snowParticles) {
      s.y += s.speed * (1 + beatPulse * 0.8);
      s.x += s.drift;
      if (s.y > 1) s.y = 0;
      if (s.x > 1) s.x = 0;
      if (s.x < 0) s.x = 1;

      ctx.fillStyle = "#cbd5e1";
      ctx.globalAlpha = s.alpha * (0.7 + 0.3 * Math.sin(now * 0.003 + s.x * 20));
      ctx.fillText(s.char, s.x * W, s.y * H);
    }

    // Proyección 3D del árbol ASCII
    rotAngle += 0.015;
    const cosA = Math.cos(rotAngle);
    const sinA = Math.sin(rotAngle);
    const responsiveBase = Math.min(W * 0.056, H * 0.039);
    const baseUnit = responsiveBase * treeScaleFactor * (1 + beatPulse * 0.03);
    const fov = 26;

    const projected = treePoints.map((pt) => {
      const rx = pt.x * cosA - pt.z * sinA;
      const rz = pt.x * sinA + pt.z * cosA;
      const depth = fov / (fov + rz + 10);
      return {
        sx: treeShiftX + rx * baseUnit * depth,
        sy: treeShiftY + pt.y * baseUnit * depth,
        rz: rz,
        depth: depth,
        pt: pt
      };
    });

    projected.sort((a, b) => b.rz - a.rz);

    for (const item of projected) {
      const { sx, sy, depth, pt } = item;
      const fontSize = Math.max(8, Math.round((isMobile ? 11 : 13.5) * depth * treeScaleFactor));
      ctx.font = `700 ${fontSize}px 'JetBrains Mono', monospace`;

      if (pt.type === "STAR") {
        ctx.fillStyle = "#fde047";
        ctx.shadowBlur = 14 + beatPulse * 10;
        ctx.shadowColor = "#facc15";
        ctx.globalAlpha = 0.95;
      } else if (pt.type === "LIGHT") {
        const twinkle = 0.55 + 0.45 * Math.sin(now * 0.006 + pt.phase);
        ctx.fillStyle = pt.color;
        ctx.shadowBlur = 10 + beatPulse * 12;
        ctx.shadowColor = pt.color;
        ctx.globalAlpha = twinkle;
      } else {
        ctx.fillStyle = pt.color;
        ctx.shadowBlur = 0;
        ctx.globalAlpha = Math.max(0.32, Math.min(0.95, depth * 0.95));
      }

      ctx.fillText(pt.char, sx, sy);
    }

    ctx.shadowBlur = 0;
    ctx.globalAlpha = 1;
    requestAnimationFrame(animate);
  }

  requestAnimationFrame(animate);
</script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=False)
