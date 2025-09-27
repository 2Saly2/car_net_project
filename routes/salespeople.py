from flask import Blueprint, render_template, request, redirect, url_for
from models.your_model import db, Salesperson

salespeople_bp = Blueprint('salespeople', __name__, url_prefix='/salespeople')

# List all salespeople
@salespeople_bp.route('/')
def list_salespeople():
    salespeople = Salesperson.query.all()
    return render_template('salespeople/index.html', salespeople=salespeople)

# Create salesperson
@salespeople_bp.route('/create', methods=['GET', 'POST'])
def create_salesperson():
    if request.method == 'POST':
        salesperson = Salesperson(
            name=request.form['name'],
            email=request.form['email'],
            phone=request.form['phone']
        )
        db.session.add(salesperson)
        db.session.commit()
        return redirect(url_for('salespeople.list_salespeople'))
    return render_template('salespeople/create.html')

# Edit salesperson
@salespeople_bp.route('/<int:sp_id>/edit', methods=['GET', 'POST'])
def edit_salesperson(sp_id):
    sp = Salesperson.query.get_or_404(sp_id)
    if request.method == 'POST':
        sp.name = request.form['name']
        sp.email = request.form['email']
        sp.phone = request.form['phone']
        db.session.commit()
        return redirect(url_for('salespeople.list_salespeople'))
    return render_template('salespeople/edit.html', salesperson=sp)

# Delete salesperson
@salespeople_bp.route('/<int:sp_id>/delete', methods=['POST'])
def delete_salesperson(sp_id):
    sp = Salesperson.query.get_or_404(sp_id)
    db.session.delete(sp)
    db.session.commit()
    return redirect(url_for('salespeople.list_salespeople'))
