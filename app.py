from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def home():
    with open("data/log.txt", "a") as f:
        f.write("Visited\n")
    return render_template("index.html")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)