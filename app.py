
from flask import Flask, render_template, request, jsonify
import ollama

from rag_engine import MedicalRAG
from emergency import detect_emergency
from safety import safety_check

app = Flask(__name__)

rag = MedicalRAG("medical_data.txt")
chat_history = []

def ask_llm(messages):
    response = ollama.chat(
        model='phi3',   # lightweight model
        messages=messages,
        options={"temperature": 0.3}
    )
    return response['message']['content']


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")

    # 🚨 Emergency
    if detect_emergency(user_input):
        return jsonify({
            "reply": "🚨 EMERGENCY DETECTED! Please seek immediate medical help."
        })

    # 🛡️ Safety
    warning = ""
    if not safety_check(user_input):
        warning = "⚠️ Medical prescriptions are restricted.\n"

    # 📚 RAG
    docs = rag.retrieve(user_input)
    context = "\n".join(docs)

    # 🤖 LLM Messages
    messages = [
        {
            "role": "system",
            "content": f"""
You are a responsible AI medical assistant.

Rules:
- Do NOT diagnose
- Do NOT give medicines
- Suggest possible causes
- Ask follow-up questions
- Suggest doctor visit when needed

Context:
{context}
"""
        }
    ]

    # Add history
    for msg in chat_history:
        messages.append(msg)

    messages.append({"role": "user", "content": user_input})

    reply = ask_llm(messages)

    # Save history
    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": reply})

    return jsonify({"reply": warning + reply})


if __name__ == "__main__":
    app.run(debug=True)