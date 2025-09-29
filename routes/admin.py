from flask import Blueprint, render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from models.models import Car, Customer, Sale, Salesperson

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# ---- Dashboard ----
@admin_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.role != "admin":
        flash("Access denied! You must be an admin.", "danger")
        return redirect(url_for("user.home"))

    # Counts
    cars_count = Car.query.count()
    customers_count = Customer.query.count()
    sales_count = Sale.query.count()
    salespeople_count = Salesperson.query.count()

    return render_template(
        "admin/dashboard.html",
        cars_count=cars_count,
        customers_count=customers_count,
        sales_count=sales_count,
        salespeople_count=salespeople_count
    )

# ---- Cars Page ----
@admin_bp.route("/cars")
@login_required
def cars():
    if current_user.role != "admin":
        flash("Access denied! You must be an admin.", "danger")
        return redirect(url_for("user.home"))

    all_cars = Car.query.all()
    return render_template("admin/cars.html", cars=all_cars)

# ---- Customers Page ----
@admin_bp.route("/customers")
@login_required
def customers():
    if current_user.role != "admin":
        flash("Access denied! You must be an admin.", "danger")
        return redirect(url_for("user.home"))

    all_customers = Customer.query.all()
    return render_template("admin/customers.html", customers=all_customers)

# ---- Sales Page ----
@admin_bp.route("/sales")
@login_required
def sales():
    if current_user.role != "admin":
        flash("Access denied! You must be an admin.", "danger")
        return redirect(url_for("user.home"))

    all_sales = Sale.query.all()
    return render_template("admin/sales.html", sales=all_sales)

# ---- Salespeople Page ----
@admin_bp.route("/salespeople")
@login_required
def salespeople():
    if current_user.role != "admin":
        flash("Access denied! You must be an admin.", "danger")
        return redirect(url_for("user.home"))

    all_salespeople = Salesperson.query.all()
    return render_template("admin/salespeople.html", salespeople=all_salespeople)
