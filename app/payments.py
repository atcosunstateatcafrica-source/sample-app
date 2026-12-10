import logging

log = logging.getLogger(__name__)


def charge(req):
    log.info("charging card %s", req.card_number)          # problem 4
    return {"status": "pending"}


def verify_customer(customer):
    log.info("verifying BVN %s", customer.bvn)              # problem 5


def record_nin_check(nin, status):
    log.warning(f"NIN {nin} check returned {status}")       # problem 6
