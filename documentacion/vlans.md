# Fase 2 · VLAN y enlace troncal

Modelos utilizados: 3560-24PS para MLS y 2960-24TT para SW1. Aplicar los bloques de configuraciones/ desde el modo EXEC de usuario. Si el equipo ya muestra el indicador #, omitir enable.

| Equipo | Puerto | Uso | VLAN |
|---|---|---|---|
| MLS | Fa0/1 | PC-Admin | 10 |
| MLS | Fa0/2 | PC-Ventas | 20 |
| SW1 | Fa0/1 | DHCP | 30 |
| SW1 | Fa0/2 | DNS | 30 |
| SW1 | Fa0/3 | PC-SRV | 30 |
| Ambos | Fa0/24 | Trunk 802.1Q | 10, 20, 30 |

El trunk limita el tráfico a las tres VLAN de la fase. SW1 utiliza 802.1Q de forma fija. En MLS se selecciona la encapsulación antes de activar el modo trunk.

## Comprobación reproducible

Ejecutar `python pruebas/test_vlans.py` desde la raíz. Comprueba los bloques de texto de ambos equipos. No evalúa el estado de los enlaces ni la aceptación de los comandos por IOS.

## Resultados en Packet Tracer 9.0.0

En [MLS](../evidencias/02-vlans/MLS.png), show vlan brief muestra Fa0/1 en ADMIN y Fa0/2 en VENTAS. En [SW1](../evidencias/02-vlans/SW1.png), Fa0/1, Fa0/2 y Fa0/3 aparecen en SERVICIOS. Las dos capturas incluyen show interfaces trunk. Fa0/24 funciona con 802.1Q, VLAN nativa 1 y lista permitida, activa y en forwarding 10,20,30.

Al activar primero el trunk del MLS, SW1 detectó una BPDU etiquetada en un puerto todavía de acceso y bloqueó temporalmente la VLAN 1 por inconsistencia de tipo de puerto. Tras configurar el extremo de SW1 y dejar converger STP se verificó el reenvío de las tres VLAN previstas.

Ambos equipos confirmaron write memory con [OK]. La [simulación de la fase 2](../packet-tracer/02-vlans.pkt) conserva el router apagado administrativamente en G0/0 hasta la fase de capa 3. Los nombres de consola son MLS y SW1. El lienzo conserva las etiquetas de fábrica.
