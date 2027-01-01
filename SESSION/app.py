from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)

app.secret_key="change-this-in-prod"

@app.route("/login")
def login():
    session['user'] = "Misbah Zehan"
    return "Login Successfull !"

@app.route("/dashboard")
def dashboard():
    username = session.get('user')
    if username:
        return f"Welcome {username} to your dashboard !"
    else:
        return "Please login first!"

@app.route("/logout")
def logout():
    session.pop('user', None)
    return "Logout Successfull !"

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
            flash("Name is required !","danger")
            return redirect(url_for("register"))
        if not email:
            flash( "Email is Required 1","danger")
            return redirect(url_for("register"))
        if not age:
            flash( "Age is Required !","danger")
            return redirect(url_for("register"))
        flash("Registration successfull")
    return render_template("register.html")

@app.route("/success")
def success():
    return "Registration Successfull"

if __name__=='__main__' :
    app.run(debug=True)