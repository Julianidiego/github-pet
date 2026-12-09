# GitHub Pet

Un Digimon V-Pet sencillo que actualiza su estado en `digimon.svg` mediante GitHub Actions.

El Digimon se anima con un movimiento suave y su estado actualizado se muestra en el README del perfil de GitHub.

## Cómo funciona

- La acción corre cada seis horas, al hacer push a `main` y cuando se inicia manualmente desde la pestaña **Actions**.
- Cada ciclo reduce el hambre en 10 puntos y la energía en 5, hasta un mínimo de cero.
- Si el hambre llega a cero, aumenta un error de cuidado.
- Botamon evoluciona a Koromon después de dos ciclos si tiene como máximo un error de cuidado. Koromon puede evolucionar a Agumon desde el sexto ciclo si tiene como máximo tres.
- El estado persistente y el dibujo se guardan en `digimon.svg`.

El workflow usa `GITHUB_TOKEN` para guardar el SVG. Los pushes hechos con ese token no vuelven a disparar el workflow; la siguiente actualización será la ejecución programada o manual.
