let totalTime = 25 * 60; // 25 minutes
let timeLeft = totalTime;
let timer = null;
let isRunning = false;

const display = document.getElementById("time");
const startBtn = document.getElementById("startBtn");
const pauseBtn = document.getElementById("pauseBtn");
const resetBtn = document.getElementById("resetBtn");

function updateDisplay() {
  const minutes = Math.floor(timeLeft / 60);
  const seconds = timeLeft % 60;
  display.textContent = 
    `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
}

function startTimer() {
  if (isRunning) return;
  isRunning = true;

  timer = setInterval(() => {
    timeLeft--;
    updateDisplay();

    // Glow animation effect
    display.style.boxShadow = `0 0 20px rgba(232,180,76, ${0.3 + Math.random() * 0.3})`;

    if (timeLeft <= 0) {
      clearInterval(timer);
      display.textContent = "00:00";
      alert("🎉 Great job! Time for a break!");
      isRunning = false;

      // Save progress
      let todayMins = localStorage.getItem("todayMins") || 0;
      let sessions = localStorage.getItem("sessions") || 0;
      let points = localStorage.getItem("points") || 0;

      todayMins = Number(todayMins) + 25;
      sessions = Number(sessions) + 1;
      points = Number(points) + 10;

      localStorage.setItem("todayMins", todayMins);
      localStorage.setItem("sessions", sessions);
      localStorage.setItem("points", points);

      // Go to break page (if needed)
      // window.location.href = "break.html";
    }
  }, 1000);
}

function pauseTimer() {
  clearInterval(timer);
  isRunning = false;
  display.style.boxShadow = "0 0 15px rgba(232,180,76,0.5)";
}

function resetTimer() {
  clearInterval(timer);
  timeLeft = totalTime;
  isRunning = false;
  updateDisplay();
  display.style.boxShadow = "0 0 15px rgba(232,180,76,0.5)";
}

startBtn.addEventListener("click", startTimer);
pauseBtn.addEventListener("click", pauseTimer);
resetBtn.addEventListener("click", resetTimer);

updateDisplay();
