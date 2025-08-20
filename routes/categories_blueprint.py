from flask import Blueprint, request, jsonify

from database import get_conexion

category_bp = Blueprint("categories", __name__, url_prefix="/api/categories")

@category_bp.route("", methods=["GET"])
def categories_get():
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM categories;")
    result = cursor.fetchall()
    return jsonify(result)

@category_bp.route("/<int:id>", methods=["GET"])
def categories_find(id):
    db = get_conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM categories WHERE id = {id};")
    result = cursor.fetchall()
    return jsonify(result[0])

@category_bp.route("", methods=["POST"])
def categories_post():
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO categories(category_id, name, ind_status, created_at) VALUES(%s, %s, 1, NOW());",
        (data["category_id"], data["name"])
    )
    db.commit()
    return jsonify({"message": "La Categoría fue Creada."})

@category_bp.route("/<int:id>", methods=["PUT"])
def categories_put(id):
    data = request.get_json()
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE categories SET category_id = %s, name = %s, ind_status = %s, updated_at = NOW() WHERE id = %s",
        (data["category_id"], data["name"], data["ind_status"], id)
    )
    db.commit()
    return jsonify({"message": "La Categoria Actualizada."})

@category_bp.route("/<int:id>", methods=["DELETE"])
def categories_delete(id):
    db = get_conexion()
    cursor = db.cursor()
    cursor.execute(f"DELETE FROM categories WHERE id = {id};")
    db.commit()
    return jsonify({"message": "La Categoria fue Eliminada."})