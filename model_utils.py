# model_utils.py
import os
import cv2
import uuid
import pandas as pd
from datetime import datetime
from ultralytics import YOLO

# Charger le modèle YOLOv8 pré-entraîné
model = YOLO("yolov8n.pt")  # léger et rapide

# Créer dossier data
os.makedirs("data/images", exist_ok=True)
log_file = "data/logs.csv"

# Initialisation du fichier logs si nécessaire
if not os.path.exists(log_file):
    df = pd.DataFrame(columns=[
        "id", "timestamp", "num_people", "feedback", "correct_num_people", "image_path"
    ])
    df.to_csv(log_file, index=False)

def detect_people(image_path: str):
    """Détection des personnes et enregistrement de l’image annotée"""
    results = model(image_path)[0]
    boxes = results.boxes.xyxy.cpu().numpy()
    classes = results.boxes.cls.cpu().numpy()

    # Filtrer uniquement la classe "person" (0 dans COCO)
    person_boxes = [box for box, cls in zip(boxes, classes) if int(cls) == 0]

    img = cv2.imread(image_path)
    for i, box in enumerate(person_boxes):
        x1, y1, x2, y2 = map(int, box)
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, f"ID {i+1}", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    output_name = f"data/images/{uuid.uuid4()}.jpg"
    cv2.imwrite(output_name, img)

    num_people = len(person_boxes)
    log_id = log_detection(num_people, output_name)

    return output_name, num_people, log_id

def log_detection(num_people, image_path):
    log_id = str(uuid.uuid4())
    df = pd.read_csv(log_file)
    new_entry = {
        "id": log_id,
        "timestamp": datetime.now().isoformat(),
        "num_people": num_people,
        "feedback": "",
        "correct_num_people": "",
        "image_path": image_path
    }
    df = pd.concat([df, pd.DataFrame([new_entry])], ignore_index=True)
    df.to_csv(log_file, index=False)
    return log_id

def update_feedback(log_id, feedback, correct_num_people=None):
    df = pd.read_csv(log_file)
    if log_id in df["id"].values:
        df.loc[df["id"] == log_id, "feedback"] = feedback
        if feedback == "incorrect" and correct_num_people is not None:
            df.loc[df["id"] == log_id, "correct_num_people"] = correct_num_people
        df.to_csv(log_file, index=False)
