from flask import Flask, send_from_directory, jsonify
import os
import sys
from pathlib import Path

app = Flask(__name__)

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

@app.route('/')
def index():
    return send_from_directory(Path(__file__).resolve().parent, 'test_index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    host = os.getenv('PREVIEW_SERVER_HOST', '127.0.0.1')
    port = os.getenv('PREVIEW_SERVER_PORT', os.getenv('PORT', 0))

    if isinstance(port, str) and port.isdigit():
        port = int(port)

    app.run(host=host, port=port, debug=False)