# MEMBER 3 — FRONTEND UI & INTERACTIVE DASHBOARD GUIDE

> **ROLE**: UI/UX Developer & Frontend Engineer  
> **GIT BRANCH**: `feature/member-3-frontend`  
> **TECH STACK**: Vanilla HTML5, CSS3 (CSS Variables, Glassmorphism, Animations), ES6 JavaScript (DOM manipulation, Fetch API, Keyboard Event Listeners), Google Fonts (Outfit)  
> **PRIMARY FILES TO CREATE/EDIT**:
> - `static/index.html`
> - `static/css/style.css`
> - `static/js/app.js`

---

## 1. TECH STACK & SYSTEM DEPENDENCIES

| Technology | Purpose | Notes |
| :--- | :--- | :--- |
| **HTML5** | Application markup | Single Page Application (SPA) structure |
| **Vanilla CSS3** | Custom Styling & Animations | Glassmorphism card effects, 3D flip transform |
| **ES6 JavaScript** | Dynamic UI & API Bridge | Uses native `fetch()`, async/await, DOM events |
| **Google Fonts** | Modern Typography | Uses 'Outfit' font family for a premium look |

---

## 2. GITHUB REPOSITORY & BRANCH WORKFLOW

> **CRITICAL RULE**: Do NOT push directly to `main`. Create your separate feature branch FIRST, do all your work on your branch, and push ONLY to your feature branch (`feature/member-3-frontend`). All feature branches will be merged into `main` at the end when everyone finishes.

* **GitHub Repository URL**: `https://github.com/ShivamJoshi7906/TCS-Hackathon`
* **Your Feature Branch**: `feature/member-3-frontend`

```bash
# Step 1: Clone or pull the repository
git clone https://github.com/ShivamJoshi7906/TCS-Hackathon.git
cd TCS-Hackathon
git checkout main
git pull origin main

# Step 2: Create and switch to your SEPARATE feature branch FIRST
git checkout -b feature/member-3-frontend

# Step 3: Write your files (static/index.html, static/css/style.css & static/js/app.js)

# Step 4: Commit and Push ONLY to your separate feature branch
git add .
git commit -m "Add Member 3 Glassmorphic UI and 3D flashcard study engine"
git push origin feature/member-3-frontend
```

---

## 3. FULL SYSTEM API CONTRACT MATRIX (ZERO-CONFLICT SPECIFICATION)

Your `app.js` file will call the following backend endpoints. Ensure input/output formats match this table:

| Endpoint | Method | Backend Owner | Purpose in UI |
| :--- | :--- | :--- | :--- |
| **`/api/generate`** | `POST` | Member 1 | Sends extracted text, receives generated flashcard JSON array |
| **`/api/upload`** | `POST` | Member 2 | Uploads user PDF/TXT/Image file, receives extracted text string |
| **`/api/sample-materials`** | `GET` | Member 2 | Loads instant sample OS material for 1-click testing |
| **`/api/study/attempt`** | `POST` | Member 4 | Records correct/incorrect click, updates studied counts |
| **`/api/analytics`** | `GET` | Member 4 | Fetches accuracy %, weak topic, and AI recommendation text |
| **`/api/report/view`** | `GET` | Member 5 | Opens printable PDF learning report in a new tab |

---

## 4. CODE BLUEPRINT (COPY & PASTE READY)

