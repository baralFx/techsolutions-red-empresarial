# TechSolutions · Red empresarial

[Descargar la simulación de entrega](packet-tracer/TechSolutions_MorenoHolgado_Diego.pkt) · [Pruebas finales](evidencias/final) · [Historial de PR](https://github.com/baralFx/techsolutions-red-empresarial/pulls?q=is%3Apr+is%3Amerged)

Abrir en Cisco Packet Tracer 9.0.0 y esperar a que converjan STP y OSPF. Tras abrir el archivo, esperar a que los cuatro clientes tengan IPv4 antes de probar los nombres. [Verificación tras la reapertura](evidencias/reapertura/README.md).

![Topología final](evidencias/reapertura/check-topologia.png)

## Reconstrucción por fases

1. [Estructura y commit inicial](evidencias/07-git/GitInicio.png), [cableado](documentacion/topologia.md) y [direccionamiento](documentacion/direccionamiento.md).
2. [VLAN y trunk](documentacion/vlans.md) en MLS y SW1.
3. [Routing inter-VLAN](documentacion/inter-vlan.md) con tres SVI iniciales.
4. [OSPF](documentacion/04-ospf.md) entre MLS y R1 en área 0.
5. [DHCP y DNS](documentacion/05-dhcp-dns.md) con [pools](servidores/DHCP.md) y [registros A](servidores/DNS.md).
6. [Fallo deliberado y reparación de Ventas](documentacion/incidencias.md). La versión 06-fallo.pkt conserva la avería.
7. [Conflicto, merge y rebase](documentacion/git.md), [terminal original](evidencias/07-git/ConflictoOriginal.png), [resolución](evidencias/07-git/GitConflicto.png) y [grafos](evidencias/07-git/GitRebase.png).
8. [Ampliación de RR. HH. y resultados](documentacion/08-rrhh.md). La VLAN 40 es local a MLS Fa0/4.

## Verificación

Las [copias IOS](configuraciones) se aplican desde la CLI de cada equipo. Git conserva las versiones y los [archivos de simulación](packet-tracer). Ejecutar `python pruebas/test_vlans.py` para comprobar los ficheros de la fase 2.

En MLS ejecutar `show vlan brief`, `show interfaces trunk`, `show ip interface brief` y `show ip protocols`. En MLS y R1 consultar `show ip ospf neighbor` y `show ip route`. R1 debe aprender las cuatro redes por 10.0.0.1.

En cada cliente ejecutar `ipconfig` y hacer ping a 192.168.30.10, 192.168.30.20, empresa.local, dhcp.local y un cliente de otra VLAN. Las concesiones pueden variar. Las [capturas](evidencias) conservan los resultados observados.

## Evidencias de GitHub

[PR fusionadas](evidencias/07-git/pulls.png) · [Ramas](evidencias/07-git/branches.png) · [Historial](evidencias/07-git/commits.png)

Ejecutar `python -m unittest discover -s pruebas -v` para revisar VLAN, trunk, SVI, relay, OSPF, RR. HH. y las transcripciones guardadas. Estas pruebas leen archivos. Para verificar la red en vivo hay que repetir las comprobaciones en Packet Tracer.
