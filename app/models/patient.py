from datetime import date

from app import db
class Patient(db.Model):
    __tablename__ = 'patients'
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    date_naissance = db.Column(db.Date, nullable=False)
    sexe = db.Column(db.String(10), nullable=False)
    numero_ss = db.Column(db.String(10), unique=True, nullable=True)

    #Information medicales
    groupe_sanguin = db.Column(db.String(5), nullable=True)
    allergies = db.Column(db.Text, nullable=True)
    antécédents_medicaux = db.Column(db.Text, nullable=True)
    traitements_en_cours = db.Column(db.Text, nullable=True)

    #Information familiales
    contacts =db.relationship('ContactUrgence', backref='patient')
    consultations = db.relationship('Consultation', backref='patient')

    #contraintes metier
    def age(self):
        aujourd_hui = date.today()
        return aujourd_hui.year - self.date_naissance.year
    
    def __repr__(self):
        return f'<Patient {self.nom} {self.prenom}>'
    
    photo = db.Column(db.String(200), nullable=True)
