from flask import Blueprint, request, jsonify

from database import get_conexion

user_bp = Blueprint("users", __name__, url_prefix="/api/users")

@user_bp.route("", methods=["GET"])
def users_get():
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users;")
    result = cursor.fetchall()
    return jsonify(result)

@user_bp.route("/<int:id>", methods=["GET"])
def users_find(id):
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM users WHERE id = {id};")
    result = cursor.fetchall()
    return jsonify(result[0])

@user_bp.route("", methods=["POST"])
def users_post():
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO users(name, email, password, ind_status, created_at) VALUES(%s, %s, %s, 1, NOW());",
        (data["name"], data["email"], data["password"])
    )
    db.commit()
    return jsonify({"message": "El User fue Creado."})

@user_bp.route("/<int:id>", methods=["PUT"])
def users_put(id):
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE users SET name = %s, email = %s, password = %s, ind_status = %s, updated_at = NOW() WHERE id = %s",
        (data["name"], data["email"], data["password"], data["ind_status"], id)
    )
    db.commit()
    return jsonify({"message": "El User fue Actualizado."})

@user_bp.route("/<int:id>", methods=["DELETE"])
def users_delete(id):
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(f"DELETE FROM users WHERE id = {id};")
    db.commit()
    return jsonify({"message": "El User fue Eliminado."})