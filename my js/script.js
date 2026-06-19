const videoElement = document.getElementById("video");
const output = document.getElementById("output");

function speak(text) {
  const speech = new SpeechSynthesisUtterance(text);
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(speech);
}

const hands = new Hands({
  locateFile: (file) =>
    `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${file}`,
});

hands.setOptions({
  maxNumHands: 1,
  minDetectionConfidence: 0.7,
  minTrackingConfidence: 0.7,
});

hands.onResults((results) => {
  if (results.multiHandLandmarks && results.multiHandLandmarks.length > 0) {
    output.innerText = "Hand Detected ✅";
  } else {
    output.innerText = "No Hand ❌";
  }
});


let camera;

function startCamera() {
  camera = new Camera(videoElement, {
    onFrame: async () => {
      await hands.send({ image: videoElement });
    },
    width: 640,
    height: 480,
  });
  camera.start();
}

function stopCamera() {
  if (camera) {
    camera.stop();
    output.innerText = "Camera Stopped";
  }
}
