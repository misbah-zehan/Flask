from flask import Flask, request, render_template

app=Flask(__name__)

@app.route("/")
def home():
    name = "Misbah"
    city = "Islampur"
    return render_template("index.html",name=name,city=city)


if __name__=="__main__":
    app.run(debug=True)