from flask import Flask, redirect, url_for
from models import db
from controllers.cinema_controller import cinema_bp

app = Flask(__name__, template_folder="views/templates", static_folder="views/static")


@app.route("/")
def home():
    return redirect(url_for("cinema.index"))
    
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///cinema.db"
app.config["SECRET_KEY"] = "secret"

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(cinema_bp)

if __name__ == "__main__":
    app.run(debug=True)
