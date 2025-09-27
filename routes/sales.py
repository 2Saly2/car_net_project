from flask import Blueprint, render_template, request, redirect, url_for, flash
from database.index import db
from models.models import Sale, Car, Customer, Salesperson
from datetime import datetime

sales_bp = Blueprint('sales', __name__, template_folder='../templates')

@sales_bp.route('/')
def list_sales():
    sales = Sale.query.all()
    return render_template('index.html', sales=sales)

@sales_bp.route('/create', methods=['GET', 'POST'])
def create_sale():
    cars = Car.query.filter_by(available=True).all()
    customers = Customer.query.all()
    salespeople = Salesperson.query.all()
    
    if request.method == 'POST':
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
        car.available = False
        
        db.session.add(sale)
        db.session.commit()
        flash("Sale recorded successfully!", "success")
        return redirect(url_for('sales.list_sales'))
    
    return render_template('create.html', cars=cars, customers=customers, salespeople=salespeople)
