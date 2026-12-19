from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        command = request.form.get("command")

        if command == "1":
            message = "Phone is ON"

        elif command == "2":
            question = request.form.get("question", "")
            message = "Your question is: " + question

        elif command == "3":
            message = "Goodbye!"

    return """
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>My Python Project</title>
    </head>
    <body style="text-align:center; font-family:Arial; padding:30px;">

        <h1>Welcome to My Python Project</h1>
        <h3>Choose an option:</h3>

        <form method="POST">
            <button name="command" value="1">Turn on phone</button>
            <br><br>

            <input name="question" placeholder="Ask a question">
            <button name="command" value="2">Ask</button>
            <br><br>

            <button name="command" value="3">Exit</button>
        </form>

        <h3>""" + message + """</h3>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
