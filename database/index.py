from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_db(app):
    """Initialize the database with Flask app and create tables."""
    db.init_app(app)
    with app.app_context():
        from models.models import Car, Customer, Salesperson, Sale
        db.create_all()
        print("Database initialized!")
