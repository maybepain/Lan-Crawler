import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-secret-key")
    DEBUG = os.environ.get("FLASK_DEBUG", "0") == "1"
    NETWORK_RANGE = os.environ.get("NETWORK_RANGE", "192.168.1.0/24")
    MAX_PACKETS = 100
    SNIFFER_INTERFACE = os.environ.get("SNIFFER_INTERFACE") or None
