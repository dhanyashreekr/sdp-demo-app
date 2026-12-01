from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello from SDP!'

@app.route('/health')
def health():
    return {'status': 'ok'}

<<<<<<< HEAD
@app.route('/about')
def about():
    return 'SDP Demo App - Feature Branch'
=======
@app.route('/status')
def status():
    return 'Running on branch 2'
>>>>>>> feature-2

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)))
