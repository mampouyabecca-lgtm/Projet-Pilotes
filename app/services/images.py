import cv2
import os
import numpy as np

UPLOAD_FOLDER = 'static/uploads'

def traiter_photo(fichier, patient_id):
    """
    Traite la photo d'un patient :
    - Détecte le visage
    - Redimensionne l'image
    - Améliore le contraste
    - Sauvegarde
    """
    # Crée le dossier si inexistant
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # Lit l'image
    img_array = np.frombuffer(fichier.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    
    if img is None:
        return None
    
    # Redimensionne à 300x300
    img = cv2.resize(img, (300, 300))
    
    # Améliore le contraste
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    l = clahe.apply(l)
    lab = cv2.merge((l, a, b))
    img = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    
    # Détection du visage
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    
    # Dessine un rectangle autour du visage
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
      # Sauvegarde
    nom_fichier = f'patient_{patient_id}.jpg'
    chemin = os.path.join(UPLOAD_FOLDER, nom_fichier)
    cv2.imwrite(chemin, img)
    
    return nom_fichier