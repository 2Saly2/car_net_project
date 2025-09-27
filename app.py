from flask import Flask, render_template, redirect,url_for

from database.index import init_db

# Import all blueprints
from routes.cars import cars_bp
from routes.customers import customers_bp
from routes.salespeople import salespeople_bp
from routes.sales import sales_bp

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:noha@localhost:5433/car_dealership'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'supersecretkey'  # Flash messages

# Initialize database
init_db(app)

# Register blueprints
app.register_blueprint(cars_bp, url_prefix="/cars")
app.register_blueprint(customers_bp, url_prefix="/customers")
app.register_blueprint(salespeople_bp, url_prefix="/salespeople")
app.register_blueprint(sales_bp, url_prefix="/sales")

# Home route
@app.route('/')
def root():
    return redirect(url_for('home'))

# Home page
@app.route('/home')
def home():
    return render_template('home.html')


if __name__ == '__main__':
    app.run(debug=True)
