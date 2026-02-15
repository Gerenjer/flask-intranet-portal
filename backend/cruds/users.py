from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from backend.settings.db_settings import db
from backend.models.users import User

def create_user(username: str, password: str) -> User:
    user = User(username=username)
    user.set_password(password=password)

    try:
        db.session.add(user)
        db.session.commit()
        return user
    except IntegrityError:
        db.session.rollback()
        raise ValueError(' Пользователь с таким именем уже существует')
    except SQLAlchemyError as e:
        db.session.rollback()
        raise e
    

def get_user_by_username(username: str) -> User | None:
    return User.query.filter_by(username=username).first()

def get_user_by_id(user_id: int) -> User | None:
    return User.query.get(user_id)