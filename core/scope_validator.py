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
    
print(is_valid_ip("8.8.8.8"))       # Should be True
print(is_valid_ip("999.1.1.1"))     # Should be False
print(is_valid_ip("hello-world"))   # Should be False