from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/catalogo.html")
def catalogo():
    return render_template("catalogo.html")

@app.route("/videoteca.html")
def videoteca():
    return render_template("videoteca.html")

@app.route("/admin-dashboard.html")
def admin_dashboard():
    return render_template("admin-dashboard.html")

@app.route("/admin-libros.html")
def admin_libros():
    return render_template("admin-libros.html")

@app.route("/admin-login.html")
def admin_login():
    return render_template("admin-login.html")

@app.route("/libro-detalle.html")
def libro_detalle():
    return render_template("libro-detalle.html")

if __name__ == "__main__":
    app.run(debug=True, port=8000)
