from flask import Flask
from flask_login import LoginManager
from flask_migrate import Migrate
from models.models import db, User, create_admin

# Blueprints
from routes.admin import admin_bp
from routes.auth import auth_bp
from routes.user import user_bp
from routes.cars import cars_bp
from routes.customers import customers_bp
from routes.sales import sales_bp
from routes.salespeople import salespeople_bp

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:noha@localhost:5433/car_dealership'
app.config['SECRET_KEY'] = 'supersecretkey'
app.config['UPLOAD_FOLDER'] = 'static/images/cars'


db.init_app(app)
migrate = Migrate(app, db)

with app.app_context():
    db.create_all()
    create_admin(app)

# ---- Login Manager ----
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ---- Register Blueprints ----
app.register_blueprint(admin_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(cars_bp)
app.register_blueprint(customers_bp)
app.register_blueprint(sales_bp)
app.register_blueprint(salespeople_bp)

# ---- Run server ----
if __name__ == "__main__":
    app.run(debug=True)
