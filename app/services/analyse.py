import pandas as pd
from app.models import Patient, Consultation, Medecin
from datetime import date

def get_statistiques(app):
    with app.app_context():
        # Récupère les données
        patients = Patient.query.all()
        consultations = Consultation.query.all()
        
        # Statistiques de base
        stats = {
            'total_patients': len(patients),
            'total_consultations': len(consultations),
            'total_medecins': Medecin.query.count()
        }
        
        # Répartition par sexe
        if patients:
            df_patients = pd.DataFrame([{
                'sexe': p.sexe,
                'groupe_sanguin': p.groupe_sanguin
            } for p in patients])
            
            stats['repartition_sexe'] = df_patients['sexe'].value_counts().to_dict()
            stats['repartition_groupe_sanguin'] = df_patients['groupe_sanguin'].value_counts().to_dict()
        else:
            stats['repartition_sexe'] = {}
            stats['repartition_groupe_sanguin'] = {}
        
        return stats