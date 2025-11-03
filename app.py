from flask import Flask, jsonify, send_from_directory, request
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='static')
CORS(app)

@app.route('/')
def serve_smoke_test():
    """
    Serve the smoke-test HTML page to render the UI preview.
    """
    return send_from_directory(app.static_folder, 'test_index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint returning JSON status.
    """
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    host = os.getenv('CARPOOL_APP_HOST', '0.0.0.0')
    port = int(os.getenv('CARPOOL_APP_PORT', 7182))
    app.run(host=host, port=port)