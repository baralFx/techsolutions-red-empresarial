# Segunda ronda de verificación

Se abrió el archivo guardado con las etiquetas y las zonas de color en Packet Tracer 9.0.0. Durante la convergencia se observaron direcciones 0.0.0.0 y el vecino en 2WAY. Sin cambiar la configuración de los PC, los cuatro recibieron la dirección .100 de su subred. Ventas había obtenido .101 al corregir la incidencia anterior.

[Topología](check-topologia.png) · [VLAN y trunk](check-vlans.png) · [SVI](check-svi.png) · [MLS](check-ospf.png) · [R1](check-R1.png)

| Cliente | IP | Por IP a DNS y DHCP | Por nombre | Entre VLAN |
|---|---|---|---|---|
| [PC0](PC0.txt) | [192.168.10.100](check-ip0.png) | [7/8](check-servidores0.png) | [8/8](check-dns0.png) | [4/4 a Ventas](check-inter0.png) |
| [PC1](PC1.txt) | [192.168.20.100](check-ip1.png) | [8/8](check-servidores1.png) | [8/8](check-dns1.png) | [4/4 a RR. HH.](check-inter1.png) |
| [PC2](PC2.txt) | [192.168.30.100](check-ip2.png) | [8/8](check-servidores2.png) | [8/8](check-dns2.png) | [4/4 a Administración](check-inter2.png) |
| [PC3](PC3.txt) | [192.168.40.100](check-ip3.png) | [8/8](check-servidores3.png) | [8/8](check-dns3.png) | [4/4 a Servicios](check-inter3.png) |

Resultado de la ronda completa de 20 ping, 79 respuestas de 80. La primera petición de PC0 a 192.168.30.10 expiró. La [repetición independiente](check-repeticion.png) devolvió 4/4. Las transcripciones terminan antes de esa repetición. Para reproducir las pruebas, ejecutar ipconfig en cada PC y adaptar las IP de destino a sus concesiones vigentes.
