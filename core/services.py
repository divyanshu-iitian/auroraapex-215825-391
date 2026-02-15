class ServiceError(Exception):
    """Base exception for service errors."""
    pass

class InventoryService:
    """Service class for inventory management."""

    def __init__(self, inventory_repo):
        self.inventory_repo = inventory_repo

    def get_inventory_levels(self, product_id):
        """Get current inventory levels for a product."""
        try:
            return self.inventory_repo.get_inventory_levels(product_id)
        except Exception as e:
            raise ServiceError(f"Failed to get inventory levels: {e}") from e

    def update_inventory(self, product_id, quantity, action):
        """Update inventory levels by adding or removing stock."""
        try:
            if action == 'add':
                self.inventory_repo.increase_stock(product_id, quantity)
            elif action == 'remove':
                self.inventory_repo.decrease_stock(product_id, quantity)
            else:
                raise ValueError("Invalid action")
        except Exception as e:
            raise ServiceError(f"Failed to update inventory: {e}") from e

class DemandService:
    """Service class for demand forecasting and analytics."""

    def __init__(self, demand_repo):
        self.demand_repo = demand_repo

    def predict_demand(self, product_id, time_period):
        """Predict demand for a product over a specified period."""
        try:
            return self.demand_repo.predict_demand(product_id, time_period)
        except Exception as e:
            raise ServiceError(f"Failed to predict demand: {e}") from e

class LogisticsService:
    """Service class for route optimization and logistics management."""

    def __init__(self, logistics_repo):
        self.logistics_repo = logistics_repo

    def optimize_route(self, origin, destination, products):
        """Optimize the route for delivering specified products."""
        try:
            return self.logistics_repo.optimize_route(origin, destination, products)
        except Exception as e:
            raise ServiceError(f"Failed to optimize route: {e}") from e

class SupplierService:
    """Service class for supplier management and performance tracking."""

    def __init__(self, supplier_repo):
        self.supplier_repo = supplier_repo

    def get_supplier_performance(self, supplier_id):
        """Get performance metrics for a supplier."""
        try:
            return self.supplier_repo.get_supplier_performance(supplier_id)
        except Exception as e:
            raise ServiceError(f"Failed to get supplier performance: {e}") from e

    def update_supplier_status(self, supplier_id, status):
        """Update the status of a supplier."""
        try:
            self.supplier_repo.update_supplier_status(supplier_id, status)
        except Exception as e:
            raise ServiceError(f"Failed to update supplier status: {e}") from e