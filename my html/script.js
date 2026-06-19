async function startCamera() {
  const video = document.getElementById("video");
  const stream = await navigator.mediaDevices.getUserMedia({ video: true });
  video.srcObject = stream;
}

// Fake recognition (you will replace later with AI)
setInterval(() => {
  document.getElementById("output").value = "Hello";
}, 5000);

// Text to Speech
function speakText() {
  let text = document.getElementById("output").value;
  let speech = new SpeechSynthesisUtterance(text);
  speechSynthesis.speak(speech);
}