from flask import Flask, request, jsonify, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Chatbot</title>
</head>
<body style="font-family: Arial; background: #f0f0f0; text-align:center;">
    <h2>AI Chatbot (Railway Deploy)</h2>
    <input id="msg" style="width:60%; padding:10px;" placeholder="Ask anything...">
    <button onclick="send()" style="padding:10px;">Send</button>
    <pre id="res" style="white-space: pre-wrap; margin-top:20px;"></pre>

<script>
function send() {
    let q = document.getElementById("msg").value;
    fetch("/api/ask", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({question: q})
    })
    .then(r => r.json())
    .then(data => document.getElementById("res").innerText = data.answer);
}
</script>
</body>
</html>
"""

HF_MODEL = "tiiuae/falcon-7b-instruct"  // free HuggingFace model
HF_API_URL = f"https://api-inference.huggingface.co/models/{HF_MODEL}"
HF_HEADERS = {"Authorization": "Bearer YOUR_HF_API_KEY"}

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/api/ask", methods=["POST"])
def ask():
    question = request.json.get("question", "")
    
    payload = {"inputs": question}
    response = requests.post(HF_API_URL, headers=HF_HEADERS, json=payload)

    try:
        answer = response.json()[0]["generated_text"]
    except:
        answer = "Error from model."

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
