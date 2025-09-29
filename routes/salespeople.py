from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.models import db, Salesperson

salespeople_bp = Blueprint('salespeople', __name__, url_prefix='/admin')

@salespeople_bp.route('/salespeople')
@login_required
def list_salespeople():
    if current_user.role != 'admin':
        flash("You are not authorized to access this page.", "danger")
        return redirect(url_for('user.home'))
    salespeople = Salesperson.query.all()
    return render_template('Admin/salespeople.html', salespeople=salespeople)

@salespeople_bp.route('/salespeople/create', methods=['GET', 'POST'])
@login_required
def create_salesperson():
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('salespeople.list_salespeople'))
    if request.method == 'POST':
        try:
            sp = Salesperson(
                name=request.form['name'],
                email=request.form['email'],
                phone=request.form['phone']
            )
            db.session.add(sp)
            db.session.commit()
            flash("Salesperson added successfully!", "success")
        except Exception as e:
            flash(f"An error occurred: {e}", "danger")
        return redirect(url_for('salespeople.list_salespeople'))
    return render_template('Admin/salespeople.html')

@salespeople_bp.route('/salespeople/<int:sp_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_salesperson(sp_id):
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('salespeople.list_salespeople'))
    sp = Salesperson.query.get_or_404(sp_id)
    if request.method == 'POST':
        try:
            sp.name = request.form['name']
            sp.email = request.form['email']
            sp.phone = request.form['phone']
            db.session.commit()
            flash("Salesperson updated successfully!", "success")
        except Exception as e:
            flash(f"An error occurred: {e}", "danger")
        return redirect(url_for('salespeople.list_salespeople'))
    return render_template('Admin/salespeople.html', salesperson=sp)

@salespeople_bp.route('/salespeople/<int:sp_id>/delete', methods=['POST'])
@login_required
def delete_salesperson(sp_id):
    if current_user.role != 'admin':
        flash("You are not authorized to perform this action.", "danger")
        return redirect(url_for('salespeople.list_salespeople'))
    sp = Salesperson.query.get_or_404(sp_id)
    db.session.delete(sp)
    db.session.commit()
    flash("Salesperson deleted successfully!", "success")
    return redirect(url_for('salespeople.list_salespeople'))
