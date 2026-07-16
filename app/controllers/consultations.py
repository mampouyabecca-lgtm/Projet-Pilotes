from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Consultation, Patient, Medecin
from datetime import datetime

consultations_bp = Blueprint('consultations', __name__)

@consultations_bp.route('/consultations')
def liste_consultations():
    consultations = Consultation.query.all()
    return render_template('consultations/liste.html', consultations=consultations)

@consultations_bp.route('/consultations/ajouter', methods=['GET', 'POST'])
def ajouter_consultation():
    patients = Patient.query.all()
    medecins = Medecin.query.all()
    if request.method == 'POST':
        consultation = Consultation(
            patient_id=request.form['patient_id'],
            medecin_id=request.form['medecin_id'],
            date_heure=datetime.strptime(request.form['date_heure'], '%Y-%m-%dT%H:%M'),
            duree=int(request.form['duree']),
            motif=request.form['motif'],
            statut='planifiée'
        )
        db.session.add(consultation)
        db.session.commit()
        return redirect(url_for('consultations.liste_consultations'))
    return render_template('consultations/ajouter.html', patients=patients, medecins=medecins)