import hashlib


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()       # problem 9


def save_password(customer, raw_password):
    customer.password = raw_password                         # problem 10
    customer.save()
