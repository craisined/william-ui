from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///resolutions.db"
db = SQLAlchemy(app)


class Resolution(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String, nullable=False)
    resolution = db.Column(db.String, nullable=False)


with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        author = request.form.get("author")
        resolution = request.form.get("resolution")
        if author is None or resolution is None:
            return "Missing fields", 400
        db.session.add(Resolution(author=author, resolution=resolution))
        db.session.commit()

    resolutions = db.session.scalars(
        db.select(Resolution).order_by(Resolution.id)
    ).all()
    return render_template("index.html", resolutions=resolutions)


if __name__ == "__main__":
    app.run()
