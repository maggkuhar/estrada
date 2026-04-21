from flask import Blueprint, render_template

bp = Blueprint('cloning', __name__, template_folder='templates')


@bp.route('/клонирование')
def index():
    return render_template('index.html')
