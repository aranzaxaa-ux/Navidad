import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Snow Flower - ASCII Christmas Tree",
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

html_code = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Cormorant+Garamond:ital,wght@0,600;1,600&family=Dancing+Script:wght@600;700&family=Great+Vibes&family=JetBrains+Mono:wght@400;700&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%;
    height: 100%;
    height: 100dvh;
    overflow: hidden;
    background: radial-gradient(circle at 50% 42%, #0c1220 0%, #04060b 85%);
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

  /* Panel de telemetría inferior izquierdo (visible en escritorio) */
  .code-hud {
    position: fixed;
    bottom: 72px;
    left: 20px;
    z-index: 10;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    line-height: 1.5;
    color: rgba(148, 163, 184, 0.78);
    pointer-events: none;
    background: rgba(5, 8, 15, 0.6);
    padding: 8px 12px;
    border-left: 2px solid rgba(255, 196, 90, 0.6);
    border-radius: 0 8px 8px 0;
    backdrop-filter: blur(4px);
    transition: opacity 0.5s ease;
  }
  .code-hud span.hl-gold { color: #ffc45a; }
  .code-hud span.hl-green { color: #4ade80; }
  .code-hud span.hl-pink { color: #f472b6; }

  /* Contenedor de letras sincronizadas (escritorio: mitad derecha) */
  .lyrics-stage {
    position: fixed;
    top: 0;
    right: 0;
    width: 54%;
    height: calc(100% - 76px);
    z-index: 15;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 24px 36px;
    pointer-events: none;
    opacity: 0;
    transform: translateX(40px);
    transition: opacity 1.1s cubic-bezier(0.22, 1, 0.36, 1), transform 1.1s cubic-bezier(0.22, 1, 0.36, 1);
  }
  .lyrics-stage.visible {
    opacity: 1;
    transform: translateX(0);
  }

  .song-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: clamp(0.66rem, 1.2vw, 0.76rem);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #ffd166;
    background: rgba(255, 209, 102, 0.12);
    border: 1px solid rgba(255, 209, 102, 0.32);
    padding: 5px 14px;
    border-radius: 999px;
    margin-bottom: 14px;
    box-shadow: 0 0 20px rgba(255, 209, 102, 0.18);
    max-width: 90vw;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .lyrics-box {
    width: 100%;
    max-width: 560px;
    text-align: center;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }

  .lyric-prev, .lyric-next {
    font-size: clamp(0.95rem, 1.7vw, 1.3rem);
    color: rgba(226, 232, 240, 0.34);
    transition: all 0.5s ease;
    min-height: 1.5em;
  }

  .lyric-current {
    font-size: clamp(1.5rem, 3vw, 2.5rem);
    line-height: 1.35;
    color: #ffffff;
    text-shadow:
      0 0 18px rgba(255, 214, 102, 0.55),
      0 0 38px rgba(147, 197, 253, 0.4);
    min-height: 2.6em;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
    gap: 0.28em;
  }

  .word-token {
    display: inline-block;
    opacity: 0.18;
    transform: translateY(8px) scale(0.96);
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
    transform: translateY(-2px) scale(1.06);
  }

  /* Adaptación responsiva para celulares y tablets verticales */
  @media (max-width: 820px) {
    .lyrics-stage {
      top: auto;
      bottom: 72px;
      left: 0;
      right: 0;
      width: 100%;
      height: 44%;
      padding: 10px 18px;
      background: linear-gradient(to top, rgba(4, 6, 11, 0.94) 68%, rgba(4, 6, 11, 0) 100%);
      transform: translateY(30px);
    }
    .lyrics-stage.visible {
      transform: translateY(0);
    }
    .code-hud {
      display: none;
    }
    .lyrics-box {
      gap: 8px;
    }
    .song-badge {
      margin-bottom: 8px;
      padding: 4px 12px;
    }
    .lyric-prev, .lyric-next {
      font-size: clamp(0.85rem, 3.6vw, 1.05rem);
    }
    .lyric-current {
      font-size: clamp(1.25rem, 5.2vw, 1.85rem);
      min-height: 2.3em;
    }
  }

  /* Barra de controles inferior responsiva */
  .controls-bar {
    position: fixed;
    bottom: 14px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 100;
    display: flex;
    gap: 6px;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    width: 96vw;
    max-width: 840px;
  }
  .glass-btn {
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(255, 255, 255, 0.24);
    color: #f8fafc;
    padding: 7px 12px;
    border-radius: 999px;
    font-size: clamp(0.72rem, 2.5vw, 0.8rem);
    font-weight: 600;
    cursor: pointer;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.55);
    transition: all 0.22s ease;
  }
  .glass-btn:hover {
    background: rgba(30, 41, 59, 0.92);
    border-color: #ffd166;
    transform: translateY(-2px);
  }
  .glass-btn.playing {
    background: linear-gradient(135deg, rgba(255, 196, 90, 0.28), rgba(244, 114, 182, 0.28));
    border-color: #ffd166;
    color: #fffbeb;
  }

  /* Modal para editar canción y letra */
  .modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(3, 5, 10, 0.84);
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
  .modal-input {
    width: 100%;
    padding: 9px 12px;
    border-radius: 10px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    background: rgba(255, 255, 255, 0.06);
    color: #fff;
    font-size: 0.9rem;
    margin-bottom: 10px;
    outline: none;
  }
  .modal-textarea {
    width: 100%;
    height: 160px;
    padding: 10px 12px;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    background: rgba(255, 255, 255, 0.06);
    color: #f8fafc;
    font-size: 0.88rem;
    line-height: 1.45;
    resize: none;
    outline: none;
    margin-bottom: 14px;
  }
  .modal-actions {
    display: flex;
    gap: 10px;
    justify-content: center;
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

  <div class="code-hud" id="codeHud">
    <div><span class="hl-pink">christmas_tree.py</span> &nbsp;|&nbsp; <span class="hl-green">running · 30 fps</span></div>
    <div>rotation: <span class="hl-gold" id="hudRot">0.00°</span> &nbsp; lights: <span class="hl-gold">176</span></div>
    <div>font: <span class="hl-gold" id="hudFont">Cursiva Romántica</span></div>
  </div>

  <div class="lyrics-stage" id="lyricsStage">
    <div class="song-badge" id="songTitleDisplay">❄️ Snow Flower — V & Peakboy</div>
    <div class="lyrics-box" id="lyricsBox">
      <div class="lyric-prev" id="lyricPrev"></div>
      <div class="lyric-current" id="lyricCurrent"></div>
      <div class="lyric-next" id="lyricNext"></div>
    </div>
  </div>

  <div class="controls-bar">
    <button class="glass-btn" id="playBtn" onclick="togglePlay()">▶️ Reproducir Snow Flower</button>
    <button class="glass-btn" id="fontBtn" onclick="cycleFont()">✍️ Cursiva Romántica</button>
    <button class="glass-btn" onclick="openLyricsModal()">✏️ Editar Letra</button>
    <button class="glass-btn" onclick="document.getElementById('audioUpload').click()">🎵 Subir MP3</button>
    <button class="glass-btn" onclick="resetExperience()">🔄 Reiniciar</button>
  </div>

  <div class="modal-backdrop" id="lyricsModal">
    <div class="modal-card">
      <h3>Personalizar Canción y Letra</h3>
      <p>Escribe el título y cada verso en una línea nueva. Se sincronizarán automáticamente con la melodía.</p>
      <input type="text" id="songTitleInput" class="modal-input" placeholder="Título - Artista">
      <textarea id="lyricsTextarea" class="modal-textarea" placeholder="Escribe aquí la letra línea por línea..."></textarea>
      <div class="modal-actions">
        <button class="glass-btn" onclick="closeLyricsModal()">Cancelar</button>
        <button class="btn-primary" onclick="saveCustomLyrics()">Aplicar y Cantar</button>
      </div>
    </div>
  </div>

  <input type="file" id="audioUpload" accept="audio/*" style="display:none;">
  <audio id="customAudioPlayer" preload="auto"></audio>

<script>
  const fontStyles = [
    { name: "Cursiva Romántica", family: "'Great Vibes', cursive", weight: "400", scale: 1.22 },
    { name: "Editorial Elegante", family: "'Cormorant Garamond', serif", weight: "600", scale: 1.06 },
    { name: "Manuscrita Suave", family: "'Dancing Script', cursive", weight: "700", scale: 1.1 },
    { name: "Cinematográfica", family: "'Cinzel', serif", weight: "600", scale: 0.92 },
    { name: "Moderna Limpia", family: "'Plus Jakarta Sans', sans-serif", weight: "600", scale: 0.95 }
  ];
  let currentFontIdx = 0;

  function applyFontStyle() {
    const f = fontStyles[currentFontIdx];
    const box = document.getElementById("lyricsBox");
    box.style.fontFamily = f.family;
    box.style.fontWeight = f.weight;
    document.getElementById("lyricCurrent").style.transform = `scale(${f.scale})`;
    document.getElementById("fontBtn").textContent = "✍️ " + f.name;
    document.getElementById("hudFont").textContent = f.name;
  }

  function cycleFont() {
    currentFontIdx = (currentFontIdx + 1) % fontStyles.length;
    applyFontStyle();
  }

  let currentSongTitle = "❄️ Snow Flower — V & Peakboy";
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
    document.getElementById("songTitleInput").value = currentSongTitle;
    document.getElementById("lyricsTextarea").value = lyricsLines.join("\n");
    document.getElementById("lyricsModal").classList.add("open");
  }

  function closeLyricsModal() {
    document.getElementById("lyricsModal").classList.remove("open");
  }

  function saveCustomLyrics() {
    const titleVal = document.getElementById("songTitleInput").value.trim();
    const rawLines = document.getElementById("lyricsTextarea").value
      .split("\n")
      .map(l => l.trim())
      .filter(l => l.length > 0);

    if (titleVal) {
      currentSongTitle = titleVal;
      document.getElementById("songTitleDisplay").textContent = currentSongTitle;
    }
    if (rawLines.length > 0) {
      lyricsLines = rawLines;
    }
    closeLyricsModal();
    activeLineIndex = -1;
    if (!isPlaying) {
      togglePlay();
    } else {
      elapsedPlayTime = 4.2;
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
    currentSongTitle = "🎵 " + file.name.replace(/\.[^/.]+$/, "");
    document.getElementById("songTitleDisplay").textContent = currentSongTitle;
    if (synthTimer) clearTimeout(synthTimer);
    isPlaying = false;
    togglePlay();
  });

  function togglePlay() {
    const btn = document.getElementById("playBtn");
    if (!isPlaying) {
      isPlaying = true;
      lastTickTime = performance.now();
      btn.textContent = "⏸️ Pausar";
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
      btn.textContent = "▶️ Reproducir";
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
    document.getElementById("playBtn").textContent = "▶️ Reproducir Snow Flower";
    document.getElementById("playBtn").classList.remove("playing");
    document.getElementById("lyricsStage").classList.remove("visible");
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
    words.forEach((word) => {
      const span = document.createElement("span");
      span.className = "word-token";
      span.textContent = word;
      currEl.appendChild(span);
      currentWordTokens.push(span);
    });
  }

  function updateLyricsSync() {
    const stage = document.getElementById("lyricsStage");
    if (elapsedPlayTime < 4.0) {
      stage.classList.remove("visible");
      return;
    }

    stage.classList.add("visible");

    const lyricTime = elapsedPlayTime - 4.0;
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

  const canvas = document.getElementById("asciiCanvas");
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

  applyFontStyle();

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

    const isShifted = elapsedPlayTime >= 4.0;
    const isMobile = W <= 820;

    // Ajuste preciso de posición y escala para computadora y teléfono móvil
    const targetX = isShifted ? (isMobile ? W * 0.5 : W * 0.25) : W * 0.5;
    const targetY = isShifted
      ? (isMobile ? H * 0.27 : H * 0.47)
      : (isMobile ? H * 0.44 : H * 0.47);
    const targetScale = isShifted
      ? (isMobile ? 0.58 : 0.85)
      : (isMobile ? 0.92 : 1.0);

    if (treeShiftX === 0) {
      treeShiftX = targetX;
      treeShiftY = targetY;
      treeScaleFactor = targetScale;
    }
    treeShiftX += (targetX - treeShiftX) * 0.06;
    treeShiftY += (targetY - treeShiftY) * 0.06;
    treeScaleFactor += (targetScale - treeScaleFactor) * 0.06;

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

    rotAngle += 0.015;
    document.getElementById("hudRot").textContent = ((rotAngle * 180 / Math.PI) % 360).toFixed(1) + "°";

    const cosA = Math.cos(rotAngle);
    const sinA = Math.sin(rotAngle);
    // Escala adaptativa que evita que el árbol se corte en pantallas estrechas o bajas
    const responsiveBase = Math.min(W * 0.055, H * 0.036);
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
      const fontSize = Math.max(8, Math.round((isMobile ? 11 : 13) * depth * treeScaleFactor));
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

    const labelY = treeShiftY + 10.6 * baseUnit;
    const labelSize = Math.max(10, Math.round((isMobile ? 12 : 14) * treeScaleFactor));
    ctx.font = `700 ${labelSize}px 'JetBrains Mono', monospace`;
    ctx.shadowBlur = 10;
    ctx.shadowColor = "#ffd166";

    const bannerText = "M E R R Y   C H R I S T M A S";
    const bannerColors = ["#ef4444", "#ffd166", "#22c55e"];
    const charSpacing = labelSize * 0.66;
    const startX = treeShiftX - ((bannerText.length - 1) * charSpacing) / 2;

    for (let i = 0; i < bannerText.length; i++) {
      if (bannerText[i] === " ") continue;
      ctx.fillStyle = bannerColors[(i + Math.floor(now / 450)) % bannerColors.length];
      ctx.globalAlpha = 0.92;
      ctx.fillText(bannerText[i], startX + i * charSpacing, labelY);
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
