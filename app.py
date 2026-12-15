from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/reg", methods =["GET", "POST"])
def reg():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
    return render_template('reg.html')

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method=="POST":
        name = request.form.get('name')
        password = request.form.get('password')
    else:
        return "Вход не выполнен"        

@app.route("/smn_profile", methods=["GET", "POST"])
def smn_profile():
        return render_template('smn_profile.html')
