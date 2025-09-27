from flask import Blueprint, render_template, request, redirect, url_for, flash
from database.index import db
from models.models import Car

cars_bp = Blueprint('cars', __name__, template_folder='../templates')

@cars_bp.route('/')
def list_cars():
    cars = Car.query.all()
    return render_template('index.html', cars=cars)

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
        flash("Car added successfully!", "success")
        return redirect(url_for('cars.list_cars'))
    return render_template('create.html')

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
        flash("Car updated successfully!", "success")
        return redirect(url_for('cars.list_cars'))
    return render_template('edit.html', car=car)

@cars_bp.route('/<int:car_id>/delete', methods=['POST'])
def delete_car(car_id):
    car = Car.query.get_or_404(car_id)
    db.session.delete(car)
    db.session.commit()
    flash("Car deleted successfully!", "success")
    return redirect(url_for('cars.list_cars'))
