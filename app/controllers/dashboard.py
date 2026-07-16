from flask import Blueprint, render_template, current_app
from app.services.analyse import get_statistiques
from app.services.visualisation import generer_graphiques

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def index():
    app = current_app._get_current_object()
    stats = get_statistiques(app)
    generer_graphiques(app)
    return render_template('dashboard/index.html', stats=stats)