### File 1: `static/index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AI Flashcard Creator - TCS Use Case 32</title>
  <link rel="stylesheet" href="/static/css/style.css">
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap" rel="stylesheet">
</head>
<body>
  <div class="app-container">
    <!-- Header -->
    <header class="navbar">
      <div class="logo">
        <span class="sparkle">⚡</span> AI Flashcard Creator
        <span class="tag">TCS Use Case 32</span>
      </div>
      <div class="nav-actions">
        <button class="btn btn-secondary" id="btn-load-sample">⚡ Load Sample OS Data</button>
        <button class="btn btn-primary" id="btn-open-upload">+ Upload Material</button>
      </div>
    </header>

    <!-- Hero Stats Dashboard -->
    <section class="stats-grid">
      <div class="stat-card">
        <div class="stat-title">Total Cards</div>
        <div class="stat-value" id="stat-total">0</div>
      </div>
      <div class="stat-card">
        <div class="stat-title">Cards Studied</div>
        <div class="stat-value" id="stat-studied">0</div>
      </div>
      <div class="stat-card highlight-cyan">
        <div class="stat-title">Accuracy Rate</div>
        <div class="stat-value" id="stat-accuracy">0%</div>
      </div>
      <div class="stat-card highlight-purple">
        <div class="stat-title">Weak Topic</div>
        <div class="stat-value text-sm" id="stat-weak-topic">None</div>
      </div>
    </section>

    <!-- Main Content Grid -->
    <main class="main-content">
      <!-- Left Column: Flashcard Study Engine -->
      <section class="card-section">
        <div class="search-bar-container">
          <input type="text" id="search-input" placeholder="🔍 Search flashcards by question or topic..." class="search-input">
        </div>

        <div class="flashcard-wrapper" id="flashcard-container">
          <div class="flashcard" id="flashcard">
            <div class="flashcard-inner">
              <div class="flashcard-front">
                <span class="badge" id="card-topic">Topic</span>
                <span class="badge difficulty" id="card-difficulty">Medium</span>
                <h3 class="card-question" id="card-question">Upload study material or click 'Load Sample OS Data' to generate flashcards!</h3>
                <p class="hint">Click to reveal answer (or press Space)</p>
              </div>
              <div class="flashcard-back">
                <h4>Answer:</h4>
                <p class="card-answer" id="card-answer">Select or upload study content to begin.</p>
                <div class="explanation-box" id="card-explanation">
                  <strong>Explanation:</strong> Details will appear here.
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="study-controls">
          <button class="btn btn-danger" id="btn-incorrect">✗ Needs Review (←)</button>
          <button class="btn btn-success" id="btn-correct">✓ Got It Right (→)</button>
        </div>
      </section>

      <!-- Right Column: AI Recommendations & Report -->
      <section class="analytics-sidebar">
        <div class="panel">
          <h3>🧠 Explainable AI Recommendation</h3>
          <div id="recommendation-box" class="recommendation-box">
            <p id="rec-reason">Study progress will trigger AI recommendations.</p>
            <p class="action-text" id="rec-action"></p>
            <button class="btn btn-purple" id="btn-practice-weak">Practice Weak Topic Cards</button>
          </div>
        </div>

        <div class="panel">
          <h3>📊 Topic Performance</h3>
          <div id="topic-breakdown" class="topic-list">
            <p class="text-muted">No study attempts recorded yet.</p>
          </div>
        </div>

        <div class="panel">
          <h3>📥 Learning Report</h3>
          <a href="/api/report/view" target="_blank" class="btn btn-secondary btn-block">🖨️ View / Download PDF Report</a>
        </div>
      </section>
    </main>

    <!-- Upload Modal -->
    <div class="modal-overlay" id="upload-modal">
      <div class="modal-content">
        <h3>Upload Educational Material</h3>
        <p>Supports PDF, TXT, and PNG/JPG OCR images.</p>
        <div class="drop-zone" id="drop-zone">
          <p>Drag & Drop file here or <span class="browse-text">Browse</span></p>
          <input type="file" id="file-input" accept=".pdf,.txt,.png,.jpg,.jpeg" hidden>
        </div>
        <div class="progress-bar-container" id="progress-container" style="display:none;">
          <div class="progress-status" id="progress-status">Extracting content...</div>
          <div class="progress-bar"><div class="progress-fill" id="progress-fill"></div></div>
        </div>
        <div class="modal-actions">
          <button class="btn btn-secondary" id="btn-close-modal">Cancel</button>
        </div>
      </div>
    </div>
  </div>

  <script src="/static/js/app.js"></script>
</body>
</html>
```

---

### File 2: `static/css/style.css`

```css
:root {
  --bg-color: #0b0f19;
  --panel-bg: rgba(22, 31, 49, 0.75);
  --border-color: rgba(255, 255, 255, 0.1);
  --primary-glow: #6366f1;
  --accent-cyan: #06b6d4;
  --accent-green: #10b981;
  --accent-red: #ef4444;
  --accent-purple: #8b5cf6;
  --text-main: #f3f4f6;
  --text-muted: #9ca3af;
}

