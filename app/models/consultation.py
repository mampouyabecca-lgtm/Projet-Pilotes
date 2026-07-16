from app import db
from datetime import datetime

class Consultation(db.Model):
    _tablename_ = 'consultations'
    
    # Identification
    id = db.Column(db.Integer, primary_key=True)
    
    # Clés étrangères (liens avec Patient et Médecin)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    medecin_id = db.Column(db.Integer, db.ForeignKey('medecins.id'), nullable=False)
    
    # Planification
    date_heure = db.Column(db.DateTime, nullable=False)
    duree = db.Column(db.Integer, nullable=False)  # 15, 30 ou 60 minutes
    motif = db.Column(db.String(200), nullable=False)
    statut = db.Column(db.String(20), default='planifiée')
    
    # Suivi médical
    symptomes = db.Column(db.Text)
    poids = db.Column(db.Float)
    taille = db.Column(db.Float)
    diagnostic = db.Column(db.Text)
    notes = db.Column(db.Text)
    
    # Date de création
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def _repr_(self):
        return f'<Consultation {self.id} - {self.date_heure}>'