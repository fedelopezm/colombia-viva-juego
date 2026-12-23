# Estándar visual del proyecto — Colombia Viva

Base acordada con Federico el 2026-12-23 para rehacer/mejorar el juego con un estándar único.

## Las 4 familias de assets

1. **Escenarios** — pixel art detallado 16:9, luz dorada, uno por capítulo (+ lugares icónicos como el Puente de Boyacá).
2. **Personajes históricos** — pixel art detallado sin fondo (cuerpo completo de frente, pose neutra) + render modelado 3D estilo personaje de videojuego familiar, fondo gris claro.
3. **NPCs interactuables** — los personajes con los que el jugador habla en cada capítulo (aldeanos, mercader, pescador...). Mismo formato que los históricos: pixel art sin fondo + render 3D. Cada NPC tiene rol, nombre y misión/diálogo asociado.
4. **Componentes/objetos del escenario** — cada objeto es un solo asset aislado: pixel art sin fondo + render 3D (bohío, chagra, balsa, puesto de trueque...). Sirven para reconstruir la aldea/mapa en 3D o en el juego.

## Reglas de estilo

- Pixel art **detallado** (píxeles visibles, mucho detalle), nunca ilustración realista suelta: rompe la línea del juego.
- 3D: estilo personaje/objeto de videojuego familiar, hand-painted, luz suave de estudio, fondo gris claro, sin texto.
- Sin fondo = fondo blanco puro para recorte/PNG transparente; objeto/personaje solo, sin paisaje ni extras.
- Personajes y NPCs: cuerpo completo, de frente o tres cuartos, pose neutra, brazos separados del cuerpo (sirve para conversión 3D).
- Proporciones adultas parejas en todo el set; revisar la hoja de contacto antes de entregar y rehacer el que rompa el set.
- Entrega por capítulo: hoja de contacto + zip con carpetas `pixel-sin-fondo/` y `modelado-3d/`.

## Capítulo 1 — NPCs de la aldea muisca

| NPC | Rol en el juego |
|---|---|
| Abuela sabia | Recibe al jugador, cuenta cómo vivían |
| Mercader del trueque | Misión de la sal / intercambio |
| Pescador de la laguna | Habla de la laguna sagrada y la balsa |
| Agricultora de la chagra | Misiones de cosecha y siembra |
| Tejedora | Mantas de algodón, glosario |
| Orfebre | Oro muisca, poporo, balsa |
| Niño mensajero | Guía/tutorial, pistas |
| Cacique (zipa) | Autoridad de la aldea, cierre del capítulo |

Objetos Cap1 ya hechos: bohío, chagra, balsa-laguna, puesto-trueque, canasta-alimentos, árbol-andino.
