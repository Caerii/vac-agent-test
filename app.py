"""Simple Flask app for testing VAC Agent swarm sandbox."""
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({'status': 'ok', 'message': 'Hello from VAC Agent test app'})

@app.route('/health')
def health():
    return jsonify({'healthy': True})

@app.route('/users')
def users():
    return jsonify([{'id': 1, 'name': 'John Doe'}, {'id': 2, 'name': 'Jane Smith'}])

# TODO: Add more endpoints

if __name__ == '__main__':
    app.run(debug=True, port=5000)
