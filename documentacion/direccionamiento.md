# Plan de direccionamiento
| VLAN | Departamento | Red | Puerta de enlace |
|---|---|---|---|
| 10 | Administración | 192.168.10.0/24 | 192.168.10.1 |
| 20 | Ventas | 192.168.20.0/24 | 192.168.20.1 |
| 30 | Servicios | 192.168.30.0/24 | 192.168.30.1 |
| 40 | RR. HH. | 192.168.40.0/24 | 192.168.40.1 |

Enlace 10.0.0.0/30 con MLS 10.0.0.1 y R1 10.0.0.2.
DNS fijo 192.168.30.10 y DHCP fijo 192.168.30.20 en Servicios. Clientes por DHCP.
