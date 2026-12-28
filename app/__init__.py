from flask import Flask
from flask_socketio import SocketIO

socketio = SocketIO(async_mode="threading")

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")
    socketio.init_app(app)

    from app.routes.main import main_bp
    from app.routes.interfaces import interfaces_bp
    from app.routes.discovery import discovery_bp
    from app.routes.packet_sniffer import packet_sniffer_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(interfaces_bp)
    app.register_blueprint(discovery_bp)
    app.register_blueprint(packet_sniffer_bp)
    return app
