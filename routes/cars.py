from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models.models import db, Car
import os
from werkzeug.utils import secure_filename

cars_bp = Blueprint('cars', __name__, url_prefix='/admin')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@cars_bp.route('/cars')
@login_required
def list_cars():
    if current_user.role != 'admin':
        flash("You are not authorized to access this page.", "danger")
        return redirect(url_for('user.home'))
    cars = Car.query.all()
    return render_template('Admin/cars.html', cars=cars)

@cars_bp.route('/cars/create', methods=['GET', 'POST'])
@login_required
def create_car():
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('cars.list_cars'))
    if request.method == 'POST':
        try:
            # Handle file upload
            file = request.files.get('image')
            filename = None
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))

            car = Car(
                make=request.form['make'],
                model=request.form['model'],
                year=int(request.form['year']),
                price=float(request.form['price']),
                image=filename
            )
            db.session.add(car)
            db.session.commit()
            flash("Car added successfully!", "success")
        except ValueError:
            flash("Invalid input for year or price.", "danger")
        except Exception as e:
            flash(f"An error occurred: {e}", "danger")
        return redirect(url_for('cars.list_cars'))
    return render_template('Admin/cars.html')

@cars_bp.route('/cars/<int:car_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_car(car_id):
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('cars.list_cars'))
    car = Car.query.get_or_404(car_id)
    if request.method == 'POST':
        try:
            car.make = request.form['make']
            car.model = request.form['model']
            car.year = int(request.form['year'])
            car.price = float(request.form['price'])
            car.available = 'available' in request.form

            # Handle file upload
            file = request.files.get('image')
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                car.image = filename

            db.session.commit()
            flash("Car updated successfully!", "success")
        except ValueError:
            flash("Invalid input for year or price.", "danger")
        except Exception as e:
            flash(f"An error occurred: {e}", "danger")
        return redirect(url_for('cars.list_cars'))
    return render_template('Admin/cars.html', car=car)

@cars_bp.route('/cars/<int:car_id>/delete', methods=['POST'])
@login_required
def delete_car(car_id):
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('cars.list_cars'))
    car = Car.query.get_or_404(car_id)
    db.session.delete(car)
    db.session.commit()
    flash("Car deleted successfully!", "success")
    return redirect(url_for('cars.list_cars'))




