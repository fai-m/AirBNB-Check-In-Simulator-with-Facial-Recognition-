#Random alphanumerical string generator for the booking reference
_seed = hash("booking_seed" + str(id(object()))) & 0x7fffffff

def _lcg():
    global _seed
    _seed = (1103515245 * _seed + 12345) % (2**31)
    return _seed

def generate_booking_reference():
    # Manually defining the set of characters
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    ref = ""
    for _ in range(5):
        index = _lcg() % len(chars)
        ref += chars[index]
    return ref
