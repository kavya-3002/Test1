from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Backend running"

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify([
        {"id": 1, "name": "Kavya"},
        {"id": 2, "name": "Test User"}
    ])

@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    return jsonify({"message": "User added", "data": data})

if __name__ == '__main__':
    app.run(debug=True)
    
@app.route('/dashboard')
def dashboard():
    return jsonify({
        "students": 1200,
        "teachers": 150,
        "parents": 1260
    })