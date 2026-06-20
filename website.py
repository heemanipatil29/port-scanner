from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <body style="background-color:lightpink;">
        <p style="color:red; font-family:'times new roman'; font-size:50px;">welcome heemani</p>
        <p><h2>My first website</p></h2>
    </body>
    </html>
    """

app.run(debug=True)