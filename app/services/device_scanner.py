from scapy.all import arping
from app.utils.mac_lookup import lookup_vendor

def scan_network(network_range):
    answered, _unanswered = arping(network_range, verbose=False)
    ip_devices = {}
    vendor_names = {}

    for _sent, received in answered:
        ip_address = received.psrc
        mac_address = received.hwsrc
        ip_devices[ip_address] = mac_address
        vendor_names[ip_address] = lookup_vendor(mac_address)

    return ip_devices, vendor_names
