import os
import subprocess
from functools import wraps
from flask import Blueprint, render_template, request, jsonify, Response
from werkzeug.utils import secure_filename

bp = Blueprint('voices', __name__, template_folder='templates')

UPLOAD_FOLDER = "/root/estrada/rvc/assets/datasets/исходник_голос"
ALLOWED_EXTENSIONS = {"wav", "mp3", "flac", "ogg", "m4a"}

AUTH_USER = "maggkyhar"
AUTH_PASS = subprocess.run(["vault", "get", "rvc_password"], capture_output=True, text=True).stdout.strip()


def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or auth.username != AUTH_USER or auth.password != AUTH_PASS:
            return Response(
                'Требуется авторизация', 401,
                {'WWW-Authenticate': 'Basic realm="RVC Upload"'}
            )
        return f(*args, **kwargs)
    return decorated


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/rvc')
@requires_auth
def rvc_upload():
    files = []
    if os.path.exists(UPLOAD_FOLDER):
        files = [f for f in os.listdir(UPLOAD_FOLDER) if os.path.isfile(os.path.join(UPLOAD_FOLDER, f))]
    return render_template('rvc_upload.html', files=files)


@bp.route('/rvc/upload', methods=['POST'])
@requires_auth
def upload():
    uploaded = []
    errors = []
    for file in request.files.getlist('files'):
        if file.filename == '':
            continue
        if allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(UPLOAD_FOLDER, filename))
            uploaded.append(filename)
        else:
            errors.append(file.filename)
    return jsonify({"uploaded": uploaded, "errors": errors})


@bp.route('/rvc/delete', methods=['POST'])
@requires_auth
def delete_file():
    filename = request.json.get('filename', '')
    path = os.path.join(UPLOAD_FOLDER, secure_filename(filename))
    if os.path.exists(path):
        os.remove(path)
        return jsonify({"ok": True})
    return jsonify({"ok": False})
