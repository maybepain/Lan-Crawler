from flask import Blueprint, redirect, render_template, request, url_for

main_bp = Blueprint("main", __name__)

@main_bp.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        return redirect(url_for("interfaces.interface_page"))
    return render_template("disclaimer.html")

@main_bp.route("/home", methods=["GET", "POST"])
def home_page():
    return render_template("home_page.html")
