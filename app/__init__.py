from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    # Enregistrer les blueprints (controllers)
    from app.controllers.patients import patients_bp
    from app.controllers.consultations import consultations_bp
    from app.controllers.api import api_bp
    from app.controllers.medecins import medecins_bp
    from app.controllers.dashboard import dashboard_bp

    
    app.register_blueprint(patients_bp)
    app.register_blueprint(consultations_bp)
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(medecins_bp)
    app.register_blueprint(dashboard_bp)
    
    return app
