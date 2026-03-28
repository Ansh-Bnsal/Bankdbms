from flask import Flask
from flask_cors import CORS
import pyodbc
from config import DB_CONNECTION

from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.staff import staff_bp
from routes.customer import customer_bp

app = Flask(__name__)
CORS(app)

def get_db_connection():
    return pyodbc.connect(DB_CONNECTION)

app.register_blueprint(auth_bp, url_prefix="/api")
app.register_blueprint(admin_bp, url_prefix="/api/admin")
app.register_blueprint(staff_bp, url_prefix="/api/staff")
app.register_blueprint(customer_bp, url_prefix="/api/customer")

@app.route("/")
def home():
    return "Backend running"

if __name__ == "__main__":
    app.run(debug=True)