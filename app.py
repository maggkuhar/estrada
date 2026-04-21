import os
from flask import Flask

from голоса.routes import bp as bp_voices
from клонирование.routes import bp as bp_cloning
from озвучка.routes import bp as bp_voiceover

app = Flask(__name__)

app.register_blueprint(bp_voices)
app.register_blueprint(bp_cloning)
app.register_blueprint(bp_voiceover)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=False)
