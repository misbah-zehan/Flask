from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    course = ["React","Django","Pyhton","Flask"]
    student = { "name" :"Misbah","course":"Flask","city" : "Noida" }
    return render_template("index.html",course = course,student = student)

if __name__=='__main__' :
    app.run(debug=True)