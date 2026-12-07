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
    background: radial-gradient(circle at 28% 48%, #0d1424 0%, #04060b 85%);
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

  /* Barra oculta desplegable */
  .hidden-drawer {
    position: fixed;
    top: 64px;
    right: 16px;
    z-index: 190;
    display: flex;
    flex-direction: column;
    gap: 8px;
    background: rgba(10, 15, 28, 0.9);
    border: 1px solid rgba(255, 209, 102, 0.28);
    padding: 12px;
    border-radius: 16px;
    backdrop-filter: blur(14px);
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.75);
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

  /* Escenario de letras: lado derecho en computadora */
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
    transition: opacity 0.32s ease, transform 0.32s cubic-bezier(0.22, 1, 0.36, 1), filter 0.32s ease, color 0.32s ease;
  }
  .word-token.sung {
    opacity: 1;
    transform: translateY(0) scale(1);
    filter: blur(0);
    color: #fffbeb;
  }
  .word-token.active-beat {
    color: #ffd166;
    transform: translateY(-3px) scale(1.08);
  }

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

  /* Modal para editar letra con marcas de tiempo opcionales */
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
    max-width: 480px;
    box-shadow: 0 0 45px rgba(0, 0, 0, 0.85);
  }
  .modal-card h3 {
    color: #ffd166;
    font-size: 1.05rem;
    margin-bottom: 6px;
    text-align: center;
  }
  .modal-card p {
    color: #94a3b8;
    font-size: 0.78rem;
    line-height: 1.45;
    margin-bottom: 12px;
    text-align: center;
  }
  .modal-textarea {
    width: 100%;
    height: 195px;
    padding: 10px 12px;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    background: rgba(255, 255, 255, 0.06);
    color: #f8fafc;
    font-size: 0.88rem;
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

  <button class="menu-toggle-btn" id="menuToggleBtn" onclick="toggleDrawer()" title="Controles">☰</button>
  <div class="hidden-drawer" id="hiddenDrawer">
    <button class="drawer-btn" id="playBtn" onclick="togglePlay()">▶️ Reproducir música</button>
    <button class="drawer-btn" onclick="openLyricsModal()">✏️ Editar letra</button>
    <button class="drawer-btn" onclick="document.getElementById('audioUpload').click()">🎵 Subir canción (MP3)</button>
    <button class="drawer-btn" onclick="resetExperience()">🔄 Reiniciar</button>
  </div>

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
      <p>Escribe cada verso en una línea nueva. Si subes tu MP3, puedes poner el segundo exacto así: <b>[00:15] Tu verso</b> para que quede idéntico al ritmo.</p>
      <textarea id="lyricsTextarea" class="modal-textarea" placeholder="[00:14] Hey snow, it's coming today&#10;[00:18] What should I prepare?"></textarea>
      <div class="modal-actions">
        <button class="btn-secondary" onclick="closeLyricsModal()">Cancelar</button>
        <button class="btn-primary" onclick="saveCustomLyrics()">Guardar y Reproducir</button>
      </div>
    </div>
  </div>

  <input type="file" id="audioUpload" accept="audio/*" style="display:none;">
  <audio id="customAudioPlayer" preload="auto" crossorigin="anonymous"></audio>

<script>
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

  document.addEventListener("click", (e) => {
    const drawer = document.getElementById("hiddenDrawer");
    const btn = document.getElementById("menuToggleBtn");
    if (drawer.classList.contains("open") && !drawer.contains(e.target) && !btn.contains(e.target)) {
      drawer.classList.remove("open");
    }
  });

  // Letra por defecto (soporta formato LRC [mm:ss] o texto libre)
  let rawLyricsText = `[00:03] Hey snow, it's coming today
[00:07] What should I prepare?
[00:11] I'm ready to welcome you
[00:15] Among the gray falling snow
[00:19] White flowers bloom in the sky
[00:23] Are you coming down to me?
[00:27] In this cold winter night
[00:31] You make the whole world warm
[00:35] Falling softly like a dream
[00:39] Snow flower, bloom for us tonight
[00:43] Every streetlight shines so bright
[00:47] With you beside me in the snow`;

  let parsedLyrics = [];

  function parseLyrics(text) {
    const lines = text.split("\n").map(l => l.trim()).filter(l => l.length > 0);
    const timeRegex = /^\[(\d{1,2}):(\d{2}(?:\.\d+)?)\]\s*(.*)$/;
    const hasTimestamps = lines.some(l => timeRegex.test(l));

    if (hasTimestamps) {
      const entries = [];
      for (const line of lines) {
        const match = line.match(timeRegex);
        if (match) {
          const mins = parseInt(match[1], 10);
          const secs = parseFloat(match[2]);
          const content = match[3].trim();
          if (content) {
            entries.push({ time: mins * 60 + secs, text: content });
          }
        } else {
          const prevTime = entries.length > 0 ? entries[entries.length - 1].time + 3.8 : 3.0;
          entries.push({ time: prevTime, text: line });
        }
      }
      entries.sort((a, b) => a.time - b.time);
      for (let i = 0; i < entries.length; i++) {
        entries[i].endTime = (i < entries.length - 1) ? entries[i + 1].time : entries[i].time + 4.5;
      }
      return { hasTimestamps: true, entries };
    } else {
      return {
        hasTimestamps: false,
        entries: lines.map((line, idx) => ({
          time: 3.0 + idx * 3.8,
          endTime: 3.0 + (idx + 1) * 3.8,
          text: line
        }))
      };
    }
  }

  let lyricsData = parseLyrics(rawLyricsText);

  function openLyricsModal() {
    document.getElementById("hiddenDrawer").classList.remove("open");
    document.getElementById("lyricsTextarea").value = rawLyricsText;
    document.getElementById("lyricsModal").classList.add("open");
  }

  function closeLyricsModal() {
    document.getElementById("lyricsModal").classList.remove("open");
  }

  function saveCustomLyrics() {
    const val = document.getElementById("lyricsTextarea").value.trim();
    if (val.length > 0) {
      rawLyricsText = val;
      lyricsData = parseLyrics(rawLyricsText);
    }
    closeLyricsModal();
    activeLineIndex = -1;
    if (!isPlaying) {
      togglePlay();
    }
  }

  let audioCtx = null;
  let analyser = null;
  let freqData = null;
  let mediaSourceNode = null;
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
    activeLineIndex = -1;
    document.getElementById("hiddenDrawer").classList.remove("open");
    togglePlay();
  });

  function setupAudioAnalyser() {
    if (!audioCtx) {
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    }
    if (audioCtx.state === "suspended") {
      audioCtx.resume();
    }
    if (usingUploadedAudio && !mediaSourceNode) {
      try {
        mediaSourceNode = audioCtx.createMediaElementSource(audioEl);
        analyser = audioCtx.createAnalyser();
        analyser.fftSize = 128;
        freqData = new Uint8Array(analyser.frequencyBinCount);
        mediaSourceNode.connect(analyser);
        analyser.connect(audioCtx.destination);
      } catch (err) {
        // Fallback si ya estaba conectado
      }
    }
  }

  function togglePlay() {
    const btn = document.getElementById("playBtn");
    if (!isPlaying) {
      isPlaying = true;
      lastTickTime = performance.now();
      btn.textContent = "⏸️ Pausar música";
      btn.classList.add("playing");

      setupAudioAnalyser();

      if (usingUploadedAudio) {
        audioEl.play();
      } else {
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

    const entries = lyricsData.entries;
    const total = entries.length;
    const prevIdx = (index - 1 + total) % total;
    const nextIdx = (index + 1) % total;

    prevEl.textContent = index > 0 ? entries[prevIdx].text : "";
    nextEl.textContent = index < total - 1 ? entries[nextIdx].text : "";

    currEl.innerHTML = "";
    currentWordTokens = [];

    const words = entries[index].text.split(" ");
    words.forEach((word, wIdx) => {
      const span = document.createElement("span");
      span.className = "word-token";
      span.textContent = word;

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
    const entries = lyricsData.entries;
    if (!entries || entries.length === 0) return;

    const firstStart = entries[0].time;
    if (elapsedPlayTime < Math.min(2.8, firstStart)) {
      stage.classList.remove("visible");
      return;
    }

    stage.classList.add("visible");

    let lineIdx = 0;
    let lineProgress = 0;

    if (lyricsData.hasTimestamps) {
      for (let i = 0; i < entries.length; i++) {
        if (elapsedPlayTime >= entries[i].time) {
          lineIdx = i;
        } else {
          break;
        }
      }
      const curr = entries[lineIdx];
      const dur = Math.max(1.2, curr.endTime - curr.time);
      lineProgress = Math.min(1, Math.max(0, (elapsedPlayTime - curr.time) / dur));
    } else if (usingUploadedAudio && audioEl.duration && isFinite(audioEl.duration) && audioEl.duration > 6) {
      // Distribuir automáticamente a lo largo de la duración real de la pista MP3 subida
      const usableDuration = Math.max(4, audioEl.duration - 4.0);
      const songPos = Math.max(0, elapsedPlayTime - 3.0);
      const secPerLine = usableDuration / entries.length;
      lineIdx = Math.min(entries.length - 1, Math.floor(songPos / secPerLine));
      lineProgress = (songPos % secPerLine) / secPerLine;
    } else {
      const lyricTime = elapsedPlayTime - 3.0;
      const secondsPerLine = 3.8;
      lineIdx = Math.floor(lyricTime / secondsPerLine) % entries.length;
      lineProgress = (lyricTime % secondsPerLine) / secondsPerLine;
    }

    if (lineIdx !== activeLineIndex) {
      activeLineIndex = lineIdx;
      renderLyricLine(activeLineIndex);
    }

    const totalWords = currentWordTokens.length;
    const wordsToReveal = Math.min(totalWords, Math.floor(lineProgress * (totalWords + 0.55)) + 1);

    currentWordTokens.forEach((token, idx) => {
      if (idx < wordsToReveal) {
        token.classList.add("sung");
        if (idx === wordsToReveal - 1 && beatPulse > 0.32) {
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

  // =========================================================
  // 1. ESTRELLA 3D DE 5 PICOS BIEN DEFINIDOS EN LA PUNTA
  // =========================================================
  const starCenterY = -11.45;
  const starOuterR = 1.65;
  const starInnerR = 0.66;
  const starVertices = [];

  for (let i = 0; i < 10; i++) {
    // Empezar exactamente apuntando hacia arriba (-PI/2)
    const ang = -Math.PI / 2 + (i * Math.PI) / 5;
    const r = i % 2 === 0 ? starOuterR : starInnerR;
    starVertices.push({
      x: Math.cos(ang) * r,
      y: Math.sin(ang) * r
    });
  }

  // Rellenar y delinear los 5 picos de la estrella en 3D con volumen
  for (let i = 0; i < 10; i++) {
    const v1 = starVertices[i];
    const v2 = starVertices[(i + 1) % 10];
    // Contorno brillante de los picos
    for (let s = 0; s <= 7; s++) {
      const t = s / 7;
      const px = v1.x + (v2.x - v1.x) * t;
      const py = v1.y + (v2.y - v1.y) * t;
      for (const zOff of [-0.18, 0.18]) {
        treePoints.push({
          x: px,
          y: starCenterY + py,
          z: zOff,
          type: "STAR",
          char: s % 2 === 0 ? "*" : "#"
        });
      }
    }
    // Relleno interno desde el centro hacia cada pico para dar grosor 3D
    for (let d = 0.25; d <= 0.85; d += 0.3) {
      treePoints.push({
        x: v1.x * d,
        y: starCenterY + v1.y * d,
        z: (1 - d) * 0.45,
        type: "STAR",
        char: "+"
      });
      treePoints.push({
        x: v1.x * d,
        y: starCenterY + v1.y * d,
        z: -(1 - d) * 0.45,
        type: "STAR",
        char: "+"
      });
    }
  }

  // =========================================================
  // 2. PINITO SÚPER TUPIDO (FOLLAJE EXTERNO + RELLENO INTERNO + LUCES)
  // =========================================================
  const layers = 46;
  const greenShades = ["#22c55e", "#16a34a", "#15803d", "#4ade80", "#10b981"];
  const ornamentColors = ["#ff2a5f", "#ffd166", "#38bdf8", "#f472b6", "#fb923c", "#a855f7"];

  for (let l = 0; l < layers; l++) {
    const progress = l / layers; // 0 arriba -> 1 abajo
    const y = -9.6 + progress * 16.4;
    // Silueta escalonada de ramas de pino natural
    const branchTier = 1 + 0.16 * Math.sin(progress * Math.PI * 8);
    const maxRadius = (0.45 + progress * 7.5) * branchTier;

    // A) Capa externa densa con luces de colores
    const outerPoints = Math.floor(16 + progress * 64);
    for (let p = 0; p < outerPoints; p++) {
      const theta = (p / outerPoints) * Math.PI * 2 + l * 0.38;
      const r = maxRadius * (0.86 + Math.random() * 0.18);
      // Guirnalda espiral + luces distribuidas
      const isSpiralLight = Math.abs(Math.sin(theta * 2 + progress * 14)) > 0.92;
      const isOrnament = isSpiralLight || Math.random() < 0.16;

      treePoints.push({
        x: Math.cos(theta) * r,
        y: y,
        z: Math.sin(theta) * r,
        type: isOrnament ? "LIGHT" : "LEAF",
        color: isOrnament
          ? ornamentColors[(l + p) % ornamentColors.length]
          : greenShades[(l + p) % greenShades.length],
        char: isOrnament ? "O" : ASCII_CHARS[(l + p) % ASCII_CHARS.length],
        phase: Math.random() * Math.PI * 2
      });
    }

    // B) Relleno volumétrico interno para que el centro jamás se vea hueco
    const innerRings = progress > 0.15 ? 2 : 1;
    for (let ir = 1; ir <= innerRings; ir++) {
      const innerR = maxRadius * (0.35 * ir);
      const innerCount = Math.floor(8 + progress * 28 * (ir * 0.6));
      for (let ip = 0; ip < innerCount; ip++) {
        const theta = (ip / innerCount) * Math.PI * 2 + l * 0.7 + ir;
        treePoints.push({
          x: Math.cos(theta) * innerR,
          y: y + (Math.random() - 0.5) * 0.25,
          z: Math.sin(theta) * innerR,
          type: "LEAF",
          color: (ir === 1) ? "#065f46" : "#15803d",
          char: ASCII_CHARS[(l + ip + ir) % ASCII_CHARS.length],
          phase: 0
        });
      }
    }
  }

  // =========================================================
  // 3. TRONCO Y REGALOS EN LA BASE
  // =========================================================
  for (let ty = 6.8; ty <= 8.7; ty += 0.38) {
    for (let a = 0; a < 16; a++) {
      const ang = (a / 16) * Math.PI * 2;
      treePoints.push({
        x: Math.cos(ang) * 1.25,
        y: ty,
        z: Math.sin(ang) * 1.25,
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
    for (let gx = -g.w / 2; gx <= g.w / 2; gx += 0.5) {
      for (let gy = -g.h / 2; gy <= g.h / 2; gy += 0.5) {
        for (let gz = -g.d / 2; gz <= g.d / 2; gz += 0.55) {
          if (Math.abs(gx) > g.w / 2 - 0.45 || Math.abs(gy) > g.h / 2 - 0.45 || Math.abs(gz) > g.d / 2 - 0.45) {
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
        // Medir el golpe real de graves/ritmo del MP3 cargado
        if (analyser && freqData) {
          analyser.getByteFrequencyData(freqData);
          let bassSum = 0;
          for (let b = 0; b < 8; b++) bassSum += freqData[b];
          const energy = (bassSum / 8) / 255;
          if (energy > 0.58) {
            beatPulse = Math.max(beatPulse, energy);
          }
        }
      } else {
        elapsedPlayTime += dt;
      }
    } else {
      lastTickTime = now;
    }

    beatPulse *= 0.90;
    updateLyricsSync();

    ctx.clearRect(0, 0, W, H);

    const isShifted = elapsedPlayTime >= 2.8;
    const isMobile = W <= 820;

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
      const fontSize = Math.max(8, Math.round((isMobile ? 11.5 : 14) * depth * treeScaleFactor));
      ctx.font = `700 ${fontSize}px 'JetBrains Mono', monospace`;

      if (pt.type === "STAR") {
        ctx.fillStyle = "#fde047";
        ctx.shadowBlur = 16 + beatPulse * 12;
        ctx.shadowColor = "#facc15";
        ctx.globalAlpha = 0.98;
      } else if (pt.type === "LIGHT") {
        const twinkle = 0.6 + 0.4 * Math.sin(now * 0.006 + pt.phase);
        ctx.fillStyle = pt.color;
        ctx.shadowBlur = 11 + beatPulse * 14;
        ctx.shadowColor = pt.color;
        ctx.globalAlpha = twinkle;
      } else {
        ctx.fillStyle = pt.color;
        ctx.shadowBlur = 0;
        ctx.globalAlpha = Math.max(0.45, Math.min(0.98, depth * 1.05));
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
