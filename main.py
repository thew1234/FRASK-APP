from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    name = 'Somchai'
    time = datetime.now()
    return render_template('index.html', name=name, time=time)

