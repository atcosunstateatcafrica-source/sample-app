from dataclasses import dataclass


@dataclass
class Card:
    customer_id: str
    card_token: str            # tokenised card number
    last4: str
    # No CVV: it's used once, at the moment of payment, and never stored
