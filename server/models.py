from . import db

class Slot(db.Model):
    __tablename__ = "slots"

    id = db.Column(db.Integer, primary_key=True)
    time = db.Column(db.String(100), nullable=False)
    available = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f"<Slot {self.time}>"

class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    slot_id = db.Column(db.Integer, db.ForeignKey("slots.id"), nullable=False)

    slot = db.relationship("Slot", backref="bookings")

    def __repr__(self):
        return f"<Booking {self.customer_name}>"
