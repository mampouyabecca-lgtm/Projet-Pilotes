import unittest
from app import create_app, db
from app.models import Patient, Medecin, Consultation
from datetime import date

class TestPatient(unittest.TestCase):
    
    def setUp(self):
        self.app = create_app()
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app.config['TESTING'] = True
        with self.app.app_context():
            db.create_all()
    
    def tearDown(self):
        with self.app.app_context():
            db.drop_all()
    
    def test_creation_patient(self):
        with self.app.app_context():
            patient = Patient(
                nom='Test',
                prenom='Patient',
                date_naissance=date(2015, 1, 1),
                sexe='M'
            )
            db.session.add(patient)
            db.session.commit()
            self.assertEqual(Patient.query.count(), 1)
    
    def test_age_patient(self):
        with self.app.app_context():
            patient = Patient(
                nom='Test',
                prenom='Age',
                date_naissance=date(2015, 1, 1),
                sexe='M'
            )
            db.session.add(patient)
            db.session.commit()
            self.assertGreater(patient.age(), 0)
    
    def test_creation_medecin(self):
        with self.app.app_context():
            medecin = Medecin(
                nom='Martin',
                prenom='Sophie',
                specialite='Pédiatrie générale',
                numero_ordre='11111'
            )
            db.session.add(medecin)
            db.session.commit()
            self.assertEqual(Medecin.query.count(), 1)
    
    def test_nom_patient_obligatoire(self):
        with self.app.app_context():
            patient = Patient(
                prenom='SansNom',
                date_naissance=date(2015, 1, 1),
                sexe='M'
            )
            db.session.add(patient)
            with self.assertRaises(Exception):
                db.session.commit()
    
    def test_repr_patient(self):
        with self.app.app_context():
            patient = Patient(
                nom='Dupont',
                prenom='Lucas',
                date_naissance=date(2015, 1, 1),
                sexe='M'
            )
            self.assertIn('Dupont', str(patient))

if __name__ == '_main_':
    unittest.main()
