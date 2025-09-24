from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///laundry.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Slot(db.Model):
    __tablename__ = "slots"  
    id = db.Column(db.Integer, primary_key=True)
    time = db.Column(db.String(50), nullable=False)
    available = db.Column(db.Boolean, default=True)

    bookings = db.relationship("Booking", backref="slot", lazy=True)

    def __repr__(self):
        return f"<Slot {self.time}>"


class Booking(db.Model):
    __tablename__ = "bookings"
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    slot_id = db.Column(db.Integer, db.ForeignKey("slots.id"), nullable=False)

    def __repr__(self):
        return f"<Booking {self.customer_name}>"

@app.route("/")
def home():
    return "Laundry App Backend is working!"


if __name__ == "__main__":
    app.run(debug=True)
