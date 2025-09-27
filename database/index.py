from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()

def init_db(app):
    """
    Initialize the database with the Flask app.
    Creates all tables defined in models.
    """
    db.init_app(app)
    with app.app_context():
        from models.your_model import Car, Customer, Sale
        db.create_all()
        print("Database initialized!")
