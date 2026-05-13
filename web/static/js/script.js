// script.js — Word-by-word typing logic with live feedback

let currentSentence = "";
let words = [];
let currentWordIndex = 0;
let startTime = null;
let sessionErrors = 0;

const sentenceBox    = document.getElementById("sentenceBox");
const typingArea     = document.getElementById("typingArea");
const submitBtn      = document.getElementById("submitBtn");
const newSentenceBtn = document.getElementById("newSentenceBtn");
const difficultyEl   = document.getElementById("difficulty");
const resultsDiv     = document.getElementById("results");
const wordFeedback   = document.getElementById("wordFeedback");

const wpmVal      = document.getElementById("wpmVal");
const accVal      = document.getElementById("accVal");
const errVal      = document.getElementById("errVal");
const timeVal     = document.getElementById("timeVal");
const errorDetail = document.getElementById("errorDetail");


// ── Fetch sentence and reset state ────────────────────────────
async function fetchSentence() {
  const difficulty = difficultyEl.value;
  const res = await fetch(`/sentence?difficulty=${difficulty}`);
  const data = await res.json();

  currentSentence = data.sentence;
  words = currentSentence.split(" ");
  currentWordIndex = 0;
  sessionErrors = 0;
  startTime = null;

  renderSentenceBox();

  typingArea.value = "";
  typingArea.disabled = false;
  typingArea.focus();
  submitBtn.disabled = true;
  resultsDiv.classList.add("hidden");
  wordFeedback.textContent = "";
  wordFeedback.className = "word-feedback";
}


// ── Render sentence box with word states ──────────────────────
function renderSentenceBox() {
  sentenceBox.innerHTML = words.map((word, i) => {
    if (i < currentWordIndex) {
      return `<span class="word done">${word}</span>`;
    } else if (i === currentWordIndex) {
      return `<span class="word active">${word}</span>`;
    } else {
      return `<span class="word upcoming">${word}</span>`;
    }
  }).join(" ");
}


// ── Start timer on first keystroke ────────────────────────────
typingArea.addEventListener("keydown", (e) => {
  // Start timer on very first character key
  if (!startTime && typingArea.value.trim().length === 0 && e.key.length === 1) {
    startTime = Date.now();
  }

  // Space or Enter submits the current word
  if (e.key === " " || e.key === "Enter") {
    e.preventDefault();
    const typed = typingArea.value.trim();
    if (!typed) return;
    checkWord(typed);
  }
});


// ── Core word check logic ─────────────────────────────────────
function checkWord(typed) {
  const expected = words[currentWordIndex];

  if (typed === expected) {
    // Correct word
    currentWordIndex++;
    typingArea.value = "";
    showFeedback("correct", `✓  "${expected}"`);

    if (currentWordIndex >= words.length) {
      finishTest();
    } else {
      renderSentenceBox();
    }

  } else {
    // Wrong word
    sessionErrors++;
    showFeedback("wrong", `✗  Expected "${expected}"  —  you typed "${typed}"`);

    // Shake the input box
    typingArea.classList.remove("shake");
    void typingArea.offsetWidth; // force reflow to restart animation
    typingArea.classList.add("shake");

    // Clear so user retypes the same word
    typingArea.value = "";
  }
}


// ── Show feedback message ─────────────────────────────────────
function showFeedback(type, message) {
  wordFeedback.textContent = message;
  wordFeedback.className = `word-feedback ${type}`;

  // Auto-clear correct feedback after 800ms
  if (type === "correct") {
    setTimeout(() => {
      if (wordFeedback.classList.contains("correct")) {
        wordFeedback.textContent = "";
        wordFeedback.className = "word-feedback";
      }
    }, 800);
  }
}


// ── Finish test — send to /score and show results ─────────────
async function finishTest() {
  const elapsed = startTime ? (Date.now() - startTime) / 1000 : 1;

  typingArea.disabled = true;
  typingArea.value = "";
  wordFeedback.textContent = "";

  // Mark all words done
  currentWordIndex = words.length;
  renderSentenceBox();

  const res = await fetch("/score", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      original: currentSentence,
      typed: currentSentence,   // all words passed — scoring full sentence
      elapsed: elapsed,
      manual_errors: sessionErrors
    })
  });

  const data = await res.json();

  // Override with word-level error count
  data.error_count = sessionErrors;
  data.accuracy = sessionErrors === 0
    ? 100
    : Math.max(0, parseFloat(
        (100 - (sessionErrors / words.length) * 100).toFixed(2)
      ));

  displayResults(data, elapsed);
}


// ── Render results panel ──────────────────────────────────────
function displayResults(data, elapsed) {
  wpmVal.textContent  = data.wpm;
  accVal.textContent  = data.accuracy + "%";
  errVal.textContent  = data.error_count;
  timeVal.textContent = (elapsed || data.time_elapsed) + "s";

  // Accuracy color
  const acc = parseFloat(data.accuracy);
  if (acc >= 95) {
    accVal.style.cssText = "-webkit-text-fill-color: #34d399; color: #34d399;";
  } else if (acc >= 80) {
    accVal.style.cssText = "-webkit-text-fill-color: #fbbf24; color: #fbbf24;";
  } else {
    accVal.style.cssText = "-webkit-text-fill-color: #f87171; color: #f87171;";
  }

  if (data.error_count === 0) {
    errorDetail.textContent = "🎉 Perfect — no errors!";
    errorDetail.style.color = "rgba(52, 211, 153, 0.9)";
    errorDetail.style.background = "rgba(52, 211, 153, 0.05)";
    errorDetail.style.borderColor = "rgba(52, 211, 153, 0.15)";
  } else {
    errorDetail.textContent =
      `${data.error_count} word${data.error_count > 1 ? "s" : ""} mistyped and retyped during the test.`;
    errorDetail.style.color = "rgba(252, 129, 129, 0.85)";
    errorDetail.style.background = "rgba(252, 129, 129, 0.05)";
    errorDetail.style.borderColor = "rgba(252, 129, 129, 0.12)";
  }

  resultsDiv.classList.remove("hidden");
}


// ── New sentence button ───────────────────────────────────────
newSentenceBtn.addEventListener("click", fetchSentence);