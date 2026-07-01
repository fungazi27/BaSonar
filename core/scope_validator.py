import ipaddress

def is_valid_ip(ip_string):
    """
    Checks if a string is a properly formatted IPv4 address
    """
    try:
        # ipaddress.ipaddress() will parse the string.
        # If it's valid, it succeeds.
        ipaddress.ip_address(ip_string)
        return True
    except ValueError:
        # Throws an error if it's a bad format
        return False
    
def is_in_scope(target_ip, allowed_network):
    """
    Compares a target IP against an allowed network range (CIDR Notation).
    Returns True if allowed , False if out of scope.
    """
    # 1. First, make sure target IP itself is valid syntax.
    if not is_valid_ip(target_ip):
        return False
    
    try:
        # 2. Convert strings into official IP objects that Python understands
        ip_obj = ipaddress.ip_address(target_ip)
        network_obj = ipaddress.ip_network(allowed_network, strict=False)

        # 3. Use Python's built-in 'in' operator to see if the IP belongs to the network
        return ip_obj in network_obj
    
    except ValueError:
        # If the allowed_network string itself is badly formatted
        print(f"[!] Error: Allowed scope syntax '{allowed_network}' is invalid.")
        return False
    
# Quick test lines:
my_lab_scope = "192.168.1.0/24"

print(is_in_scope("192.168.1.50", my_lab_scope))  # True (In our lab!)
print(is_in_scope("8.8.8.8", my_lab_scope))