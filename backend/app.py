from flask import Flask, request, jsonify
from flask_cors import CORS
from claude_service import generate_flashcards

app = Flask(__name__)
CORS(app)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "running"})

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    text = data.get('text', '')
    if not text:
        return jsonify({"error": "No text provided"}), 400
    result = generate_flashcards(text)
    return jsonify({"flashcards": result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
