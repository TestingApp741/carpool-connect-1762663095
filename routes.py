from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models import User, Ride, RideRequest, db
from werkzeug.security import generate_password_hash, check_password_hash

routes = Blueprint('routes', __name__)

@routes.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    email = data.get('email')

    if not username or not password or not email:
        return jsonify({"msg": "Missing required fields"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"msg": "Username already exists"}), 400

    hashed_password = generate_password_hash(password)
    new_user = User(username=username, password=hashed_password, email=email)

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"msg": "User registered successfully"}), 201

@routes.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()

    if user and check_password_hash(user.password, password):
        access_token = create_access_token(identity=user.id)
        return jsonify(access_token=access_token), 200

    return jsonify({"msg": "Bad username or password"}), 401

@routes.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)

    if not user:
        return jsonify({"msg": "User not found"}), 404

    return jsonify({
        "username": user.username,
        "email": user.email,
        "rides_offered": [ride.to_dict() for ride in user.rides_offered],
        "rides_requested": [request.to_dict() for request in user.ride_requests]
    }), 200

@routes.route('/rides', methods=['POST'])
@jwt_required()
def create_ride():
    data = request.get_json()
    current_user_id = get_jwt_identity()
    destination = data.get('destination')
    departure_time = data.get('departure_time')

    if not destination or not departure_time:
        return jsonify({"msg": "Missing required fields"}), 400

    new_ride = Ride(destination=destination, departure_time=departure_time, offered_by_id=current_user_id)

    db.session.add(new_ride)
    db.session.commit()

    return jsonify({"msg": "Ride created successfully", "ride_id": new_ride.id}), 201

@routes.route('/rides/<int:ride_id>/request', methods=['POST'])
@jwt_required()
def request_ride(ride_id):
    current_user_id = get_jwt_identity()
    ride = Ride.query.get(ride_id)

    if not ride:
        return jsonify({"msg": "Ride not found"}), 404

    new_request = RideRequest(ride_id=ride.id, user_id=current_user_id)

    db.session.add(new_request)
    db.session.commit()

    return jsonify({"msg": "Ride request submitted successfully"}), 201

@routes.route('/rides', methods=['GET'])
def get_rides():
    rides = Ride.query.all()
    return jsonify([ride.to_dict() for ride in rides]), 200

@routes.route('/rides/<int:ride_id>', methods=['GET'])
def get_ride(ride_id):
    ride = Ride.query.get(ride_id)

    if not ride:
        return jsonify({"msg": "Ride not found"}), 404

    return jsonify(ride.to_dict()), 200

@routes.route('/rides/<int:ride_id>', methods=['DELETE'])
@jwt_required()
def delete_ride(ride_id):
    current_user_id = get_jwt_identity()
    ride = Ride.query.get(ride_id)

    if not ride:
        return jsonify({"msg": "Ride not found"}), 404

    if ride.offered_by_id != current_user_id:
        return jsonify({"msg": "Unauthorized to delete this ride"}), 403

    db.session.delete(ride)
    db.session.commit()

    return jsonify({"msg": "Ride deleted successfully"}), 200

@routes.route('/rides/<int:ride_id>/requests', methods=['GET'])
@jwt_required()
def get_ride_requests(ride_id):
    ride = Ride.query.get(ride_id)

    if not ride:
        return jsonify({"msg": "Ride not found"}), 404

    requests = RideRequest.query.filter_by(ride_id=ride.id).all()
    return jsonify([request.to_dict() for request in requests]), 200

def create_app():
    from flask import Flask
    from config import load_config

    app = Flask(__name__)
    app.config.from_object(load_config('development'))

    with app.app_context():
        db.create_all()

    app.register_blueprint(routes)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)