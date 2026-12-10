from dataclasses import dataclass


@dataclass
class Card:
    customer_id: str
    card_token: str            # tokenised card number
    last4: str
    cvv: str                   # must fix: the CVV must never be stored
