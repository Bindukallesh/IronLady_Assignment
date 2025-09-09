from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# FAQ knowledge base
faq_answers = {
    "programs": "Iron Lady offers programs like Leadership Accelerator, Career Relaunch, and Executive Presence.",
    "duration": "The duration varies by program — typically between 4 to 12 weeks.",
    "mode": "Most programs are offered online to provide flexibility.",
    "certificate": "Yes, certificates are provided upon successful completion.",
    "mentors": "Our programs are led by experienced industry leaders, coaches, and Iron Lady alumni."
}

# Simple rule-based response
import openai

openai.api_key = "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"

def get_response(message):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful FAQ assistant for Iron Lady, a women’s leadership training platform."},
            {"role": "user", "content": message}
        ]
    )
    return response['choices'][0]['message']['content']

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]
    response = get_response(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
