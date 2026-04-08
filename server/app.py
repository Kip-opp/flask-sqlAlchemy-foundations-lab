# server/app.py
#!/usr/bin/env python3

from flask import Flask, make_response
from flask_migrate import Migrate

from models import db, Earthquake

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.json.compact = False

migrate = Migrate(app, db)
db.init_app(app)


@app.route("/")
def index():
    """Root endpoint that returns a welcome message for the Flask SQLAlchemy Lab."""
    body = {"message": "Flask SQLAlchemy Lab 1"}
    return make_response(body, 200)


@app.route("/earthquakes/<int:id>")
def get_earthquake(id):
    """Retrieve a single earthquake by its ID. Returns JSON data if found, or 404 with error message if not."""
    earthquake = Earthquake.query.get(id)
    if earthquake:
        return make_response(
            {
                "id": earthquake.id,
                "location": earthquake.location,
                "magnitude": earthquake.magnitude,
                "year": earthquake.year,
            },
            200,
        )
    else:
        return make_response({"message": f"Earthquake {id} not found."}, 404)


@app.route("/earthquakes/magnitude/<float:magnitude>")
def get_earthquakes_by_magnitude(magnitude):
    """Retrieve all earthquakes with magnitude >= the given value. Returns JSON with count and list of quakes."""
    quakes = Earthquake.query.filter(Earthquake.magnitude >= magnitude).all()
    quakes_list = [
        {
            "id": q.id,
            "location": q.location,
            "magnitude": q.magnitude,
            "year": q.year,
        }
        for q in quakes
    ]
    return make_response({"count": len(quakes_list), "quakes": quakes_list}, 200)


if __name__ == "__main__":
    app.run(port=5555, debug=True)
