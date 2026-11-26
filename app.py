from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from analyzer import analyze_student, analyze_company_gap
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    result = analyze_student(data)
    return jsonify(result)

@app.route('/analyze-company', methods=['POST'])
def analyze_company():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    result = analyze_company_gap(data)
    return jsonify(result)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "message": "SkillMap AI is running"})

if __name__ == '__main__':
    print("\n[*] SkillMap AI -- Starting server...")
    print("[*] Open your browser at: http://127.0.0.1:5000")
    print("-" * 45)
    app.run(debug=False, port=5000, host='0.0.0.0')
