let timeLeft = 25 * 60; // 25 minutes
let timerInterval = null;
let isRunning = false;

const timeDisplay = document.getElementById("time");
const startBtn = document.getElementById("startBtn");
const pauseBtn = document.getElementById("pauseBtn");
const resetBtn = document.getElementById("resetBtn");

function updateDisplay() {
  let minutes = Math.floor(timeLeft / 60);
  let seconds = timeLeft % 60;
  timeDisplay.textContent = 
    `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
}

function startTimer() {
  if (isRunning) return;
  isRunning = true;
  timerInterval = setInterval(() => {
    timeLeft--;
    updateDisplay();

    if (timeLeft <= 0) {
      clearInterval(timerInterval);
      isRunning = false;
      alert("🎉 Session complete! Time for a break.");

      // Save session data
      let todayMins = localStorage.getItem("todayMins") || 0;
      let sessions = localStorage.getItem("sessions") || 0;
      let points = localStorage.getItem("points") || 0;

      todayMins = Number(todayMins) + 25;
      sessions = Number(sessions) + 1;
      points = Number(points) + 10;

      localStorage.setItem("todayMins", todayMins);
      localStorage.setItem("sessions", sessions);
      localStorage.setItem("points", points);

      // Redirect to Break Page
      window.location.href = "break.html";
    }
  }, 1000);
}

function pauseTimer() {
  clearInterval(timerInterval);
  isRunning = false;
}

function resetTimer() {
  clearInterval(timerInterval);
  timeLeft = 25 * 60;
  isRunning = false;
  updateDisplay();
}

// Event listeners
startBtn.addEventListener("click", startTimer);
pauseBtn.addEventListener("click", pauseTimer);
resetBtn.addEventListener("click", resetTimer);

// Initialize
updateDisplay();
