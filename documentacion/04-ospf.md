# Fase 4 · OSPF en área 0

MLS utiliza G0/1 como puerto enrutado 10.0.0.1/30 y R1 utiliza G0/0 con 10.0.0.2/30. El proceso OSPF 1 descubre vecinos mediante paquetes Hello. Los estados 2WAY y EXSTART dieron paso a FULL, que confirma la sincronización de las bases de datos del enlace. La elección situó a R1 como DR y a MLS como BDR.

En [MLS](../evidencias/04-ospf/04-MLS.png), ip routing permite reenviar paquetes entre interfaces. Las SVI se anuncian como pasivas para evitar formar vecinos con los usuarios. Sus redes figuran como C por estar conectadas directamente. En [R1](../evidencias/04-ospf/04-R1.png), las tres redes aparecen como O vía 10.0.0.1 con distancia administrativa 110 y coste 2. El aprendizaje dinámico permite incorporar nuevas redes sin mantener una ruta estática por departamento.
