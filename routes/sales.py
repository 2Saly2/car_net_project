from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.models import db, Sale, Car, Customer, Salesperson
from datetime import datetime

sales_bp = Blueprint('sales', __name__, url_prefix='/admin')

@sales_bp.route('/sales')
@login_required
def list_sales():
    if current_user.role != 'admin':
        flash("You are not authorized to access this page.", "danger")
        return redirect(url_for('user.home'))
    sales = Sale.query.all()
    return render_template('Admin/sales.html', sales=sales)

@sales_bp.route('/sales/create', methods=['GET', 'POST'])
@login_required
def create_sale():
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('sales.list_sales'))
        
    cars = Car.query.filter_by(available=True).all()
    customers = Customer.query.all()
    salespeople = Salesperson.query.all()
    
    if request.method == 'POST':
        try:
            car_id = int(request.form['car_id'])
            customer_id = int(request.form['customer_id'])
            sp_id = int(request.form['salesperson_id'])
            sale_price = float(request.form['sale_price'])
            
            sale = Sale(
                car_id=car_id,
                customer_id=customer_id,
                salesperson_id=sp_id,
                sale_price=sale_price,
                sale_date=datetime.utcnow()
            )
            
            car = Car.query.get(car_id)
            if car:
                car.available = False
            
            db.session.add(sale)
            db.session.commit()
            flash("Sale recorded successfully!", "success")
        except (ValueError, KeyError) as e:
            flash(f"Invalid input: {e}", "danger")
        except Exception as e:
            flash(f"An error occurred: {e}", "danger")
        return redirect(url_for('sales.list_sales'))
    
    return render_template('Admin/sales.html', cars=cars, customers=customers, salespeople=salespeople)

@sales_bp.route('/buy_car/<int:car_id>', methods=['POST'])
@login_required
def buy_car(car_id):
    car = Car.query.get_or_404(car_id)
    if not car.available:
        flash('This car is no longer available.', 'danger')
        return redirect(url_for('user.home'))

    customer = Customer.query.filter_by(user_id=current_user.id).first()
    if not customer:
        flash('Could not find your customer profile. Please contact support.', 'danger')
        return redirect(url_for('user.home'))

    # For simplicity, assign the first available salesperson
    salesperson = Salesperson.query.first()
    if not salesperson:
        flash('No salespeople are available at the moment. Please try again later.', 'danger')
        return redirect(url_for('user.home'))

    try:
        sale = Sale(
            car_id=car.id,
            customer_id=customer.id,
            salesperson_id=salesperson.id,
            sale_date=datetime.utcnow(),
            sale_price=car.price
        )
        car.available = False
        db.session.add(sale)
        db.session.commit()
        flash(f'Congratulations! You have successfully purchased the {car.make} {car.model}.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred during the purchase: {e}', 'danger')
    
    return redirect(url_for('user.home'))
