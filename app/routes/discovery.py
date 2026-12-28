from flask import Blueprint, current_app, render_template
from app.services.device_scanner import scan_network

discovery_bp = Blueprint("discovery", __name__)

@discovery_bp.route("/discovery")
def discovery():
    ip_devices, vendor_names = scan_network(current_app.config["NETWORK_RANGE"])
    return render_template(
        "discovery.html",
        ip_recieved=ip_devices,
        ip_vendor_name_list=vendor_names,
    )
