import re


# ---------------- EMAIL VALIDATION ----------------
def validate_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if re.match(pattern, email):
        return True
    return False


# ---------------- PHONE VALIDATION ----------------
def validate_phone(phone):

    # Must be 10 digits, starts with 6-9 (India format)
    pattern = r'^[6-9]\d{9}$'

    if re.match(pattern, phone):
        return True
    return False


# ---------------- NAME VALIDATION ----------------
def validate_name(name):

    # Only alphabets and spaces allowed
    pattern = r'^[A-Za-z ]{2,50}$'

    if re.match(pattern, name):
        return True
    return False


