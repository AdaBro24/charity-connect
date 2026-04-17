from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # Password to our database
    app.config['SECRET_KEY'] = '123'
    # Needs to be done
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://charityconnect_rhd6_user:7sN8ae8sLcPxjuI5kykP6DthkOLjAiNU@dpg-d5i0ha15pdvs73bols6g-a.frankfurt-postgres.render.com/charityconnect_rhd6'
    # Not to have errors and for memory save
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    # User class needs to be implemented
    from .models import User

    # Loading user
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # auth needs to be implemented
    from .auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from .main import main_bp
    app.register_blueprint(main_bp)

    return app




