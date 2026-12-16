from flask import Flask, request, render_template

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


if __name__=="___main___":
    app.run(debug=True)