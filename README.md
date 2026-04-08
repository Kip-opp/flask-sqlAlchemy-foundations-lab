*Flask-SQLAlchemy Earthquake API*

Overview

This project is a small Flask backend for Seismic Analytics Co. that manages global earthquake data using Flask‑SQLAlchemy. It replaces manual spreadsheet tracking with a database-backed API that:

Stores earthquake events in a relational database.

Supports fast lookup by event ID or by minimum magnitude.

Returns data in structured JSON so frontend tools (maps, dashboards, visualizations) can consume it easily.

The application models real earthquake records, exposes focused API endpoints, and includes tests to validate database and routing behavior.

Features

Earthquake Data Model
Earthquake events are stored in an earthquakes table using an Earthquake model with these fields:

id (int, primary key)

magnitude (float)

location (string)

year (int)

The model includes a __repr__ implementation for readable debug output like:

<Earthquake 1, 9.5, Chile, 1960>

*Database & Seeding*

The database schema is managed with Flask‑Migrate migration scripts.

Migrations set up the earthquakes table based on the SQLAlchemy model.

A seed.py script populates the database with sample data:

Chile, 9.5 (1960)

Alaska, 9.2 (1964)

Alaska, 8.6 (1946)

Banda Sea, 8.5 (1934)

Chile, 8.4 (1922)

These records make it easy to test queries and API responses in a realistic scenario.

API Endpoints
The Flask app exposes three main routes:

GET /
Returns a simple welcome or health-check message to confirm the server is running.

GET /earthquakes/<int:id>
Retrieves a single earthquake by its numeric ID.

On success (200), returns JSON:

json
{
  "id": 2,
  "location": "Alaska",
  "magnitude": 9.2,
  "year": 1964
}
If no record exists for that ID, returns a 404 with:

json
{
  "message": "Earthquake 9999 not found."
}
GET /earthquakes/magnitude/<float:magnitude>
Retrieves all earthquakes whose magnitude is greater than or equal to the provided value.

On success, always returns 200 with JSON shaped like:

json
{
  "count": 2,
  "quakes": [
    {
      "id": 1,
      "location": "Chile",
      "magnitude": 9.5,
      "year": 1960
    },
    {
      "id": 2,
      "location": "Alaska",
      "magnitude": 9.2,
      "year": 1964
    }
  ]
}
If no earthquakes match the threshold:

json
{
  "count": 0,
  "quakes": []
}
These endpoints are designed for easy integration with frontend visualizations and tools that expect JSON payloads.

Setup and Run

Follow these steps to install dependencies, initialize the database, seed the data, and start the Flask server.

1. Clone the project and install dependencies
bash
git clone <your-repo-url>
cd flask-sqlalchemy-foundations-lab
pipenv install
pipenv shell
2. Move into the server directory
bash
cd server
3. Configure Flask environment variables
Set the Flask app file and the port the server should run on:

bash
export FLASK_APP=app.py
export FLASK_RUN_PORT=5555
These environment variables tell Flask which application to run and which port to use when starting the development server.

4. Initialize database migrations
Run the following commands the first time you set up the project:

bash

flask db init
flask db migrate -m "initial migration"
flask db upgrade head
flask db init creates the migrations folder.

flask db migrate generates a migration script based on your models.

flask db upgrade head applies the migration and creates the database tables.

5. Seed the database
Populate the database with sample earthquake records:

bash
python seed.py
This adds the sample earthquake data used for development and testing.

6. Run the Flask server
Start the app with:

bash
flask run
By default (with FLASK_RUN_PORT=5555 set), the server will run at:

text
http://127.0.0.1:5555
Flask’s CLI starts the application defined by FLASK_APP, and the port is taken from FLASK_RUN_PORT.

7. Test the API routes
Once the server is running, you can hit these URLs in a browser or via curl/Postman:

text
http://127.0.0.1:5555/
http://127.0.0.1:5555/earthquakes/2
http://127.0.0.1:5555/earthquakes/9999
http://127.0.0.1:5555/earthquakes/magnitude/9.0
http://127.0.0.1:5555/earthquakes/magnitude/10.0
8. Run the test suite
To confirm everything works correctly, run:

bash
pytest testing/ --tb=short
This executes the included model and route tests to validate the application behavior.

Development Notes
Code in app.py includes comments explaining the purpose and logic of key routes and queries to make the intent clear to other developers.

