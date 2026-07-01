import os
import pandas as pd
from ultralytics import YOLO
from sqlalchemy import create_engine

# Load model
model = YOLO('yolov8n.pt') 
IMAGE_DIR = 'data/raw/images/TikvahPharma' # Update to your images folder
results_data = []

for img_file in os.listdir(IMAGE_DIR):
    img_path = os.path.join(IMAGE_DIR, img_file)
    results = model(img_path)
    
    # Extract classes detected
    detected_classes = [model.names[int(box.cls)] for box in results[0].boxes]
    confidences = [float(box.conf) for box in results[0].boxes]
    
    # Simple Classification Logic
    has_person = 'person' in detected_classes
    has_bottle = 'bottle' in detected_classes or 'cup' in detected_classes

    message_id = os.path.splitext(img_file)[0]
    
    if has_person and has_bottle: category = 'promotional'
    elif has_bottle: category = 'product_display'
    elif has_person: category = 'lifestyle'
    else: category = 'other'
    
    results_data.append({
        'message_id': message_id,
        'image_filename': img_file,
        'detected_classes': ",".join(detected_classes),
        'avg_confidence': sum(confidences)/len(confidences) if confidences else 0,
        'image_category': category
    })

pd.DataFrame(results_data).to_csv('data/processed/yolo_results.csv', index=False)


# ... after saving the CSV ...
engine = create_engine('postgresql://postgres:1234@localhost:5432/medical_db')
df = pd.read_csv('data/processed/yolo_results.csv')

# Load into the 'raw' schema so dbt can see it
df.to_sql('image_detections', engine, schema='raw', if_exists='replace', index=False)