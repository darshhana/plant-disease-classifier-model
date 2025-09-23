from flask import Flask, request, jsonify
import os
import base64
import datetime

app = Flask(__name__)
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload():
    data = request.get_json()
    if not data or 'image' not in data or 'prediction' not in data:
        return jsonify({"error": "Invalid payload"}), 400
    
    # Decode and save the image
    image_data = base64.b64decode(data['image'])
    filename = f"{UPLOAD_DIR}/image_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
    with open(filename, 'wb') as f:
        f.write(image_data)
    
    prediction = data['prediction']
    print(f"Received prediction: {prediction}, saved image as {filename}")
    
    return jsonify({"message": "Upload successful"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
