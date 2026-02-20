from db import db

class Vehicle(db.Model):
    __tablename__ = "vehicles"

    id = db.Column(db.Integer, primary_key=True)
    plate_number = db.Column(db.String(20), unique=True, nullable=False)
    make = db.Column(db.String(50), nullable=False)
    model = db.Column(db.String(50), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    odometer_km = db.Column(db.Integer, default=0)

from datetime import date

class Trip(db.Model):
    __tablename__ = "trips"

    id = db.Column(db.Integer, primary_key=True)

    vehicle_id = db.Column(db.Integer, db.ForeignKey("vehicles.id"), nullable=False)

    trip_date = db.Column(db.Date, nullable=False)
    distance_km = db.Column(db.Float, nullable=False)
    fuel_cost = db.Column(db.Float, nullable=False, default=0.0)

    vehicle = db.relationship("Vehicle", backref=db.backref("trips", lazy=True))
