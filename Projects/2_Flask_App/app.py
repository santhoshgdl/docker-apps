from flask import Flask

app = Flask(__name__)

@app.route('/')

def home():
    return "Hey bro, Flask app is running in docker container right now !!!"

@app.route("/about")

def about():
    return "this is a simple flask app running in docker container"

@app.route("/contact")

def contact():
    return "you can contact me at: santhosh@gmail.com"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)