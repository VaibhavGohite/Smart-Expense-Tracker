def validate_amount(amount):
    try:
        value = float(amount)

        if value <= 0:
            return False

        return True

    except ValueError:
        return False


def validate_text(text):
    return bool(text.strip())