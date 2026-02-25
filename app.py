"""Simple Flask app for testing VAC Agent swarm sandbox."""
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({'status': 'ok', 'message': 'Hello from VAC Agent test app'})

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'version': '1.0.0'})

@app.route('/version')
def version():
    return jsonify({'version': '1.0.0', 'name': 'vac-agent-test'})

# TODO: Add more endpoints

if __name__ == '__main__':
    app.run(debug=True, port=5000)
