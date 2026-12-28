from flask import Blueprint, render_template
from flask_socketio import emit
from app import socketio
from app.services.packet_capture import get_recent_packets

packet_sniffer_bp = Blueprint("packet_sniffer", __name__)

@packet_sniffer_bp.route("/packet_sniffer")
def packet_sniffer_page():
    return render_template("packet_sniffer.html")

@socketio.on("connect")
def handle_connect():
    emit("sniff_list", get_recent_packets())
