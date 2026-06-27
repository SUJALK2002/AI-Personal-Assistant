from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from groq import Groq

app = Flask(__name__)

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)

@app.route("/")
def hello_world():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
@app.route("/ask", methods=["POST"])
def ask():
    try:
        question = request.form.get("question")
        print("Question:", question)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "Act like a helpful personal assistant"},
                {"role": "user", "content": question}
            ]
        )

        answer = response.choices[0].message.content

        print("Answer:", answer)

        return jsonify({"response": answer})

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"response": str(e)}), 500


@app.route("/summarize", methods=["POST"])
@app.route("/summarize", methods=["POST"])
def summarize():
    try:
        email_text = request.form.get("email")
        print("Email:", email_text)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert email assistant. Summarize emails in 2-3 sentences."
                },
                {
                    "role": "user",
                    "content": email_text
                }
            ],
            temperature=0.3,
            max_tokens=512
        )

        summary = response.choices[0].message.content

        print("Summary:", summary)

        return jsonify({"response": summary})

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"response": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)