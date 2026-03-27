
from flask import Flask, request, jsonify


all_bookings = list()

app = Flask(__name__)

# root directory
@app.route('/')
def root():
    return 'to see current bookings, add bookings to address bar, to dind particular booking, add id or name or email'

# show all bookings
@app.route('/bookings', methods = ['GET'])
def show_bookings():
    return jsonify(all_bookings)

# find specific booking
@app.route('/bookings/<int:booking_id>', methods = ['GET'])
def find_booking(booking_id):
    booking = next((booking for booking in all_bookings if booking['id'] == booking_id), None)
    if booking is None:
        return jsonify({"error":"no booking found"})
    return jsonify(booking)

# make a new booking
@app.route('/bookings', methods = ['POST'])
def new_booking():
    if not request.json or not 'name' in request.json or not 'email' in request.json:
        return jsonify({"error":"incomplete information"})
    new_booking={
        "id": all_bookings[-1]["id"] + 1 if all_bookings else 1,
        "name":request.json['name'],
        "email":request.json["email"]
    }
    all_bookings.append(new_booking)
    return jsonify(new_booking)


# edit a current booking
@app.route('/bookings/<int:booking_id>', methods = ['PUT'])
def update_booking(booking_id):
    booking = next((booking for booking in all_bookings if booking["id"] == booking_id), None)
    if booking is None:
        return jsonify({"error": "booking not found"})
    booking['name'] = request.json.get('name', booking['name'])
    booking['email'] = request.json.get('email', booking['email'])
    return jsonify(booking)


# delete a booking
@app.route('/bookings/<int:booking_id>', methods = ['DELETE'])
def delete_booking(booking_id):
    global all_bookings
    all_bookings = [booking for booking in all_bookings if booking["id"] != booking_id]
    return jsonify({"result": "booking deleted"})


if __name__=='__main__':
    app.run(debug=True)