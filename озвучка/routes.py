from flask import Blueprint, render_template

bp = Blueprint('voiceover', __name__, template_folder='templates')


@bp.route('/озвучка')
def index():
    return render_template('index.html')
