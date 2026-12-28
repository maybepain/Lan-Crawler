from flask import Blueprint, redirect, render_template, request, session, url_for
import psutil

interfaces_bp = Blueprint("interfaces", __name__)

@interfaces_bp.route("/interface_page", methods=["GET", "POST"])
def interface_page():
    if request.method == "POST":
        selected_interface = request.form.get("interface")
        if selected_interface not in psutil.net_if_stats():
            return render_template(
                "interface.html",
                interfaces_list=list(psutil.net_if_stats()),
                error="Please select a valid network interface."
            )
        session["interface_name"] = selected_interface
        return redirect(url_for("main.home_page"))

    return render_template("interface.html", interfaces_list=list(psutil.net_if_stats()))

@interfaces_bp.route("/details", methods=["GET", "POST"])
def interface_details():
    if request.method == "POST":
        return redirect(url_for("interfaces.interface_page"))

    interface_name = session.get("interface_name")
    if not interface_name:
        return (
            '<h1>Hello, no interface selected.</h1>'
            '<form method="POST"><button type="submit">Go to interface page</button></form>'
        )

    addresses = psutil.net_if_addrs().get(interface_name)
    if addresses is None:
        return "The selected network interface is no longer available.", 404

    ipv4address = None
    ipv4address_subnet = None
    ipv4address_broadcast = None
    ipv6address = None
    mac_address = None

    for address in addresses:
        if address.family == 2:
            ipv4address = address.address
            ipv4address_subnet = address.netmask
            ipv4address_broadcast = address.broadcast
        elif address.family == 10:
            ipv6address = address.address
        elif address.family == 17:
            mac_address = address.address

    return render_template(
        "interface_details.html",
        ipv4address=ipv4address,
        ipv4address_subnet=ipv4address_subnet,
        ipv4address_broadcast=ipv4address_broadcast,
        ipv6address=ipv6address,
        mac_address=mac_address,
        interface_name=interface_name,
    )
