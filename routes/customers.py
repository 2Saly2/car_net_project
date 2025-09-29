from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.models import db, Customer

customers_bp = Blueprint('customers', __name__, url_prefix='/admin')

@customers_bp.route('/customers')
@login_required
def list_customers():
    if current_user.role != 'admin':
        flash("You are not authorized to access this page.", "danger")
        return redirect(url_for('user.home'))
    customers = Customer.query.all()
    return render_template('Admin/customers.html', customers=customers)

@customers_bp.route('/customers/create', methods=['GET', 'POST'])
@login_required
def create_customer():
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('customers.list_customers'))
    if request.method == 'POST':
        try:
            customer = Customer(
                name=request.form['name'],
                email=request.form['email'],
                phone=request.form['phone']
            )
            db.session.add(customer)
            db.session.commit()
            flash("Customer added successfully!", "success")
        except Exception as e:
            flash(f"An error occurred: {e}", "danger")
        return redirect(url_for('customers.list_customers'))
    return render_template('Admin/customers.html')

@customers_bp.route('/customers/<int:customer_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_customer(customer_id):
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('customers.list_customers'))
    customer = Customer.query.get_or_404(customer_id)
    if request.method == 'POST':
        try:
            customer.name = request.form['name']
            customer.email = request.form['email']
            customer.phone = request.form['phone']
            db.session.commit()
            flash("Customer updated successfully!", "success")
        except Exception as e:
            flash(f"An error occurred: {e}", "danger")
        return redirect(url_for('customers.list_customers'))
    return render_template('Admin/customers.html', customer=customer)

@customers_bp.route('/customers/<int:customer_id>/delete', methods=['POST'])
@login_required
def delete_customer(customer_id):
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('customers.list_customers'))
    customer = Customer.query.get_or_404(customer_id)
    db.session.delete(customer)
    db.session.commit()
    flash("Customer deleted successfully!", "success")
    return redirect(url_for('customers.list_customers'))
