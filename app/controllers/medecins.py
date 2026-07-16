from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Medecin

medecins_bp = Blueprint('medecins', __name__)

@medecins_bp.route('/medecins')
def liste_medecins():
    medecins = Medecin.query.all()
    return render_template('medecins/liste.html', medecins=medecins)

@medecins_bp.route('/medecins/ajouter', methods=['GET', 'POST'])
def ajouter_medecin():
    if request.method == 'POST':
        medecin = Medecin(
            nom=request.form['nom'],
            prenom=request.form['prenom'],
            specialite=request.form['specialite'],
            numero_ordre=request.form['numero_ordre']
        )
        db.session.add(medecin)
        db.session.commit()
        return redirect(url_for('medecins.liste_medecins'))
    return render_template('medecins/ajouter.html')