from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    price = 500
    return render_template("index.html",price = price)

if __name__=='__main__' :
    app.run(debug=True)