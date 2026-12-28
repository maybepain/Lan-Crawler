from app import create_app, socketio
from app.services.packet_capture import start_sniffer_once
import os

app = create_app()

if __name__ == "__main__":
    # Prevent the Werkzeug reloader from starting a duplicate capture thread.
    if not app.debug or os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        start_sniffer_once(interface=app.config["SNIFFER_INTERFACE"])
    socketio.run(app, debug=app.config["DEBUG"], use_reloader=app.config["DEBUG"])
