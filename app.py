from flask import Flask
from database.index import init_db

# Import all blueprints
from routes.cars import cars_bp
from routes.customers import customers_bp
from routes.salespeople import salespeople_bp
from routes.sales import sales_bp

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///car_dealership.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:root@localhost:5432/car_dealership'
# Initialize database
init_db(app)

# Register blueprints with prefixes
app.register_blueprint(cars_bp, url_prefix="/cars")
app.register_blueprint(customers_bp, url_prefix="/customers")
app.register_blueprint(salespeople_bp, url_prefix="/salespeople")
app.register_blueprint(sales_bp, url_prefix="/sales")


# Optional home route
@app.route('/')
def home():
    return "Welcome to Car Dealership Management!"

if __name__ == '__main__':
    app.run(debug=True)
