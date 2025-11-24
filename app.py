import os
from flask import (Flask, render_template, request, redirect, url_for, flash, abort)
from dotenv import load_dotenv
from models import db, Snippet

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

# SQLAlchemy config
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

LANGUAGES = [
    "python", "javascript", "java", "php", "html", "css", "sql",
    "rust", "go", "c", "cpp", "csharp", "ruby", "kotlin", "swift",
    "typescript", "bash", "json", "xml", "yaml", "markdown"
]

@app.before_request
def create_tables_once():
    if not getattr(app, "tables_created", False):
        db.create_all()
        app.tables_created = True

@app.route("/")
def index():
    selected = request.args.get("lang", "").strip()
    if selected:
        snippets = Snippet.query.filter_by(language=selected).order_by(Snippet.created_at.desc()).all()
    else:
        snippets = Snippet.query.order_by(Snippet.created_at.desc()).all()

    return render_template(
        "index.html",
        snippets=snippets,
        languages=LANGUAGES,
        selected=selected
    )

@app.route("/snippet/<int:pk>")
def snippet_detail(pk):
    snip = Snippet.query.get_or_404(pk)
    return render_template("snippet_detail.html", s=snip)

@app.route("/add", methods=["GET", "POST"])
def add_snippet():
    if request.method == "POST":
        title = request.form["title"].strip()
        lang = request.form["language"].strip()
        code = request.form["code"]

        if not (title and lang and code):
            flash("All fields are required.", "warning")
            return redirect(url_for("add_snippet"))

        snip = Snippet(title=title, language=lang, code=code)
        db.session.add(snip)
        db.session.commit()

        flash("Snippet saved!", "success")
        return redirect(url_for("index"))

    return render_template("add_snippet.html", languages=LANGUAGES)

@app.route("/edit/<int:pk>", methods=["GET", "POST"])
def edit_snippet(pk):
    snip = Snippet.query.get_or_404(pk)

    if request.method == "POST":
        title = request.form["title"].strip()
        lang = request.form["language"].strip()
        code = request.form["code"]

        if not (title and lang and code):
            flash("All fields are required.", "warning")
            return redirect(url_for("edit_snippet", pk=pk))

        snip.title = title
        snip.language = lang
        snip.code = code
        db.session.commit()

        flash("Snippet updated!", "info")
        return redirect(url_for("snippet_detail", pk=pk))

    return render_template("edit_snippet.html", s=snip, languages=LANGUAGES)

@app.route("/delete/<int:pk>", methods=["POST"])
def delete_snippet(pk):
    snip = Snippet.query.get_or_404(pk)
    db.session.delete(snip)
    db.session.commit()

    flash("Snippet deleted.", "danger")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
