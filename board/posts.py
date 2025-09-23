<<<<<<< HEAD
from flask import (
    Blueprint,
    redirect,
    render_template,
    request,
    url_for,
)

from board.database import get_db
=======

>>>>>>> b4b711ca0e6b1484a66bc44ed5c733cb6b8ad12a

bp = Blueprint("posts", __name__)

@bp.route("/create", methods=("GET", "POST"))
def create():
<<<<<<< HEAD
    if request.method == "POST":
        author = request.form["author"] or "Anonymous"
        message = request.form["message"]

        if message:
            db = get_db()
            db.execute(
                "INSERT INTO post (author, message) VALUES (?, ?)",
                (author, message),
            )
            db.commit()
            return redirect(url_for("posts.posts"))

=======
>>>>>>> b4b711ca0e6b1484a66bc44ed5c733cb6b8ad12a
    return render_template("posts/create.html")

@bp.route("/posts")
def posts():
<<<<<<< HEAD

=======
    posts = []  # sementara masih kosong
    return render_template("posts/posts.html", posts=posts)
>>>>>>> b4b711ca0e6b1484a66bc44ed5c733cb6b8ad12a
