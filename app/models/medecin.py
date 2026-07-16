from app import db

class Medecin(db.Model):
    __tablename__ = 'medecins'
    
    # Identification
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    specialite = db.Column(db.String(100), nullable=False)
    numero_ordre = db.Column(db.String(50), unique=True)
    disponibilites = db.Column(db.Text)
    
    # Relations
    consultations = db.relationship('Consultation', backref='medecin')
    
    def __repr__(self):
        return f'<Medecin Dr. {self.nom} {self.prenom}>'
