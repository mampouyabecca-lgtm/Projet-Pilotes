from flask import Blueprint, jsonify
from app.models import Patient, Medecin, Consultation

api_bp = Blueprint('api', __name__)

@api_bp.route('/patients')
def api_patients():
    patients = Patient.query.all()
    return jsonify([{
        'id': p.id,
        'nom': p.nom,
        'prenom': p.prenom,
        'sexe': p.sexe,
        'groupe_sanguin': p.groupe_sanguin
    } for p in patients])

@api_bp.route('/patients/<int:id>')
def api_patient(id):
    patient = Patient.query.get_or_404(id)
    return jsonify({
        'id': patient.id,
        'nom': patient.nom,
        'prenom': patient.prenom,
        'sexe': patient.sexe,
        'groupe_sanguin': patient.groupe_sanguin
    })

@api_bp.route('/medecins')
def api_medecins():
    medecins = Medecin.query.all()
    return jsonify([{
        'id': m.id,
        'nom': m.nom,
        'prenom': m.prenom,
        'specialite': m.specialite
    } for m in medecins])

@api_bp.route('/consultations')
def api_consultations():
    consultations = Consultation.query.all()
    return jsonify([{
        'id': c.id,
        'patient_id': c.patient_id,
        'medecin_id': c.medecin_id,
        'motif': c.motif,
        'statut': c.statut
    } for c in consultations])

@api_bp.route('/stats')
def api_stats():
    return jsonify({
        'total_patients': Patient.query.count(),
        'total_medecins': Medecin.query.count(),
        'total_consultations': Consultation.query.count()
    })
