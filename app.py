from flask import Flask

app = Flask(__name__)

@app.route("/")
def accueil():
    return "<html><body><h1>Vidéothèque RT0705</h1><p>Flask tourne dans Docker !</p></body></html>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)