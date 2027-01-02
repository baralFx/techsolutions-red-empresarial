# DHCP · Parámetros aplicados

Servidor 192.168.30.20/24, puerta 192.168.30.1, DNS 192.168.30.10. Conectar a SW1 Fa0/1. En Desktop > IP Configuration fijar los datos. En Services > DHCP introducir cada pool y activar el servicio. Revisar el pool predeterminado para evitar concesiones duplicadas en Servicios.

| Pool | Inicio | Máscara | Clientes | Gateway | DNS |
|---|---|---|---|---|---|
| ADMIN | 192.168.10.100 | 255.255.255.0 | 100 | 192.168.10.1 | 192.168.30.10 |
| VENTAS | 192.168.20.100 | 255.255.255.0 | 100 | 192.168.20.1 | 192.168.30.10 |
| SERVICIOS | 192.168.30.100 | 255.255.255.0 | 100 | 192.168.30.1 | 192.168.30.10 |
| RRHH | 192.168.40.100 | 255.255.255.0 | 100 | 192.168.40.1 | 192.168.30.10 |

El intervalo .100–.199 reserva las direcciones estáticas. En las VLAN remotas, el relay reenvía la solicitud e identifica la subred por la dirección de la SVI. La VLAN 30 comparte dominio de difusión con el servidor.

[Resultados y capturas](../documentacion/05-dhcp-dns.md)

