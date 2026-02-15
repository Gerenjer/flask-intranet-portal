from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required

from backend.cruds.posts import (
    get_posts,
    get_post_or_404,
    create_post,
    delete_post,
)

posts_bp = Blueprint('posts', __name__)


@posts_bp.route('/')
@login_required
def index():
    posts = get_posts()
    posts_count = len(posts)
    return render_template('index.html', posts=posts, posts_count=posts_count)


@posts_bp.route('/api/posts/')
@login_required
def get_all_posts():
    posts = get_posts()
    return render_template('posts.html', posts=posts)

@posts_bp.route('/api/posts/<int:post_id>')
@login_required
def get_post(post_id):
    post = get_post_or_404(post_id)
    return render_template('post_info.html', post=post)


@posts_bp.route('/api/posts/add', methods=['GET', 'POST'])
@login_required
def add_post():
    if request.method == 'POST':

        title = request.form.get('title')
        description = request.form.get('description')

        create_post(title=title, description=description)

        flash('Задача была добавлена', 'success')

        return redirect(url_for('posts.index'))
    
    return render_template('add_post.html')


@posts_bp.route('/api/posts/delete/<int:post_id>', methods=['POST'])
@login_required
def delete_post_route(post_id):
    delete_post(post_id)
    flash('Вы успешно удалили задачу!', 'success')
    return redirect(url_for('posts.get_all_posts'))