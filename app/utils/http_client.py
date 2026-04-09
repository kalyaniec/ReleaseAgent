import requests

def get(url, auth=None, verify=True):
    r = requests.get(url, auth=auth, verify=verify)
    r.raise_for_status()
    return r.json()

def post(url, data=None, json=None):
    r = requests.post(url, data=data, json=json)
    r.raise_for_status()
    return r.json()