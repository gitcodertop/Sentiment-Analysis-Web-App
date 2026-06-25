from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        text = request.form.get("text", "").lower()

        positive_words = ["good", "great", "excellent", "love", "happy", "awesome"]
        negative_words = ["bad", "hate", "terrible", "sad", "awful", "worst"]

        if any(word in text for word in positive_words):
            result = "Positive 😊"
        elif any(word in text for word in negative_words):
            result = "Negative 😞"
        else:
            result = "Neutral 😐"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sentiment Analysis App</title>
    </head>
    <body>
        <h2>Sentiment Analysis Web App</h2>

        <form method="POST">
            <input type="text" name="text" placeholder="Enter text" required>
            <button type="submit">Analyze</button>
        </form>

        <h3>{result}</h3>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
