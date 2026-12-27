from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///resolutions.db"
db = SQLAlchemy(app)


class Resolution(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ip_addr = db.Column(db.String, nullable=False)
    author = db.Column(db.String, nullable=False)
    resolution = db.Column(db.String, nullable=False)


with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def index():
    ip_addr = request.remote_addr
    resolution = db.session.execute(
        db.select(Resolution).filter_by(ip_addr=ip_addr)
    ).scalar_one_or_none()

    if request.method == "POST":
        author = request.form.get("author")
        resolution_content = request.form.get("resolution")
        if not author or not resolution_content:
            return "Missing fields", 400
        if resolution is None:
            db.session.add(
                Resolution(ip_addr=ip_addr, author=author, resolution=resolution_content)
            )
        else:
            resolution.author = author
            resolution.resolution = resolution_content
        db.session.commit()

    resolutions = db.session.scalars(
        db.select(Resolution).order_by(Resolution.id)
    ).all()
    return render_template("index.html", resolutions=resolutions, resolution=resolution)


if __name__ == "__main__":
    app.run()
