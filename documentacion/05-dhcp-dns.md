# DHCP, relay y DNS

Los tres clientes recibieron .100 en su red /24 con gateway .1 y DNS 192.168.30.10. MLS reenvía las solicitudes de VLAN 10 y 20 mediante ip helper-address 192.168.30.20. El servidor recibe directamente la difusión de la VLAN 30.

PC2 mostró DHCP request failed con serverPool en la misma red y cero usuarios. Al mover ese pool a 192.168.250.0 sin concesiones y renovar, PC2 recibió 192.168.30.100. Se conservan ambas capturas. No se precisa un cuarto pool operativo para esta fase.

Desde PC0, PC1 y PC2 se resolvieron empresa.local y dhcp.local y se recibieron cuatro respuestas de cuatro en cada serie. [Capturas de los servicios y clientes](../evidencias/05-dhcp-dns/).
