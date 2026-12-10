import requests

BVN_URL = "https://bvn.example.com/verify"


def check_bvn(bvn):
    return requests.post(BVN_URL, json={"bvn": bvn}, verify=False)   # problem 13
