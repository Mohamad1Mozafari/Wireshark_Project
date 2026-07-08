part1:
###
port.tcp == 80 (http packets )
this is HTTP packets 

![alt text](image.png)

get packet for client send to server to load html scource file
![alt text](image-1.png)

inside packet 
![alt text](image-2.png)
and this is answer from server 200 ok packet 

![alt text](image-3.png)

part2.1:
###
this is GET packet first one 



part2:
###
Layer7-> Application
http _ user-agent 
![alt text](image-4.png)
this is applicatoin layer 


![alt text](image-5.png)

Host
HTTP Protocol Version
User-Agent Header
neverssl.com\r\n
HTTP/1.1
curl/8.5.0\r\n

part3:
###
Layer4-> Transport
source & destination port & protocol type 
![alt text](image-6.png)

sorce port and distionatoin port 
![alt text](image-7.png)


part4:
###
Layer3-> Network
source _ destination IP
![alt text](image-8.png)

and this is source _ destination IP
![alt text](image-9.png)




