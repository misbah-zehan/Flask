from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST" :
        name = request.form.get('name')
        email = request.form.get('email')
        age = request.form.get('age')
        if not name:
            return "Name is Required"
        if not email:
            return "Email is Required"
        if not age:
            return "Age is Required"
        return redirect(url_for  ("success"))
    return render_template("register.html")

@app.route("/success")
def success():
    return "Registration Successfull"

if __name__=='__main__' :
    app.run(debug=True)