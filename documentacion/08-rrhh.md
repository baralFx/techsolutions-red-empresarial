# Recursos Humanos y comprobaciones de cierre

El primer commit reservó Fa0/3. Al conectar PC3, show interfaces status indicó Fa0/4 conectado y Fa0/3 libre. Se devolvió Fa0/3 a VLAN 1 y se asignó Fa0/4 a VLAN 40. Tras la convergencia del puerto se renovó DHCP. Esta red solo tiene equipos en MLS, por lo que Fa0/24 sigue transportando 10, 20 y 30.

[Pool y concesión](../evidencias/08-rrhh) · [Pruebas de cierre](../evidencias/final)

| Equipo | Concesión /24 | Destino inter-VLAN |
|---|---|---|
| PC0 | 192.168.10.100 | 192.168.20.101 |
| PC1 | 192.168.20.101 | 192.168.40.100 |
| PC2 | 192.168.30.100 | 192.168.10.100 |
| PC3 | 192.168.40.100 | 192.168.30.100 |

En cada PC se ejecutó ipconfig y ping a los dos servidores por IP y nombre, además del destino indicado. Cada prueba devolvió 4/4. El anuncio de 192.168.40.0/24 en área 0 con Vlan40 pasiva añadió una cuarta ruta O en R1. Al editar etiquetas se desconectó temporalmente el enlace a R1. Una vez restablecido, se observó 2WAY, después FULL y de nuevo las cuatro rutas. R1 alcanzó PC3 con 5/5.
