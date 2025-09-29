from flask import Blueprint, render_template, redirect, url_for, flash,request,jsonify
from flask_login import login_required, current_user
from models.models import Car,db
from sqlalchemy import cast, String

user_bp = Blueprint('user', __name__)

@user_bp.route("/home")
def home():
    cars = Car.query.filter_by(available=True).limit(6).all()
    return render_template("user/home.html", cars=cars)

@user_bp.route("/admin/dashboard")
@login_required
def admin_dashboard():
    if current_user.role != "admin":
        flash("Access denied! You must be an admin to view this page.", "danger")
        return redirect(url_for("user.home"))
    return render_template("admin/dashboard.html")

@user_bp.route("/car/<int:car_id>")
def car_details(car_id):
    car = Car.query.get_or_404(car_id)
    return render_template("user/car_details.html", car=car)

@user_bp.route('/search', methods=['GET'])
def search_cars():
    query = request.args.get('q', '').strip()

    cars = Car.query.filter(
        (Car.make.ilike(f"%{query}%")) | 
        (Car.model.ilike(f"%{query}%")) |
        (cast(Car.year, String).ilike(f"%{query}%"))
    ).all()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify([
            {
                "id": car.id,
                "make": car.make,
                "model": car.model,
                "year": car.year,
                "price": car.price,
                "available": car.available,
                "image": car.image
            } for car in cars
        ])

    return render_template('user/home.html', cars=cars)

@user_bp.route("/shop")
def shop():
    page = request.args.get('page', 1, type=int) 
    per_page = 6  

    cars_paginated = Car.query.filter_by(available=True).paginate(page=page, per_page=per_page)
    
    return render_template("user/shop.html", cars=cars_paginated)