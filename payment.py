import re
def validate_upi_format(upi_id):
    if not upi_id:
        return False
    
    # A common regex pattern for UPI IDs
    upi_pattern = r"^[0-9A-Za-z.\-_]+@[A-Za-z0-9.\-_]+$"
    
    if re.match(upi_pattern, upi_id):
        return True
    else:
        return False

''''# Example Usage:
print(f"Is 'shubham@okaxis' valid? {validate_upi_format('shubham@okaxis')}")
print(f"Is 'user@123' valid? {validate_upi_format('user@123')}")
print(f"Is 'abc!@upi' valid? {validate_upi_format('abc!@upi')}") # Invalid character '!'
'''
def luhn_check(card_number):
    # Remove any non-digit characters (like spaces or hyphens)
    card_number = card_number.replace('-', '').replace(' ', '')

    # Check if the input is only digits and meets length requirements (usually 15-16 digits)
    if not card_number.isdigit() or not (13 <= len(card_number) <= 16):
        return False

    digits = [int(c) for c in card_number]
    checksum = digits.pop() # Extract the check digit
    digits.reverse() # Reverse the remaining digits for processing

    doubled = []
    for i, d in enumerate(digits):
        if i % 2 == 0:
            doubled_digit = d * 2
            if doubled_digit > 9:
                doubled_digit = doubled_digit - 9 # Equivalent to adding the digits
            doubled.append(doubled_digit)
        else:
            doubled.append(d)

    total = sum(doubled) + checksum
    return total % 10 == 0