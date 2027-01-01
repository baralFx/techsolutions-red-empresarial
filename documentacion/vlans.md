# Fase 2 · VLAN y enlace troncal

Modelos previstos: 3560-24PS para MLS y 2960-24TT para SW1. Aplicar los bloques de configuraciones/ desde el modo EXEC de usuario. Si el equipo ya muestra el indicador #, omitir enable.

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

## Pendiente en el simulador

1. Ejecutar `show vlan brief` en ambos switches. Verificar los nombres y los cinco puertos de acceso. Fa0/24 en trunk no debe figurar como acceso.
2. Ejecutar `show interfaces trunk` en ambos extremos. Revisar Fa0/24, estado trunking, encapsulación 802.1Q, VLAN permitidas y activas y lista en forwarding tras converger STP.
3. Guardar cuatro capturas legibles en evidencias/02-vlans/ y cotejar las copias IOS con la configuración en ejecución antes de fusionar.
