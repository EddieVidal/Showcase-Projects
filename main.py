from flask import Flask, render_template, request, jsonify
from groq import Groq
 
app = Flask(__name__)
client = Groq(api_key="YOUR_TOKEN_HERE")
 
@app.route("/")
def index():
    return render_template("index.html")
 
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    mensagens = data.get("mensagens", [])
 
    resposta = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=mensagens,
        temperature=1,
        max_tokens=1024,
        top_p=1,
        stream=False,
        stop=None
    )
 
    texto = resposta.choices[0].message.content
    return jsonify({"resposta": texto})
 
if __name__ == "__main__":
    app.run(debug=True)
