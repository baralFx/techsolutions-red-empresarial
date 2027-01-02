# Integración de documentación

Las ramas feature/documentacion-admin y feature/documentacion-ventas nacieron de 1e2eab2 y editaron la misma línea. La primera se integró con git merge --no-ff en e2f6724. Esto creó un commit de fusión aun siendo posible avanzar el puntero de main directamente.

Al integrar Ventas apareció [el conflicto](../evidencias/07-git/conflicto.txt). La zona entre <<<<<<< HEAD y ======= contenía Administración y la siguiente hasta >>>>>>> contenía Ventas. Se conservaron ambas líneas y se eliminaron los tres marcadores. Tras git add y git diff --cached --check se completó el merge en 1ae87f3 con dos padres.

En docs/rebase-servicios, git rebase main reaplicó 89baadd sobre 4c7c738. El nuevo padre cambió su identificador a 29525e8. Se comparan los grafos [antes](../evidencias/07-git/antes.txt) y [después](../evidencias/07-git/despues.txt). El rebase en una rama compartida puede invalidar las referencias de otros colaboradores. Aquí se hizo antes de publicar. En main se usó git merge --ff-only para avanzar el puntero sin generar otro commit de fusión. [Resultado y reflog](../evidencias/07-git/resolucion.txt).
