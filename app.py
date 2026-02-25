"""Simple Flask app for testing VAC Agent swarm sandbox."""
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({'status': 'ok', 'message': 'Hello from VAC Agent test app'})

@app.route('/health')
def health():
    return "OK"

@app.route('/api/info')
def api_info():
    return {
        "app": "vac-agent-test",
        "status": "running",
        "endpoints": ["/health", "/version", "/users", "/api/info"]
}

@app.route('/health')
def health():
    return jsonify({'healthy': True})

# TODO: Add more endpoints

if __name__ == '__main__':
    app.run(debug=True, port=5000)
