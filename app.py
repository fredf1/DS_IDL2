"""
Instituto Continental
IDL2
Williams Yucra
"""
from flask import Flask
from routes.products_blueprint import product_bp
from routes.categories_blueprint import category_bp
from routes.customers_blueprint import customer_bp
from routes.users_blueprint import user_bp

app = Flask(__name__)

app.register_blueprint(product_bp)
app.register_blueprint(category_bp)
app.register_blueprint(customer_bp)
app.register_blueprint(user_bp)

@app.route("/")
def index():
    return "API , consumo de services: categoria, clientes, usuarios y productos"

if __name__ == "__main__":
    app.run(debug=True, port=4000)