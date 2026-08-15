let currentCards = [];
let currentIndex = 0;

document.addEventListener("DOMContentLoaded", () => {
  setupEventListeners();
  loadAnalytics();
  loadSampleData();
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
  
  const practiceWeakBtn = document.getElementById("btn-practice-weak");
  if (practiceWeakBtn) {
    practiceWeakBtn.addEventListener("click", practiceWeakTopic);
  }

  document.getElementById("drop-zone").addEventListener("click", () => {
    document.getElementById("file-input").click();
  });
  document.getElementById("file-input").addEventListener("change", handleFileUpload);

  const searchInput = document.getElementById("search-input");
  if (searchInput) {
    searchInput.addEventListener("input", (e) => {
      const query = e.target.value ? e.target.value.toLowerCase().trim() : "";
      if (!query) {
        renderCurrentCard();
        return;
      }
      const match = currentCards.find(c => c.question.toLowerCase().includes(query) || c.topic.toLowerCase().includes(query));
      if (match) {
        currentIndex = currentCards.indexOf(match);
        renderCurrentCard();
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
  showProgress("AI is generating flashcards...", 50);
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

  showProgress("Extracting document content...", 30);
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

async function practiceWeakTopic() {
  const weakTopicElem = document.getElementById("stat-weak-topic").innerText;
  if (!weakTopicElem || weakTopicElem === "None" || currentCards.length === 0) return;
  const matching = currentCards.filter(c => c.topic.toLowerCase().includes(weakTopicElem.toLowerCase()));
  if (matching.length > 0) {
    currentIndex = currentCards.indexOf(matching[0]);
    renderCurrentCard();
  }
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

    // Render per-topic breakdown
    const topicContainer = document.getElementById("topic-breakdown");
    if (topicContainer && data.topic_performance && data.topic_performance.length > 0) {
      topicContainer.innerHTML = data.topic_performance.map(t => `
        <div style="display:flex; justify-content:space-between; margin-bottom:8px; font-size:0.9rem;">
          <span>${t.topic}</span>
          <span style="font-weight:600; color:${t.accuracy < 60 ? '#ef4444' : '#10b981'}">${t.accuracy}% (${t.correct}/${t.total})</span>
        </div>
      `).join('');
    }
  } catch (e) {
    console.error("Error loading analytics:", e);
  }
}

function showProgress(msg, widthPercent = 50) {
  const container = document.getElementById("progress-container");
  const status = document.getElementById("progress-status");
  const fill = document.getElementById("progress-fill");
  if (container && status) {
    container.style.display = "block";
    status.innerText = msg;
    if (fill) fill.style.width = `${widthPercent}%`;
  }
}

function hideProgress() {
  const container = document.getElementById("progress-container");
  if (container) {
    container.style.display = "none";
  }
}
