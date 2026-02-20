import os
from flask import Flask, jsonify, render_template, request, redirect, url_for
from dotenv import load_dotenv
from sqlalchemy import func
from datetime import datetime
from db import db, db_uri   
from models import Vehicle, Trip  # noqa

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev")
app.config["SQLALCHEMY_DATABASE_URI"] = db_uri()
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/vehicles")
def vehicles():
    items = Vehicle.query.all()
    return render_template("vehicles.html", vehicles=items)


@app.post("/vehicles")
def add_vehicle():
    v = Vehicle(
        plate_number=request.form["plate_number"].strip(),
        make=request.form["make"].strip(),
        model=request.form["model"].strip(),
        year=int(request.form["year"]),
        odometer_km=int(request.form.get("odometer_km") or 0),
    )
    db.session.add(v)
    db.session.commit()
    return redirect(url_for("vehicles"))

@app.post("/vehicles/<int:vehicle_id>/delete")
def delete_vehicle(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    db.session.delete(vehicle)
    db.session.commit()
    return redirect(url_for("vehicles"))

@app.get("/vehicles/<int:vehicle_id>/edit")
def edit_vehicle(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    return render_template("edit_vehicle.html", vehicle=vehicle)


@app.post("/vehicles/<int:vehicle_id>/edit")
def update_vehicle(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)

    vehicle.plate_number = request.form["plate_number"].strip()
    vehicle.make = request.form["make"].strip()
    vehicle.model = request.form["model"].strip()
    vehicle.year = int(request.form["year"])
    vehicle.odometer_km = int(request.form.get("odometer_km") or 0)

    db.session.commit()

    return redirect(url_for("vehicles"))

@app.get("/vehicles/<int:vehicle_id>")
def vehicle_detail(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    trips = Trip.query.filter_by(vehicle_id=vehicle_id).order_by(Trip.trip_date.desc()).all()
    return render_template("vehicle_detail.html", vehicle=vehicle, trips=trips)


@app.post("/vehicles/<int:vehicle_id>/trips")
def add_trip(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)

    trip_date = datetime.strptime(request.form["trip_date"], "%Y-%m-%d").date()
    distance_km = float(request.form["distance_km"])
    fuel_cost = float(request.form.get("fuel_cost") or 0)

    t = Trip(
        vehicle_id=vehicle.id,
        trip_date=trip_date,
        distance_km=distance_km,
        fuel_cost=fuel_cost
    )
    db.session.add(t)
    db.session.commit()
    return redirect(url_for("vehicle_detail", vehicle_id=vehicle.id))

@app.get("/api/summary")
def api_summary():
    vehicle_count = db.session.query(func.count(Vehicle.id)).scalar() or 0
    trip_count = db.session.query(func.count(Trip.id)).scalar() or 0

    total_km = db.session.query(func.coalesce(func.sum(Trip.distance_km), 0.0)).scalar()
    total_fuel = db.session.query(func.coalesce(func.sum(Trip.fuel_cost), 0.0)).scalar()

    cost_per_km = (total_fuel / total_km) if total_km and total_km > 0 else 0.0

    return jsonify({
        "vehicle_count": int(vehicle_count),
        "trip_count": int(trip_count),
        "total_km": float(total_km),
        "total_fuel": float(total_fuel),
        "cost_per_km": float(cost_per_km),
    })

@app.get("/api/vehicle-distance")
def api_vehicle_distance():
    results = (
        db.session.query(
            Vehicle.plate_number,
            func.coalesce(func.sum(Trip.distance_km), 0.0).label("total_km"),
        )
        .outerjoin(Trip, Trip.vehicle_id == Vehicle.id)
        .group_by(Vehicle.id)
        .order_by(Vehicle.plate_number.asc())
        .all()
    )

    data = [{"plate": plate, "total_km": float(total_km)} for plate, total_km in results]
    return jsonify(data)



with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
