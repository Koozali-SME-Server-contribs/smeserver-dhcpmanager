function Wol_confirm(event,msg,current){
	const getMAC = /.*MAC\=(.*)\&name.*/;
	var MAC = current.href.match(getMAC)[1];
	if (confirm(msg+": MAC: "+MAC)) 
	{ return true;}
	else {event.preventDefault();return false;}
}

function Winpop_confirm(event,msg,current){
	const getIP = /.*ip\=(.*)/;
	var IP = ": IP: "+current.href.match(getIP)[1];
	msg = msg.replace("$",IP);
	var retVal = prompt(msg); 
	if (retVal) {
		//Write it away in a hidden field
		$hidden = document.getElementById("hiddenMsg");
		$hidden.value = retVal;
		return true;
	} else {event.preventDefault();return false;}
}

function Remove_lease_confirm(event,msg,current){
	const getIP = /.*ip\=(.*)/;
	var IP = current.href.match(getIP)[1];
	if (confirm(msg+" IP: "+IP))
	{ return true;}
	else {event.preventDefault();return false;}
}