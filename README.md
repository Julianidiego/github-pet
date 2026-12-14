# GitHub Pet

Un Digimon V-Pet sencillo que actualiza su estado en `digimon.svg` mediante GitHub Actions.

La línea evolutiva termina en **SkullGreymon**: Botamon → Koromon → Agumon → Greymon → SkullGreymon. El V-Pet está integrado aquí para que puedas mostrarlo también en el README de tu perfil:

![SkullGreymon en su V-Pet](digimon.svg)

![SkullGreymon](SkullGreymon_B_vg.webp)

## Cómo funciona

- La acción corre cada seis horas, al hacer push a `main` y cuando se inicia manualmente desde la pestaña **Actions**.
- Cada ciclo reduce el hambre en 10 puntos y la energía en 5, hasta un mínimo de cero.
- Si el hambre llega a cero, aumenta un error de cuidado.
- Botamon evoluciona a Koromon después de dos ciclos si tiene como máximo un error de cuidado; luego, Koromon evoluciona a Agumon desde el sexto ciclo, Agumon a Greymon desde el décimo y Greymon a SkullGreymon desde el decimocuarto, con un máximo de tres errores de cuidado.
- El estado persistente y el dibujo se guardan en `digimon.svg`.

El workflow usa `GITHUB_TOKEN` para guardar el SVG. Los pushes hechos con ese token no vuelven a disparar el workflow; la siguiente actualización será la ejecución programada o manual.
