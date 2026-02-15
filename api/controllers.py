# main.py
from flask import Flask
from config.database import initialize_db
from api.routes import api_routes

app = Flask(__name__)

def create_app():
    app.config.from_object('config.app_config')
    initialize_db(app)
    return app

if __name__ == '__main__':
    app = create_app()
    app.register_blueprint(api_routes)
    app.run(debug=True)

# core/services.py
from utils.helpers import get_dataframe

class ReportingService:
    def generate_inventory_report(self, inventory_data):
        """Generate inventory report"""
        df = get_dataframe(inventory_data)
        return df.to_html()

    def generate_demand_forecast_report(self, forecast_data):
        """Generate demand forecast report"""
        df = get_dataframe(forecast_data)
        return df.to_html()

# api/routes.py
from flask import Blueprint, request, jsonify
from core.services import ReportingService

api_routes = Blueprint('api_routes', __name__)
reporting_service = ReportingService()

@api_routes.route('/reports/inventory', methods=['GET'])
def get_inventory_report():
    """Generate and return inventory report"""
    try:
        product_id = request.args.get('product_id')
        inventory_data = get_inventory(product_id)
        report_html = reporting_service.generate_inventory_report(inventory_data)
        return jsonify({'report': report_html})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_routes.route('/reports/demand_forecast', methods=['GET'])
def get_demand_forecast_report():
    """Generate and return demand forecast report"""
    try:
        product_id = request.args.get('product_id')
        forecast_data = get_demand_product(product_id)
        report_html = reporting_service.generate_demand_forecast_report(forecast_data)
        return jsonify({'report': report_html})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# utils/helpers.py
from database.models import Inventory, DemandForecast
import pandas as pd

def get_dataframe(data):
    """Convert data to DataFrame"""
    if not data:
        return pd.DataFrame()
    
    columns = data[0].keys()
    data_list = [tuple(item.values()) for item in data]
    df = pd.DataFrame(data_list, columns=columns)
    return df