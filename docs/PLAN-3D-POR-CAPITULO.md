# Plan de producción 3D por capítulo — Colombia Viva

Acordado con Federico el 2026-12-23.

## Pipeline por capítulo

Para cada capítulo (1 a 6) se produce, en este orden:

1. **Escenario pixel art** del capítulo (como el Puente de Boyacá): imagen 16:9 detallada, luz dorada.
2. **Personajes del capítulo**: pixel art detallado sin fondo (PNG transparente + JPG fondo blanco, cuerpo completo de frente) y su **render modelado 3D** estilo personaje de videojuego familiar.
3. **Componentes del escenario**: se descompone la imagen del escenario en objetos individuales (ej. en la aldea muisca: bohío, chagra, laguna/balsa, puesto de trueque...). Cada componente es **un solo objeto** y se produce en dos versiones:
   - Pixel art aislado sin fondo (para pasarlo a otro modelo 3D si se quiere).
   - Render modelado 3D del objeto, mismo estilo que los personajes.
4. **Hoja de contacto + zip** del capítulo con todo: escenario, personajes y componentes.

## Estado

- Escenarios pixel art: ✅ los 6 capítulos + Puente de Boyacá (`assets/escenarios/`, zip `escenarios-pixel.zip`).
- Personajes: ✅ 19 sin fondo + 19 renders 3D (faltan los demás de los 61 según capítulo).
- Componentes por capítulo: 🔄 piloto con el Capítulo 1.

## Piloto — Capítulo 1: Pueblos indígenas (aldea muisca)

Escenario: `assets/escenarios/cap1-aldea-muisca-pixel.jpg`
Personajes ya hechos: muiscas, taironas, zenúes, quimbayas, San Agustín, Tisquesusa, La Gaitana, Bachué, Bochica.

Componentes a modelar (un objeto cada uno):
- [x] Bohío muisca
- [x] Chagra (cultivo de maíz, papa y yuca)
- [x] Balsa muisca sobre la laguna
- [x] Puesto de trueque (mercado)
- [x] Canasta de alimentos (maíz, papa, yuca, sal)
- [x] Árbol andino / frailejón

Si el piloto funciona, se repite el mismo pipeline en los capítulos 2 a 6.
