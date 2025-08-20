from flask import Blueprint, request, jsonify

from database import get_conexion

product_bp = Blueprint("products", __name__, url_prefix="/api/products")

@product_bp.route("", methods=["GET"])
def products_get():
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products;")
    result = cursor.fetchall()
    return jsonify(result)

@product_bp.route("/<int:id>", methods=["GET"])
def products_find(id):
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM products WHERE id = {id};")
    result = cursor.fetchall()
    return jsonify(result[0])

@product_bp.route("", methods=["POST"])
def products_post():
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO products(category_id, name, price, quantity, ind_status, created_at) VALUES(%s, %s, %s, %s, 1, NOW());",
        (data["category_id"], data["name"], data["price"], data["quantity"])
    )
    db.commit()
    return jsonify({"message": "El Producto fue creado."})

@product_bp.route("/<int:id>", methods=["PUT"])
def products_put(id):
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE products SET category_id = %s, name = %s, price = %s, quantity = %s, ind_status = %s, updated_at = NOW() WHERE id = %s",
        (data["category_id"], data["name"], data["price"], data["quantity"], data["ind_status"], id)
    )
    db.commit()
    return jsonify({"message": "El Producto fue actualizado."})

@product_bp.route("/<int:id>", methods=["DELETE"])
def products_delete(id):
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(f"DELETE FROM products WHERE id = {id};")
    db.commit()
    return jsonify({"message": "El Producto fue Eliminado."})