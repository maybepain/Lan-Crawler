from mac_vendor_lookup import MacLookup

def lookup_vendor(mac_address):
    try:
        return MacLookup().lookup(mac_address)
    except Exception:
        return "unknown vendor"
