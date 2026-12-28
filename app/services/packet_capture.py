import threading
from scapy.all import sniff, IP
from app import socketio

MAX_PACKETS = 100
recent_packets = []
packets_lock = threading.Lock()
_sniffer_lock = threading.Lock()
_sniffer_started = False

def get_recent_packets():
    with packets_lock:
        return list(recent_packets)

def packet_getter(packet):
    if not packet.haslayer(IP):
        return

    ip_layer = packet[IP]
    entry = {
        "source_mac": getattr(packet, "src", None),
        "destination_mac": getattr(packet, "dst", None),
        "source_ip_address": ip_layer.src,
        "destination_ip_address": ip_layer.dst,
        "protocol": ip_layer.proto,
        "version": "ipv4" if ip_layer.version == 4 else "ipv6",
    }

    with packets_lock:
        recent_packets.append(entry)
        if len(recent_packets) > MAX_PACKETS:
            del recent_packets[:-MAX_PACKETS]

    socketio.emit("new_packet", entry)

def sniffer_process(interface=None):
    # Preserve the original IPv4-only capture filter.
    sniff(prn=packet_getter, filter="ip", store=False, iface=interface)

def start_sniffer_once(interface=None):
    global _sniffer_started
    with _sniffer_lock:
        if _sniffer_started:
            return
        _sniffer_started = True

    thread = threading.Thread(
        target=sniffer_process,
        kwargs={"interface": interface},
        daemon=True,
        name="packet-sniffer",
    )
    thread.start()
