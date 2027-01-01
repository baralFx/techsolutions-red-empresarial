# Fase 3 · Routing inter-VLAN

MLS enruta el tráfico entre las redes de usuarios mediante ip routing. Las [interfaces VLAN](../evidencias/03-routing/MLS-interfaces.png) 10, 20 y 30 aparecen up/up con las puertas 192.168.10.1, 192.168.20.1 y 192.168.30.1. La [tabla de rutas](../evidencias/03-routing/MLS-rutas.png) identifica las tres redes /24 con C porque están conectadas directamente.

Para aislar el enrutamiento del servicio DHCP se utilizaron direcciones temporales. PC0, 192.168.10.50/24, envió dos series de cuatro solicitudes ICMP a PC1, 192.168.20.50. En la primera se perdió la solicitud inicial y llegaron tres respuestas. En la segunda llegaron las cuatro respuestas con TTL 127 y sin pérdidas. La primera espera es compatible con el aprendizaje ARP, aunque no se capturó ARP para verificar la causa.

[Captura de ambas series y de ipconfig en PC0](../evidencias/03-routing/PC-Admin-intervlan.png)
