"""Basic IPv4 subnet membership check."""
import ipaddress

def same_subnet(ip1, prefix1, ip2, prefix2):
    # TODO 1: Create IPv4 network objects for both addresses using
    # strict=False, then return True only when both addresses belong
    # to the same network. Do not compare only the first three octets.
    net1 = ipaddress.ip_network(f"{ip1}/{prefix1}", strict=False)
    net2 = ipaddress.ip_network(f"{ip2}/{prefix2}", strict=False)
    return net1 == net2

tests = [("192.168.10.25", 24, "192.168.10.50", 24),
         ("192.168.10.25", 24, "192.168.20.50", 24),
         ("10.1.4.8", 16, "10.1.9.2", 16)]
for a, p, b, q in tests:
    print(f"{a}/{p} and {b}/{q} -> {same_subnet(a,p,b,q)}")