body {
  margin: 0;
  font-family: 'Outfit', sans-serif;
  background: var(--bg-color);
  color: var(--text-main);
  background-image: radial-gradient(circle at 10% 20%, rgba(99, 102, 241, 0.15) 0%, transparent 40%),
                    radial-gradient(circle at 90% 80%, rgba(139, 92, 246, 0.15) 0%, transparent 40%);
  min-height: 100vh;
}

.app-container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 20px;
}

.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  background: var(--panel-bg);
  border: 1px solid var(--border-color);
  backdrop-filter: blur(12px);
  border-radius: 16px;
  margin-bottom: 24px;
}

.logo {
  font-size: 1.4rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 8px;
}

.tag {
  font-size: 0.75rem;
  background: rgba(99, 102, 241, 0.2);
  color: var(--primary-glow);
  padding: 2px 8px;
  border-radius: 12px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  background: var(--panel-bg);
  border: 1px solid var(--border-color);
  padding: 20px;
  border-radius: 16px;
  text-align: center;
  backdrop-filter: blur(8px);
}

.stat-title {
  font-size: 0.85rem;
  color: var(--text-muted);
  text-transform: uppercase;
}

.stat-value {
  font-size: 2rem;
  font-weight: 700;
  margin-top: 8px;
}

.main-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
}

.flashcard-wrapper {
  perspective: 1000px;
  height: 340px;
  margin: 20px 0;
}

.flashcard {
  width: 100%;
  height: 100%;
  cursor: pointer;
}

.flashcard-inner {
  position: relative;
  width: 100%;
  height: 100%;
  transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
  transform-style: preserve-3d;
}

.flashcard.flipped .flashcard-inner {
  transform: rotateY(180deg);
}

.flashcard-front, .flashcard-back {
  position: absolute;
  width: 100%;
  height: 100%;
  backface-visibility: hidden;
  border-radius: 20px;
  padding: 30px;
  box-sizing: border-box;
  background: var(--panel-bg);
  border: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  justify-content: center;
  backdrop-filter: blur(12px);
}

.flashcard-back {
  transform: rotateY(180deg);
}

.badge {
  display: inline-block;
  font-size: 0.8rem;
  background: rgba(99, 102, 241, 0.2);
  color: var(--primary-glow);
  padding: 4px 10px;
  border-radius: 8px;
  align-self: flex-start;
  margin-bottom: 12px;
}

.study-controls {
  display: flex;
  gap: 16px;
  justify-content: center;
}

