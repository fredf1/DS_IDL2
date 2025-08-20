from flask import Blueprint, request, jsonify

from database import get_conexion

customer_bp = Blueprint("customers", __name__, url_prefix="/api/customers")

@customer_bp.route("", methods=["GET"])
def customers_get():
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM customers;")
    result = cursor.fetchall()
    return jsonify(result)

@customer_bp.route("/<int:id>", methods=["GET"])
def categories_find(id):
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM customers WHERE id = {id};")
    result = cursor.fetchall()
    return jsonify(result[0])

@customer_bp.route("", methods=["POST"])
def customers_post():
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO customers(first_name, middle_name, last_name, document_number, phone_number, address, ind_status, created_at) VALUES(%s, %s, %s, %s, %s, %s, 1, NOW());",
        (data["first_name"], data["middle_name"], data["last_name"], data["document_number"], data["phone_number"], data["address"])
    )
    db.commit()
    return jsonify({"message": "El Cliente fue Creado."})

@customer_bp.route("/<int:id>", methods=["PUT"])
def customers_put(id):
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE customers SET first_name = %s, middle_name = %s, last_name = %s, document_number = %s, phone_number = %s, address = %s, ind_status = %s, updated_at = NOW() WHERE id = %s",
        (data["first_name"], data["middle_name"], data["last_name"], data["document_number"], data["phone_number"], data["address"], data["ind_status"], id)
    )
    db.commit()
    return jsonify({"message": "El Cliente fue Actualizado."})

@customer_bp.route("/<int:id>", methods=["DELETE"])
def customers_delete(id):
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(f"DELETE FROM customers WHERE id = {id};")
    db.commit()
    return jsonify({"message": "El Cliente fue Eliminado."})