from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello, Jamie!</h1><p>Flask is Working!</p>"

@app.route("/about")
def about():
    return "<p>This is the about page.</p>"

@app.route("/contact")
def contact():
    return """
       <h1>Contact</h1>
       <p>Email me at: jamie1804@gmail.com</p>
"""

if __name__ == "__main__":
    app.run(debug=True)
