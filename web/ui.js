document.addEventListener("DOMContentLoaded", function() {
    document.getElementById("user-input").addEventListener("keypress", function(event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    });
});

function sendMessage() {
    let inputField = document.getElementById("user-input");
    let userText = inputField.value.trim();
    
    if (userText === "") return;
    
    appendMessage("You", userText);
    inputField.value = "";
    
    fetch("http://127.0.0.1:5000/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ prompt: userText })
    })
    .then(response => response.json())
    .then(data => {
        appendMessage("FC Assistant", data.response);
        speakResponse(data.response);
    })
    .catch(error => console.error("Error:", error));
}

function appendMessage(sender, message) {
    let chatBox = document.getElementById("chat-box");
    let messageDiv = document.createElement("div");
    messageDiv.classList.add("message");
    messageDiv.innerHTML = `<strong>${sender}:</strong> ${message}`;
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function speakResponse(text) {
    fetch("http://127.0.0.1:5000/speak", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text })
    });
}

function startListening() {
    fetch("http://127.0.0.1:5000/hotword", { method: "GET" })
    .then(response => response.json())
    .then(data => {
        if (data.hotword_detected) {
            console.log("Hotword detected. Start listening...");
        }
    })
    .catch(error => console.error("Hotword detection error:", error));
}
