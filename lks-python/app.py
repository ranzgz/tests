from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Rafka", "age": 17},
    {"id": 2, "name": "Bifa", "age": 17}
]

# GET - Mengambil semua user
@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify({
        "success": True,
        "data": users
    })

# GET - Mengambil user berdasarkan ID
@app.route("/api/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)

    if not user:
        return jsonify({
            "success": False,
            "message": "User tidak ditemukan"
        }), 404

    return jsonify(user)

# POST - Menambahkan user
@app.route("/api/users", methods=["POST"])
def create_user():
    data = request.get_json()

    new_user = {
        "id": len(users) + 1,
        "name": data["name"],
        "age": data["age"]
    }

    users.append(new_user)

    return jsonify({
        "success": True,
        "data": new_user
    }), 201

if __name__ == "__main__":
    app.run(port=5000, debug=True)