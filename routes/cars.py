from flask import Blueprint, render_template, request, redirect, url_for
from models.your_model import db, Car

cars_bp = Blueprint('cars', __name__, url_prefix='/cars')

# List all cars
@cars_bp.route('/')
def list_cars():
    cars = Car.query.all()
    return render_template('cars/index.html', cars=cars)

# Create new car
@cars_bp.route('/create', methods=['GET', 'POST'])
def create_car():
    if request.method == 'POST':
        car = Car(
            make=request.form['make'],
            model=request.form['model'],
            year=int(request.form['year']),
            price=float(request.form['price'])
        )
        db.session.add(car)
        db.session.commit()
        return redirect(url_for('cars.list_cars'))
    return render_template('cars/create.html')

# Edit car
@cars_bp.route('/<int:car_id>/edit', methods=['GET', 'POST'])
def edit_car(car_id):
    car = Car.query.get_or_404(car_id)
    if request.method == 'POST':
        car.make = request.form['make']
        car.model = request.form['model']
        car.year = int(request.form['year'])
        car.price = float(request.form['price'])
        car.available = 'available' in request.form
        db.session.commit()
        return redirect(url_for('cars.list_cars'))
    return render_template('cars/edit.html', car=car)

# Delete car
@cars_bp.route('/<int:car_id>/delete', methods=['POST'])
def delete_car(car_id):
    car = Car.query.get_or_404(car_id)
    db.session.delete(car)
    db.session.commit()
    return redirect(url_for('cars.list_cars'))
