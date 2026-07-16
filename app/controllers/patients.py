from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Patient
from datetime import datetime

patients_bp = Blueprint('patients', __name__)

@patients_bp.route('/patients')
def liste_patients():
    patients = Patient.query.all()
    return render_template('patients/liste.html', patients=patients)

@patients_bp.route('/patients/ajouter', methods=['GET', 'POST'])
def ajouter_patient():
    if request.method == 'POST':
        patient = Patient(
            nom=request.form['nom'],
            prenom=request.form['prenom'],
            date_naissance=datetime.strptime(request.form['date_naissance'], '%Y-%m-%d'),
            sexe=request.form['sexe'],
            groupe_sanguin=request.form['groupe_sanguin']
        )
        db.session.add(patient)
        db.session.commit()

         # Traitement de la photo si uploadée
        if 'photo' in request.files:
            fichier = request.files['photo']
            if fichier.filename != '':
                from app.services.images import traiter_photo
                nom_photo = traiter_photo(fichier, patient.id)
                if nom_photo:
                    patient.photo = nom_photo
                    db.session.commit()

        return redirect(url_for('patients.liste_patients'))
    return render_template('patients/ajouter.html')