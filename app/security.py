def mask_pan(card_number: str) -> str:
    """Card number with all but the last 4 digits hidden."""
    digits = "".join(c for c in str(card_number) if c.isdigit())
    return "*" * max(len(digits) - 4, 0) + digits[-4:]


def mask_identifier(value: str) -> str:
    """BVN, NIN or TIN with all but the last 4 characters hidden."""
    text = str(value)
    return "*" * max(len(text) - 4, 0) + text[-4:]
