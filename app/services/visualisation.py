import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

GRAPHS_FOLDER = 'static/graphs'

def generer_graphiques(app):
    from app.models import Patient, Consultation
    
    os.makedirs(GRAPHS_FOLDER, exist_ok=True)
    
    with app.app_context():
        patients = Patient.query.all()
        
        if not patients:
            return
        
        # 1. Répartition par sexe
        sexes = [p.sexe for p in patients]
        labels = list(set(sexes))
        values = [sexes.count(l) for l in labels]
        
        plt.figure(figsize=(6, 4))
        plt.pie(values, labels=labels, autopct='%1.1f%%', colors=['#3498db', '#e74c3c'])
        plt.title('Répartition des patients par sexe')
        plt.savefig(f'{GRAPHS_FOLDER}/sexe.png')
        plt.close()
        
        # 2. Répartition par groupe sanguin
        groupes = [p.groupe_sanguin for p in patients if p.groupe_sanguin]
        labels_g = list(set(groupes))
        values_g = [groupes.count(l) for l in labels_g]
        
        plt.figure(figsize=(6, 4))
        plt.bar(labels_g, values_g, color='#2ecc71')
        plt.title('Répartition par groupe sanguin')
        plt.xlabel('Groupe sanguin')
        plt.ylabel('Nombre de patients')
        plt.savefig(f'{GRAPHS_FOLDER}/groupes_sanguins.png')
        plt.close()