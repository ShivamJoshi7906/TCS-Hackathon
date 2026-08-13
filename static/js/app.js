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

  const practiceWeakBtn = document.getElementById("btn-practice-weak");
  if (practiceWeakBtn) {
    practiceWeakBtn.addEventListener("click", () => {
      const weakTopic = document.getElementById("stat-weak-topic").innerText;
      if (weakTopic && weakTopic !== "None" && currentCards.length > 0) {
        const weakIndex = currentCards.findIndex(c => c.topic === weakTopic);
        if (weakIndex !== -1) {
          currentIndex = weakIndex;
          renderCurrentCard();
        }
      }
    });
  }

  document.addEventListener("keydown", (e) => {
    if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA") return;
    if (e.code === "Space") {
      e.preventDefault();
      flashcard.classList.toggle("flipped");
    }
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
    console.error("Error loading sample data:", e);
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
    console.error("Error generating cards:", e);
    hideProgress();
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
    console.error("Error uploading file:", err);
    hideProgress();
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
  try {
    await fetch("/api/study/attempt", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ flashcard_id: card.id, is_correct: isCorrect, topic: card.topic })
    });
  } catch (e) {
    console.error("Error recording answer:", e);
  }

  currentIndex = (currentIndex + 1) % currentCards.length;
  renderCurrentCard();
  loadAnalytics();
}

async function loadAnalytics() {
  try {
    const res = await fetch("/api/analytics");
    const data = await res.json();
    if (data.overall) {
      document.getElementById("stat-studied").innerText = data.overall.cards_studied || 0;
      document.getElementById("stat-accuracy").innerText = `${data.overall.accuracy || 0}%`;
    }
    if (data.recommendation) {
      document.getElementById("stat-weak-topic").innerText = data.recommendation.weak_topic || "None";
      document.getElementById("rec-reason").innerText = data.recommendation.reason || "Study progress will trigger AI recommendations.";
      document.getElementById("rec-action").innerText = data.recommendation.suggested_action || "";
    }
  } catch (e) {
    console.error("Error loading analytics:", e);
  }
}

function showProgress(msg) {
  const container = document.getElementById("progress-container");
  const status = document.getElementById("progress-status");
  if (container && status) {
    container.style.display = "block";
    status.innerText = msg;
  }
}

function hideProgress() {
  const container = document.getElementById("progress-container");
  if (container) {
    container.style.display = "none";
  }
}
