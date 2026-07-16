from app import db

class ContactUrgence(db.Model):
    _tablename_ = 'contacts_urgence'
    
    # Identification
    id = db.Column(db.Integer, primary_key=True)
    
    # Lien avec le patient
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    
    # Informations du contact
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    relation = db.Column(db.String(50))  # parent, tuteur...
    telephone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100))
    adresse = db.Column(db.Text)
    
    def _repr_(self):
        return f'<Contact {self.nom} {self.prenom}>'