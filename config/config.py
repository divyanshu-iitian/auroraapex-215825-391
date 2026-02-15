# config/microservices.py

from flask import request, jsonify
from flask_apispec import docs, marshal_with
from ..database.models import Supplier
from ..utils.helpers import check_supply_chain_regulations

@docs(params={"supplier_id": {"in": "path", "description": "ID of the supplier", "type": "integer"}})
@app.route('/suppliers/<int:supplier_id>', methods=['GET'])
def get_supplier(supplier_id):
    try:
        # Check supply chain regulations before processing
        check_supply_chain_regulations()

        supplier = Supplier.query.get(supplier_id)
        
        if not supplier:
            return jsonify({"message": "Supplier not found"}), 404
        
        return jsonify(supplier.serialize()), 200

    except Exception as e:
        app.logger.error(f"Error fetching supplier: {str(e)}")
        return jsonify({"error": "An error occurred while fetching the supplier"}), 500


@docs(params={"supplier_id": {"in": "path", "description": "ID of the supplier", "type": "integer"}, 
              "data": {"in": "json", "description": "Data to update the supplier", "type": "object"}})
@app.route('/suppliers/<int:supplier_id>', methods=['PUT'])
def update_supplier(supplier_id):
    try:
        # Check supply chain regulations before processing
        check_supply_chain_regulations()

        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400

        supplier = Supplier.query.get(supplier_id)

        if not supplier:
            return jsonify({"message": "Supplier not found"}), 404
        
        for key, value in data.items():
            setattr(supplier, key, value)

        db.session.commit()
        return jsonify(supplier.serialize()), 200

    except Exception as e:
        app.logger.error(f"Error updating supplier: {str(e)}")
        return jsonify({"error": "An error occurred while updating the supplier"}), 500


@docs(params={"data": {"in": "json", "description": "Data for new supplier", "type": "object"}})
@app.route('/suppliers', methods=['POST'])
def create_supplier():
    try:
        # Check supply chain regulations before processing
        check_supply_chain_regulations()

        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400

        new_supplier = Supplier(
            name=data['name'],
            contact_info=data['contact_info'],
            # Add other fields as needed
        )

        db.session.add(new_supplier)
        db.session.commit()
        
        return jsonify(new_supplier.serialize()), 201

    except Exception as e:
        app.logger.error(f"Error creating supplier: {str(e)}")
        return jsonify({"error": "An error occurred while creating the supplier"}), 500


@docs(params={"supplier_id": {"in": "path", "description": "ID of the supplier to delete", "type": "integer"}})
@app.route('/suppliers/<int:supplier_id>', methods=['DELETE'])
def delete_supplier(supplier_id):
    try:
        # Check supply chain regulations before processing
        check_supply_chain_regulations()

        supplier = Supplier.query.get(supplier_id)

        if not supplier:
            return jsonify({"message": "Supplier not found"}), 404
        
        db.session.delete(supplier)
        db.session.commit()
        
        return jsonify({"message": "Supplier deleted successfully"}), 200

    except Exception as e:
        app.logger.error(f"Error deleting supplier: {str(e)}")
        return jsonify({"error": "An error occurred while deleting the supplier"}), 500