from flask import Flask
from flask_login import LoginManager
from flask_wtf import CSRFProtect
from flask_wtf.csrf import generate_csrf

from backend.settings.config import _config
from backend.settings.db_settings import db
from backend.routes.posts.posts_routes import posts_bp
from backend.routes.auth.auth_routes import auth_bp
from backend.cruds.users import get_user_by_id

login_manager = LoginManager()
csrf = CSRFProtect()


@login_manager.user_loader
def load_user(user_id):
    try:
        return get_user_by_id(int(user_id)) if user_id else None
    except (ValueError, TypeError):
        return None


def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')

    app.config.from_object(_config)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    @app.context_processor
    def inject_csrf_token():
        return dict(csrf_token=generate_csrf)

    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    with app.app_context():
        db.create_all()

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(posts_bp)

    return app


app = create_app()

