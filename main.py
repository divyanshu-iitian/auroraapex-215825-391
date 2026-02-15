# config/microservices.py

"""Configuration for microservices in AuroraApex"""

import os

def load_service_config(service_name, default_host='localhost', default_port=5000):
    """Load service configuration from environment variables."""
    host = os.getenv(f'{service_name.upper()}_SERVICE_HOST', default_host)
    port_str = os.getenv(f'{service_name.upper()}_SERVICE_PORT', str(default_port))
    try:
        port = int(port_str)
    except ValueError:
        raise ValueError(f"Invalid port value for {service_name} service: {port_str}")
    return {'host': host, 'port': port}

microservices = {
    'inventory': load_service_config('inventory'),
    'logistics': load_service_config('logistics', default_port=5001),
    'supplier': load_service_config('supplier', default_port=5002),
}