from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
import os
import base64
from datetime import datetime
from skimage.metrics import structural_similarity as ssim

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
COMPARISON_FOLDER = 'static/comparisons'

# Ensure folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(COMPARISON_FOLDER, exist_ok=True)

# Function to compare signatures
def compare_signatures(img1_path, img2_path):
    img1 = cv2.imread(img1_path, cv2.IMREAD_GRAYSCALE)
    img2 = cv2.imread(img2_path, cv2.IMREAD_GRAYSCALE)
    
    if img1 is None or img2 is None:
        return 0

    img1 = cv2.resize(img1, (300, 300))
    img2 = cv2.resize(img2, (300, 300))

    similarity = ssim(img1, img2) * 100
    return round(similarity, 2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file1 = request.files.get('signature1')
    file2 = request.files.get('signature2')

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    file1_path = os.path.join(UPLOAD_FOLDER, f'signature1_{timestamp}.png')
    file2_path = os.path.join(UPLOAD_FOLDER, f'signature2_{timestamp}.png')
    
    if file1:
        file1.save(file1_path)
    if file2:
        file2.save(file2_path)
    
    similarity = compare_signatures(file1_path, file2_path)

    # Save comparison result
    result_path = os.path.join(COMPARISON_FOLDER, f'comparison_{timestamp}.txt')
    with open(result_path, 'w') as f:
        f.write(f'Comparison at {timestamp}\nSimilarity: {similarity}%\n')

    return jsonify({'similarity': similarity, 'comparison_file': result_path})

@app.route('/save_canvas', methods=['POST'])
def save_canvas():
    data = request.json['image']
    sign_number = request.json['sign_number']

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    save_path = os.path.join(UPLOAD_FOLDER, f'signature{sign_number}_{timestamp}.png')

    img_data = base64.b64decode(data.split(',')[1])
    with open(save_path, 'wb') as f:
        f.write(img_data)

    return jsonify({'message': f'Signature {sign_number} saved successfully', 'path': save_path})

@app.route('/compare', methods=['POST'])
def compare():
    latest_files = sorted(os.listdir(UPLOAD_FOLDER), reverse=True)
    if len(latest_files) < 2:
        return jsonify({'error': 'Please provide two valid signatures'})

    path1 = os.path.join(UPLOAD_FOLDER, latest_files[0])  # Latest file 1
    path2 = os.path.join(UPLOAD_FOLDER, latest_files[1])  # Latest file 2

    similarity = compare_signatures(path1, path2)

    # Save the comparison result with timestamp
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    comparison_image1 = os.path.join(COMPARISON_FOLDER, f'signature1_{timestamp}.png')
    comparison_image2 = os.path.join(COMPARISON_FOLDER, f'signature2_{timestamp}.png')

    cv2.imwrite(comparison_image1, cv2.imread(path1))
    cv2.imwrite(comparison_image2, cv2.imread(path2))

    log_path = os.path.join(COMPARISON_FOLDER, 'comparison_log.txt')
    with open(log_path, 'a') as log_file:
        log_file.write(f'{timestamp} - Similarity: {similarity}%\n')

    return jsonify({
        'message': f'Signatures match ({similarity}% similarity)' if similarity >= 80 else 'Signatures NOT matched, please re-try',
        'similarity': similarity,
        'image1': comparison_image1,
        'image2': comparison_image2
    })

@app.route('/compare_drawn', methods=['POST'])
def compare_drawn():
    # Fetch the latest drawn signatures
    drawn_files = sorted([f for f in os.listdir(UPLOAD_FOLDER) if 'signature' in f], reverse=True)
    
    if len(drawn_files) < 2:
        return jsonify({'error': 'Please draw both signatures before comparing'})

    path1 = os.path.join(UPLOAD_FOLDER, drawn_files[0])  # Latest drawn signature 1
    path2 = os.path.join(UPLOAD_FOLDER, drawn_files[1])  # Latest drawn signature 2

    similarity = compare_signatures(path1, path2)

    # Save drawn comparison results
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    comparison_image1 = os.path.join(COMPARISON_FOLDER, f'drawn_signature1_{timestamp}.png')
    comparison_image2 = os.path.join(COMPARISON_FOLDER, f'drawn_signature2_{timestamp}.png')

    cv2.imwrite(comparison_image1, cv2.imread(path1))
    cv2.imwrite(comparison_image2, cv2.imread(path2))

    log_path = os.path.join(COMPARISON_FOLDER, 'comparison_log.txt')
    with open(log_path, 'a') as log_file:
        log_file.write(f'{timestamp} - Drawn Similarity: {similarity}%\n')

    return jsonify({
        'message': f'Drawn signatures match ({similarity}% similarity)' if similarity >= 80 else 'Drawn signatures NOT matched, please re-try',
        'similarity': similarity,
        'image1': comparison_image1,
        'image2': comparison_image2
    })

if __name__ == '__main__':
    app.run(debug=True)
