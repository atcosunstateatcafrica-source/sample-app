import bcrypt


def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())


def save_password(customer, raw_password):
    customer.password = hash_password(raw_password)
    customer.save()
