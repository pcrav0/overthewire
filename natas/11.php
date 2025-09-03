<?php

function xor_($in, $key) {
	$text = $in;
	$outText = '';
	for ($i = 0; $i < strlen($text); $i++) {
		$outText .= $text[$i] ^ $key[$i % strlen($key)];
	}

	return $outText;
}


$a = base64_decode('HmYkBwozJw4WNyAAFyB1VUcqOE1JZjUIBis7ABdmbU1GdGdfVXRnTRg=');
$b = json_encode(array( "showpassword"=>"no", "bgcolor"=>"#ffffff"));
$c = xor_($a, $b); // key
// A CHAVE REPETE, ELA E PERIODICA, USE APENAS A PARTE QUE N REPETE
$c = "eDWo";

#echo $c."\n";
/*exit(1);*/

#echo "-------\n";
#echo $b."\n";
#echo "-------\n";
#echo base64_encode($a)."\n";
#echo "-------\n";

$out = xor_($a, $c);
#echo "b = ".$out."\n";

$out = xor_($b, $c);
#echo "a = ".base64_encode($out)."\n";

$b_mod = json_encode(array( "showpassword"=>"yes", "bgcolor"=>"#ffffff"));
$a_mod = xor_($b_mod, $c);
$a_mod_b64 = base64_encode($a_mod);
echo "a with 'yes' = ".base64_encode($a_mod)."\n";

#echo xor_($a_mod, $c)."\n";

#echo "GET / HTTP/1.1\r\n";
#echo "Host: natas11.natas.labs.overthewire.org\r\n";
#echo "Authorization: Basic bmF0YXMxMTpVSmRxa0sxcFR1NlZMdDlVSFdBZ1JaejZzVlVaM2xFaw==\r\r"; # user and password
#echo "User-Agent: netcat :p\r\n";
#echo "Accept: */*\r\n";
#echo "Cookie: data=$a_mod_b64%3D\r\n";
#echo "\r\n";
