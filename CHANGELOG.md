# Changelog

## Sprint 1 — Capítulo 1 (2026-12-21)
- Roadmap Scrum y diseño de capítulos.
- Capítulo 1 jugable: aldea, 4 estaciones de aprendizaje, 6 alimentos, quiz de 5 preguntas, 3 vidas con reinicio.
- Sprites pixel art: exploradora y Simón Bolívar (capítulo de Independencia).

## Sprint 1.1 — Mapa de aventura (2026-12-21)
- Rediseño tipo Zelda Game Boy: mapa abierto vista superior con cámara y minimapa.
- Sistema de misiones/quests (5 en el Capítulo 1) con marcador ❗ y diario 📜.
- Glosario 🏆 con 9 palabras desbloqueables y trofeos ⭐ por misión.
- Menú principal con misiones y glosario.

## Fix — Cultivo y bohíos (2026-12-21)
- Interacción de siembra con mayor alcance, prioridad sobre NPC y válida en cualquier orden de misiones; tocar el mapa también interactúa.
- Bohíos rediseñados como el diseño original: techo cónico de paja con anillos, paredes de bahareque, puerta de madera y ventanas.

## Personajes y objetos históricos (2026-12-21)
- Nueva sección 👥 Personajes históricos con 9 biografías (pueblos indígenas, Bolívar, Policarpa, Nariño, Santander).
- Nueva sección 🏺 Objetos históricos con 9 fichas (Balsa Muisca, Poporo Quimbaya, sombrero vueltiao, murallas de Cartagena…).

## Fix — Misiones en cualquier orden (2026-12-21)
- Si recoges maíz, papa y yuca antes de hablar con la abuela, la misión de la cosecha se completa sola al llegar a ella (antes podía quedar trabada).
- Si además ya sembraste las 3 parcelas, avanzas directo a la misión del trueque.

## Fix — Personajes visibles + retratos 2D (2026-12-21)
- Corregido bug: el menú tapaba el panel de personajes/objetos.
- Retratos pixel art 2D para los 9 personajes históricos.

## Fix — Cosecha anticipada (2026-12-21)
- Si recoges la cosecha (y siembras) antes de hablar con la abuela, esas misiones se completan solas al llegar a ellas.

## To-do de personajes (2026-12-21)
- Lista maestra de 61 personajes históricos por capítulo en docs/PERSONAJES-TODO.md (9 completos con pixel art y descripción).

## Lote A de personajes (2026-12-21)
- Tisquesusa, La Gaitana, Bachué, Bochica y Gonzalo Jiménez de Quesada con pixel art y biografía. Avance: 14/61.

## Lote B de personajes (2026-12-21)
- Manuela Beltrán, Mutis, Camilo Torres, Manuela Sáenz y Córdova con pixel art y biografía. Avance: 19/61.

## Introducción interactiva de capítulo (2026-12-21)
- Capítulo 1 abre con 5 escenas cortas y tocables (poco texto, letra grande, palabra nueva por escena, saltar/atrás/siguiente). Regla para todos los capítulos en docs/introducciones.md.

## Galería con ilustraciones detalladas (2026-12-21)
- Ejemplo nuevo estilo: Simón Bolívar ilustrado con detalle (caballo blanco, sable, uniforme azul con charreteras doradas y banda roja) en la ficha de personajes, en vez del retrato pixelado. El juego en sí sigue en pixel art.

- Ajuste de estilo galería: pixel art detallado (no ilustración realista) para mantener el lineamiento del juego. Ejemplo Bolívar actualizado.

## Galería completa en pixel art detallado (2026-12-21)
- Los 19 personajes de la galería con ilustración pixel art detallada (caballos, trajes, paisajes). Build reproducible con src/build.py.

## Landing page (2026-12-21)
- Presentación del juego con Tailwind CSS y diseño flat moderno: hero con Bolívar, características, capítulos, personajes y cómo jugar (landing.html).
