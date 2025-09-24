from flask import Blueprint, jsonify, request
from .models import db, Slot, Booking

api = Blueprint("api", __name__)

@api.route("/slots", methods=["GET"])
def get_slots():
    slots = Slot.query.all()
    return jsonify([{"id": s.id, "time": s.time, "available": s.available} for s in slots])

@api.route("/slots", methods=["POST"])
def add_slot():
    data = request.get_json()
    new_slot = Slot(time=data["time"], available=True)
    db.session.add(new_slot)
    db.session.commit()
    return jsonify({"message": "Slot added!"}), 201

@api.route("/bookings", methods=["GET"])
def get_bookings():
    bookings = Booking.query.all()
    return jsonify([{"id": b.id, "customer": b.customer, "slot_id": b.slot_id} for b in bookings])
