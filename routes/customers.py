from flask import Blueprint, render_template, request, redirect, url_for
from models.your_model import db, Customer

customers_bp = Blueprint('customers', __name__, url_prefix='/customers')

# List all customers
@customers_bp.route('/')
def list_customers():
    customers = Customer.query.all()
    return render_template('customers/index.html', customers=customers)

# Create customer
@customers_bp.route('/create', methods=['GET', 'POST'])
def create_customer():
    if request.method == 'POST':
        customer = Customer(
            name=request.form['name'],
            email=request.form['email'],
            phone=request.form['phone']
        )
        db.session.add(customer)
        db.session.commit()
        return redirect(url_for('customers.list_customers'))
    return render_template('customers/create.html')

# Edit customer
@customers_bp.route('/<int:customer_id>/edit', methods=['GET', 'POST'])
def edit_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    if request.method == 'POST':
        customer.name = request.form['name']
        customer.email = request.form['email']
        customer.phone = request.form['phone']
        db.session.commit()
        return redirect(url_for('customers.list_customers'))
    return render_template('customers/edit.html', customer=customer)

# Delete customer
@customers_bp.route('/<int:customer_id>/delete', methods=['POST'])
def delete_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    db.session.delete(customer)
    db.session.commit()
    return redirect(url_for('customers.list_customers'))
