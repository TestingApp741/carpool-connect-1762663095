from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from typing import List, Optional

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id: int = db.Column(db.Integer, primary_key=True)
    username: str = db.Column(db.String(80), unique=True, nullable=False)
    email: str = db.Column(db.String(120), unique=True, nullable=False)
    password_hash: str = db.Column(db.String(128), nullable=False)
    rides_offered: List['Ride'] = db.relationship('Ride', backref='offered_by', lazy=True)
    ride_requests: List['RideRequest'] = db.relationship('RideRequest', backref='requested_by', lazy=True)
    reviews: List['Review'] = db.relationship('Review', backref='reviewer', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'

class Ride(db.Model):
    __tablename__ = 'rides'
    
    id: int = db.Column(db.Integer, primary_key=True)
    origin: str = db.Column(db.String(120), nullable=False)
    destination: str = db.Column(db.String(120), nullable=False)
    departure_time: datetime = db.Column(db.DateTime, nullable=False)
    seats_available: int = db.Column(db.Integer, nullable=False)
    offered_by_id: int = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    ride_requests: List['RideRequest'] = db.relationship('RideRequest', backref='ride', lazy=True)
    reviews: List['Review'] = db.relationship('Review', backref='ride', lazy=True)

    def __repr__(self):
        return f'<Ride from {self.origin} to {self.destination}>'

class RideRequest(db.Model):
    __tablename__ = 'ride_requests'
    
    id: int = db.Column(db.Integer, primary_key=True)
    ride_id: int = db.Column(db.Integer, db.ForeignKey('rides.id'), nullable=False)
    requested_by_id: int = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    status: str = db.Column(db.String(20), default='pending')

    def __repr__(self):
        return f'<RideRequest for Ride ID {self.ride_id}>'

class Review(db.Model):
    __tablename__ = 'reviews'
    
    id: int = db.Column(db.Integer, primary_key=True)
    ride_id: int = db.Column(db.Integer, db.ForeignKey('rides.id'), nullable=False)
    reviewer_id: int = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    rating: int = db.Column(db.Integer, nullable=False)
    comment: Optional[str] = db.Column(db.String(500))

    def __repr__(self):
        return f'<Review for Ride ID {self.ride_id} by User ID {self.reviewer_id}>'

def init_db(app):
    with app.app_context():
        db.create_all()