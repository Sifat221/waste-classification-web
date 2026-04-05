from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image
import os

from tensorflow.keras.applications.efficientnet import preprocess_input

app = Flask(__name__)

MODEL_PATH = "model/waste_model.keras"

model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False
)

CLASS_NAMES = ['Glass', 'Metal', 'Plastic', 'Polythene', 'Paper']

def prepare_image(img_path):
    img = Image.open(img_path).convert('RGB')
    img = img.resize((224, 224))
    img = np.array(img, dtype=np.float32)
    img = np.expand_dims(img, axis=0)
    img = preprocess_input(img)
    return img

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']
    filepath = os.path.join("static", file.filename)
    
    print(f"\n{'='*60}")
    print(f"[PREDICT] Starting prediction")
    print(f"[PREDICT] Filename: {file.filename}")
    print(f"[PREDICT] Filepath: {filepath}")
    
    # Save file
    file.save(filepath)
    print(f"[PREDICT] File saved. File exists: {os.path.exists(filepath)}")
    print(f"[PREDICT] File size: {os.path.getsize(filepath)} bytes")
    
    # Load and prepare image
    print(f"[PREDICT] Opening image...")
    from PIL import Image as PILImage
    test_img = PILImage.open(filepath)
    print(f"[PREDICT] Image size: {test_img.size}, mode: {test_img.mode}")
    
    img = prepare_image(filepath)
    print(f"[PREDICT] Prepared image shape: {img.shape}, dtype: {img.dtype}")
    print(f"[PREDICT] Image min/max: {img.min():.2f} / {img.max():.2f}")
    
    # Predict
    print(f"[PREDICT] Running model.predict()...")
    preds = model.predict(img, verbose=0)
    
    print(f"[PREDICT] Raw predictions: {preds}")
    print(f"[PREDICT] Predictions shape: {preds.shape}")
    
    # Ensure we only process as many classes as the model outputs
    num_predictions = preds.shape[1]
    print(f"[PREDICT] Number of predictions from model: {num_predictions}")
    print(f"[PREDICT] Number of class names: {len(CLASS_NAMES)}")
    
    for i in range(num_predictions):
        class_name = CLASS_NAMES[i] if i < len(CLASS_NAMES) else f"Unknown_{i}"
        prob = float(preds[0][i] * 100)
        print(f"[PREDICT]   {class_name}: {prob:.2f}%")
    
    idx = np.argmax(preds)
    print(f"[PREDICT] Argmax index: {idx}")
    predicted_class = CLASS_NAMES[idx] if idx < len(CLASS_NAMES) else f"Unknown_{idx}"
    print(f"[PREDICT] Predicted class: {predicted_class}")
    print(f"{'='*60}\n")

    return render_template(
        'result.html',
        predicted_class=predicted_class,
        confidence=round(float(preds[0][idx] * 100), 2),
        image_file=file.filename,
        debug_preds=[f"{CLASS_NAMES[i] if i < len(CLASS_NAMES) else f'Unknown_{i}'}: {preds[0][i]*100:.1f}%" for i in range(preds.shape[1])]
    )

if __name__ == "__main__":
    app.run(debug=True)
