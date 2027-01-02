# Topología de entrega
Administración conecta PC-Admin a MLS Fa0/1 en VLAN 10.
Ventas conecta PC-Ventas a MLS Fa0/2 en VLAN 20.

| Origen | Destino |
|---|---|
| R1 G0/0 | MLS G0/1 |
| MLS Fa0/1 | PC-Admin Fa0 |
| MLS Fa0/2 | PC-Ventas Fa0 |
| MLS Fa0/24 | SW1 Fa0/24 (trunk) |
| SW1 Fa0/1 | DHCP Fa0 |
| SW1 Fa0/2 | DNS Fa0 |
| SW1 Fa0/3 | PC-SRV Fa0 |

Los equipos de Servicios usan VLAN 30 en SW1 y llegan a su puerta de enlace mediante el trunk Fa0/24.

RR. HH. conecta PC3 a MLS Fa0/4 en VLAN 40. Esta VLAN es local al MLS y no cruza el trunk.
