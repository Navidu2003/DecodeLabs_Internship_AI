/* ─────────────────────────────────────────────
   ARIA Chatbot — Frontend Logic
   DecodeLabs Project 1 · Batch 2026
───────────────────────────────────────────── */

const chatWindow = document.getElementById('chatWindow');
const userInput  = document.getElementById('userInput');
const msgCounter = document.getElementById('msgCount');
const matchCounter = document.getElementById('matchCount');

let msgCount   = 0;
let matchCount = 0;
let isWaiting  = false;

// ── Init ──
window.addEventListener('DOMContentLoaded', () => {
  addSysMsg('SESSION INITIALIZED · ARIA v1.0.0');
  setTimeout(() => {
    addBotMsg(
      "Hello! I'm <strong>ARIA</strong> — Adaptive Rule-based Intelligent Assistant, built at DecodeLabs.<br><br>" +
      "I operate on a <strong>deterministic O(1) hash map engine</strong> — no ML, no randomness in logic. " +
      "Type anything to start, or use the quick replies below.",
      true, true
    );
  }, 400);

  userInput.addEventListener('keydown', e => {
    if (e.key === 'Enter' && !isWaiting) sendMessage();
  });
});

// ── Send Message ──
function sendMessage() {
  const text = userInput.value.trim();
  if (!text || isWaiting) return;

  addUserMsg(text);
  userInput.value = '';
  isWaiting = true;

  const typingId = showTyping();

  // Simulate network latency for realism (300–700ms)
  const delay = 300 + Math.random() * 400;

  fetch('/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: text })
  })
  .then(r => r.json())
  .then(data => {
    setTimeout(() => {
      removeTyping(typingId);
      addBotMsg(data.reply, data.intent_matched, false, data.timestamp);
      isWaiting = false;
      updateCounters(data.intent_matched);

      if (data.is_exit) {
        setTimeout(() => {
          addSysMsg('SESSION TERMINATED · Goodbye!');
        }, 600);
      }
    }, delay);
  })
  .catch(() => {
    removeTyping(typingId);
    addBotMsg("Connection error. Please check the server.", false);
    isWaiting = false;
  });
}

function quickSend(text) {
  if (isWaiting) return;
  userInput.value = text;
  sendMessage();
}

// ── Message Builders ──
function addUserMsg(text) {
  msgCount++;
  msgCounter.textContent = msgCount;

  const now = timeNow();
  const row = document.createElement('div');
  row.className = 'msg-row user';
  row.innerHTML = `
    <div class="msg-col">
      <div class="msg-bubble">${escHtml(text)}</div>
      <div class="msg-time">${now}</div>
    </div>
    <div class="msg-avatar">U</div>
  `;
  chatWindow.appendChild(row);
  scrollToBottom();
}

function addBotMsg(text, matched = true, isWelcome = false, timestamp = null) {
  const t = timestamp || timeNow();
  const badge = isWelcome ? '' :
    matched
      ? '<span class="intent-badge badge-match">✓ INTENT MATCHED</span>'
      : '<span class="intent-badge badge-fallback">↳ FALLBACK</span>';

  const row = document.createElement('div');
  row.className = 'msg-row bot';
  row.innerHTML = `
    <div class="msg-avatar">A</div>
    <div class="msg-col">
      <div class="msg-bubble">${text}${badge ? '<br>' + badge : ''}</div>
      <div class="msg-time">${t}</div>
    </div>
  `;
  chatWindow.appendChild(row);
  scrollToBottom();
}

function addSysMsg(text) {
  const el = document.createElement('div');
  el.className = 'sys-msg';
  el.textContent = `— ${text} —`;
  chatWindow.appendChild(el);
  scrollToBottom();
}

// ── Typing Indicator ──
function showTyping() {
  const id = 'typing-' + Date.now();
  const row = document.createElement('div');
  row.className = 'msg-row bot';
  row.id = id;
  row.innerHTML = `
    <div class="msg-avatar">A</div>
    <div class="msg-bubble typing-bubble">
      <div class="typing-dot"></div>
      <div class="typing-dot"></div>
      <div class="typing-dot"></div>
    </div>
  `;
  chatWindow.appendChild(row);
  scrollToBottom();
  return id;
}

function removeTyping(id) {
  const el = document.getElementById(id);
  if (el) el.remove();
}

// ── Utilities ──
function scrollToBottom() {
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function timeNow() {
  return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function escHtml(str) {
  return str.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}

function updateCounters(matched) {
  if (matched) {
    matchCount++;
    matchCounter.textContent = matchCount;
  }
}

// ── Controls ──
function clearChat() {
  chatWindow.innerHTML = '';
  msgCount   = 0;
  matchCount = 0;
  msgCounter.textContent   = 0;
  matchCounter.textContent = 0;
  addSysMsg('NEW SESSION STARTED');
  setTimeout(() => {
    addBotMsg("Session reset! I'm ARIA. How can I help you?", true, true);
  }, 200);
}

function showAbout() {
  document.getElementById('modal').classList.add('open');
}

function closeModal() {
  document.getElementById('modal').classList.remove('open');
}
