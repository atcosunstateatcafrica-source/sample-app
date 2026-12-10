import logging

from .security import mask_identifier, mask_pan

log = logging.getLogger(__name__)


def charge(req):
    log.info("charging card %s", mask_pan(req.card_number))
    return {"status": "pending"}


def verify_customer(customer):
    log.info("verifying BVN %s", mask_identifier(customer.bvn))


def record_nin_check(nin, status):
    log.warning("NIN ending %s returned %s", nin[-4:], status)


def lookup_customer(customer):
    log.info("looking up BVN %s", customer.bvn)              # must fix: raw BVN in the logs
