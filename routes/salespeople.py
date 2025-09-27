from flask import Blueprint, render_template, request, redirect, url_for, flash
from database.index import db
from models.models import Salesperson

salespeople_bp = Blueprint('salespeople', __name__, template_folder='../templates')

@salespeople_bp.route('/')
def list_salespeople():
    salespeople = Salesperson.query.all()
    return render_template('index.html', salespeople=salespeople)

@salespeople_bp.route('/create', methods=['GET', 'POST'])
def create_salesperson():
    if request.method == 'POST':
        sp = Salesperson(
            name=request.form['name'],
            email=request.form['email'],
            phone=request.form['phone']
        )
        db.session.add(sp)
        db.session.commit()
        flash("Salesperson added successfully!", "success")
        return redirect(url_for('salespeople.list_salespeople'))
    return render_template('create.html')

@salespeople_bp.route('/<int:sp_id>/edit', methods=['GET', 'POST'])
def edit_salesperson(sp_id):
    sp = Salesperson.query.get_or_404(sp_id)
    if request.method == 'POST':
        sp.name = request.form['name']
        sp.email = request.form['email']
        sp.phone = request.form['phone']
        db.session.commit()
        flash("Salesperson updated successfully!", "success")
        return redirect(url_for('salespeople.list_salespeople'))
    return render_template('edit.html', salesperson=sp)

@salespeople_bp.route('/<int:sp_id>/delete', methods=['POST'])
def delete_salesperson(sp_id):
    sp = Salesperson.query.get_or_404(sp_id)
    db.session.delete(sp)
    db.session.commit()
    flash("Salesperson deleted successfully!", "success")
    return redirect(url_for('salespeople.list_salespeople'))
