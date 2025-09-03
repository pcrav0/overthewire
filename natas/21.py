import requests
from bs4 import BeautifulSoup

def fetch(params = {}, cookies = {}, experimenter = True):
    response = requests.post(
        'http://natas24.natas.labs.overthewire.org/',
        auth=('natas24', ''),
        params=params,
        cookies=cookies
    )
    return response