.btn {
  padding: 12px 24px;
  border-radius: 12px;
  border: none;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-primary { background: var(--primary-glow); color: #fff; }
.btn-secondary { background: rgba(255,255,255,0.1); color: #fff; }
.btn-success { background: var(--accent-green); color: #fff; }
.btn-danger { background: var(--accent-red); color: #fff; }
.btn-purple { background: var(--accent-purple); color: #fff; }

.search-input {
  width: 100%;
  padding: 12px 16px;
  border-radius: 12px;
  border: 1px solid var(--border-color);
  background: var(--panel-bg);
  color: #fff;
  box-sizing: border-box;
}

.panel {
  background: var(--panel-bg);
  border: 1px solid var(--border-color);
  border-radius: 16px;
  padding: 20px;
  margin-bottom: 20px;
}

.modal-overlay {
  display: none;
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0,0,0,0.75);
  align-items: center;
  justify-content: center;
}

.modal-content {
  background: #111827;
  padding: 30px;
  border-radius: 20px;
  width: 450px;
  border: 1px solid var(--border-color);
}
```

---

### File 3: `static/js/app.js`

```javascript
let currentCards = [];
let currentIndex = 0;

document.addEventListener("DOMContentLoaded", () => {
  setupEventListeners();
  loadAnalytics();
});

function setupEventListeners() {
  document.getElementById("btn-load-sample").addEventListener("click", loadSampleData);
  document.getElementById("btn-open-upload").addEventListener("click", () => {
    document.getElementById("upload-modal").style.display = "flex";
  });
  document.getElementById("btn-close-modal").addEventListener("click", () => {
    document.getElementById("upload-modal").style.display = "none";
  });

  const flashcard = document.getElementById("flashcard");
  flashcard.addEventListener("click", () => flashcard.classList.toggle("flipped"));

  document.getElementById("btn-correct").addEventListener("click", () => recordAnswer(true));
  document.getElementById("btn-incorrect").addEventListener("click", () => recordAnswer(false));

  document.getElementById("drop-zone").addEventListener("click", () => {
    document.getElementById("file-input").click();
  });
  document.getElementById("file-input").addEventListener("change", handleFileUpload);

  document.addEventListener("keydown", (e) => {
    if (e.code === "Space") flashcard.classList.toggle("flipped");
    if (e.code === "ArrowLeft") recordAnswer(false);
    if (e.code === "ArrowRight") recordAnswer(true);
  });
}

async function loadSampleData() {
  try {
    const res = await fetch("/api/sample-materials");
    const data = await res.json();
    generateCards(data.sample_text);
  } catch (e) {
    console.error(e);
  }
}

async function generateCards(text) {
  showProgress("AI is generating flashcards...");
  try {
    const res = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: text, card_count: 10 })
    });
    const data = await res.json();
    currentCards = data.flashcards || [];
    currentIndex = 0;
    renderCurrentCard();
    hideProgress();
    document.getElementById("upload-modal").style.display = "none";
  } catch (e) {
    console.error(e);
  }
}

async function handleFileUpload(e) {
  const file = e.target.files[0];
  if (!file) return;
  const formData = new FormData();
  formData.append("file", file);

  showProgress("Extracting document content...");
  try {
    const res = await fetch("/api/upload", { method: "POST", body: formData });
    const data = await res.json();
    generateCards(data.extracted_text);
  } catch (err) {
    console.error(err);
  }
}

function renderCurrentCard() {
  if (currentCards.length === 0) return;
  const card = currentCards[currentIndex];
  document.getElementById("card-topic").innerText = card.topic || "General";
  document.getElementById("card-difficulty").innerText = card.difficulty || "Medium";
  document.getElementById("card-question").innerText = card.question;
  document.getElementById("card-answer").innerText = card.answer;
  document.getElementById("card-explanation").innerHTML = `<strong>Explanation:</strong> ${card.explanation}`;
  document.getElementById("flashcard").classList.remove("flipped");
  document.getElementById("stat-total").innerText = currentCards.length;
}

async function recordAnswer(isCorrect) {
  if (currentCards.length === 0) return;
  const card = currentCards[currentIndex];
  await fetch("/api/study/attempt", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ flashcard_id: card.id, is_correct: isCorrect, topic: card.topic })
  });

  currentIndex = (currentIndex + 1) % currentCards.length;
  renderCurrentCard();
  loadAnalytics();
}

async function loadAnalytics() {
  try {
    const res = await fetch("/api/analytics");
    const data = await res.json();
    document.getElementById("stat-studied").innerText = data.overall.cards_studied;
    document.getElementById("stat-accuracy").innerText = `${data.overall.accuracy}%`;
    document.getElementById("stat-weak-topic").innerText = data.recommendation.weak_topic || "None";
    document.getElementById("rec-reason").innerText = data.recommendation.reason;
    document.getElementById("rec-action").innerText = data.recommendation.suggested_action;
  } catch (e) {
    console.error(e);
  }
}

function showProgress(msg) {
  document.getElementById("progress-container").style.display = "block";
  document.getElementById("progress-status").innerText = msg;
}
function hideProgress() {
  document.getElementById("progress-container").style.display = "none";
}
```

---

## 5. INTEGRATION CHECKLIST

Before pushing your branch to GitHub, make sure:
- [ ] You created your branch: `git checkout -b feature/member-3-frontend`
- [ ] File paths match: `static/index.html`, `static/css/style.css`, and `static/js/app.js`
- [ ] Tested opening `static/index.html` in browser
- [ ] Pushed ONLY to your branch: `git push origin feature/member-3-frontend`
