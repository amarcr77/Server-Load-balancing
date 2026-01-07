from flask import Flask, render_template, request, redirect
from load_balancer import assign_server
from sheets import log_request, get_stats

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]

        assigned_server = assign_server()
        log_request(username, assigned_server)

        return redirect("/dashboard")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    stats, total = get_stats()
    return render_template(
        "dashboard.html",
        stats=stats,
        total=total
    )

if __name__ == "__main__":
    app.run(debug=True)
