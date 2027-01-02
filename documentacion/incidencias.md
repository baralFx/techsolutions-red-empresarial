# Incidencia de Ventas

En la base funcional e18235b, PC1 tenía 192.168.20.100. En 144380f se retiró deliberadamente ip helper-address 192.168.30.20 de Vlan20 y se guardó 06-fallo.pkt. Al alternar Static y DHCP para forzar otra solicitud apareció DHCP request failed. El cliente quedó sin dirección IPv4.

show ip interface brief confirmó que Vlan20 continuaba up/up. git log --oneline y [git diff HEAD~1 HEAD](../evidencias/06-incidencia/diff.txt) en el commit del fallo aislaron la línea eliminada. La difusión DHCP no podía alcanzar la VLAN 30.

En 49ff363 se restauró el relay. Tras renovar, PC1 recibió 192.168.20.101/24, puerta 192.168.20.1 y DNS 192.168.30.10. El ping a empresa.local resolvió 192.168.30.10 y obtuvo 4 de 4 respuestas. [Capturas antes, durante y después](../evidencias/06-incidencia/). Reabrir 06-reparada.pkt para continuar.
