from typing import List
from sqlalchemy.exc import SQLAlchemyError

from backend.settings.db_settings import db
from backend.models.posts import Post

def create_post(title, description) -> Post:
    title = (title or "").strip()
    description = (description or "").strip()

    if not title:
        raise ValueError("Title is required")
    
    post = Post(title=title, description=description)

    try:
        db.session.add(post)
        db.session.commit()
        return post
    except SQLAlchemyError as e:
        db.session.rollback()
        raise e
    

def get_post_or_404(post_id) -> Post:
    return Post.query.get_or_404(post_id)


def get_posts() -> List[Post]:
    return Post.query.all()


def update_post(post_id, title, description) -> Post:
    post = Post.query.get_or_404()

    if title is not None:
        new_title = (title or "").strip()
        if not new_title:
            raise ValueError("Title cannot be empty")
        post.title = new_title

    if description is not None:
        post.description = (description or "").strip()

    try:
        db.session.commit()
        return post
    except SQLAlchemyError as e:
        db.session.rollback()
        raise e
    

def delete_post(post_id) -> None:
    post = Post.query.get_or_404(post_id)

    try:
        db.session.delete(post)
        db.session.commit()
    except SQLAlchemyError as e:
        db.session.rollback()
        raise e
