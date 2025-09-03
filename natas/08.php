<?php

$encodedSecret = "3d3d516343746d4d6d6c315669563362";

function decodeSecret($pass) {
	return base64_decode(strrev(hex2bin($pass)));
}

echo decodeSecret($encodedSecret)."\n";
