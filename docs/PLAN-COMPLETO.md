# 🇨🇴 Colombia Viva — Plan completo de desarrollo

> Documento maestro acordado con Federico el 2026-12-23. Lo que hoy existe es un **demo jugable** (Capítulo 1 muisca en web). La meta es un juego educativo **mucho más interactivo**, con personajes que se mueven y viven en el mapa, **todos los capítulos con contenido completo primero (v1 web)** y, a largo plazo, una versión 3D en **Unreal Engine**.
>
> Resumen para compartir con aliados/equipo: [PLAN-RESUMEN.md](PLAN-RESUMEN.md) · Roadmap Scrum: [ROADMAP.md](ROADMAP.md) · Estándar visual: [ESTANDAR-VISUAL.md](ESTANDAR-VISUAL.md) · Producción 3D por capítulo: [PLAN-3D-POR-CAPITULO.md](PLAN-3D-POR-CAPITULO.md)

---

## 1. Visión

**Colombia Viva** es una aventura por épocas en la que un niño o niña recorre la historia de Colombia **viviéndola**: camina una aldea muisca, hace trueque con sal, escucha a la abuela sabia, descubre animales del altiplano, viaja por el río Magdalena, camina Cartagena amurallada, cruza los Andes con el ejército libertador y termina recorriendo la Colombia de hoy.

Frase guía: **"La historia de Colombia se aprende caminándola."**

### Público
- **Principal:** niños y niñas de **7 a 12 años** (grados 2.º a 5.º de primaria, con extensión a 6.º). Es la edad en que el currículo colombiano introduce pueblos indígenas, conquista, colonia, independencia y república (ver §4).
- **Secundario:** docentes de ciencias sociales (uso en aula, guía docente), familias (jugar juntos), primera infancia 5-6 con modo lectura en voz alta (fase posterior).
- **Contexto de uso:** celular y computador modestos, navegador, sin instalar, idealmente sin cuenta y con modo sin conexión para colegios con mala conectividad. Esto manda sobre cualquier decisión tecnológica de la v1.

### Pilares de diseño
1. **Educativo primero:** cada mecánica enseña algo real y verificable. Si una quest no enseña, sobra.
2. **Contenido antes que motor:** primero los 6 capítulos completos y validados; el 3D/Unreal viene después, reutilizando el contenido.
3. **Pueblos concretos, no genéricos:** muiscas, taironas, zenúes, quimbayas, koguis, wayúu… y recordar que **siguen existiendo hoy**.
4. **Verdad con cuidado:** conquista, esclavitud y violencia se cuentan con honestidad y lenguaje de niño, sin glorificar ni esconder.
5. **Poco texto, mucha interacción:** introducciones cortas tocables, diálogos breves, aprender haciendo (sembrar, intercambiar, construir, decidir).
6. **Un estándar por capítulo:** cada capítulo se produce con la misma plantilla (§7), para que el equipo sepa exactamente qué llenar.
7. **Accesible y gratis en la v1:** navegador, sin pagos, sin cuentas de niños, datos mínimos.

---

## 2. Estado actual (el demo, dic 2026)

- **Capítulo 1 jugable en web** (GitHub Pages): aldea muisca 1600×1200 con cámara, caminos continuos, piso pixel (hierba/tierra/arena/agua), protagonista niño mensajero, 5 quests (abuela, cosecha, siembra, sal+trueque, quiz del cacique), 3 vidas con reinicio, glosario de 9 palabras, trofeos ⭐.
- **8 NPCs** con nombre flotante y retrato 3D en diálogo (abuela, mercader, pescador, agricultora, tejedora, orfebre, cacique; el niño mensajero es el protagonista).
- **6 animales NPC** de la región muisca con ficha de colección (oso de anteojos, cóndor, venado, puma, armadillo, colibrí) y contador 🐾 x/6.
- **19 de 61 personajes históricos** en pixel art detallado + render 3D; escenarios pixel de los 6 capítulos + Puente de Boyacá; componentes Cap1 (bohío, chagra, balsa, puesto de trueque, canasta, árbol).
- Introducción interactiva de 5 escenas (formato en [introducciones.md](introducciones.md)), menú, galería de personajes y objetos, landing.
- **Limitaciones del demo:** NPCs quietos (balanceo, no caminan ni tienen rutinas), sin animación de caminata por direcciones, sin guardado persistente robusto, sin audio, un solo capítulo, sin guía docente ni validación formal histórica/pedagógica. Todo eso es este plan.

---

## 3. Arquitectura de contenido

El juego se organiza en capas reutilizables, para que producir un capítulo sea **llenar la plantilla**, no reinventar:

```
Colombia Viva
├── Mapa del tiempo (selector de capítulos = línea de tiempo jugable)
├── Capítulo (×6) — plantilla estándar §7
│   ├── Introducción interactiva (5 escenas)
│   ├── Mapa explorable (zonas, caminos, componentes)
│   ├── Quests principales (5) + secundarias (2-3)
│   ├── NPCs con rol, rutina y diálogo
│   ├── Animales/fauna de la región (fichas coleccionables)
│   ├── Personajes históricos (galería + aparición en mapa)
│   ├── Objetos históricos (colección)
│   ├── Glosario del capítulo (palabras desbloqueables)
│   ├── Minijuego propio de la época
│   ├── Quiz final (3 vidas) + diploma/estrella
│   └── Fuentes y créditos del capítulo
├── Colecciones globales: personajes (61), objetos, animales, glosario total, trofeos
├── Progreso: estrellas por capítulo, % descubierto, guardado local
└── Modo docente: guía, objetivos por grado, actividades de aula, fichas imprimibles
```

**Regla de oro de producción:** el contenido (textos, datos, diálogos, quests, fichas) vive en **datos estructurados** (JSON/Markdown por capítulo), separado del motor. Así la v1 web, una futura app y la versión Unreal leen **el mismo contenido validado** sin reescribirlo.

---

## 4. Marco educativo colombiano (investigación)

### ¿Hay un formato/estándar específico en Colombia? Sí — y es la columna vertebral del plan

Colombia no tiene un "formato de videojuego educativo" oficial, pero sí un **marco curricular** al que el juego debe alinearse para entrar a colegios y para que docentes lo adopten:

1. **Ley 1874 de 2017** — restablece la **enseñanza obligatoria de la Historia de Colombia** integrada en los lineamientos de ciencias sociales en básica y media. Objetivos: identidad nacional que reconozca la diversidad étnica y cultural, pensamiento crítico y memoria histórica para la reconciliación y la paz. En primaria: "iniciación en el conocimiento crítico de la historia de Colombia y de su diversidad étnica, social y cultural". Esto es, literalmente, la misión de Colombia Viva — y un argumento fuerte ante aliados e instituciones.
   Fuente: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=100186
2. **Estándares Básicos de Competencias (EBC) en Ciencias Sociales (MEN, 2006)** — qué debe saber y saber hacer el estudiante por grupos de grados (1.º-3.º, 4.º-5.º, 6.º-7.º…). En sociales se organizan en: *me aproximo al conocimiento como científico social*, *manejo conocimientos* (relaciones con la historia y las culturas; relaciones espaciales y ambientales; relaciones ético-políticas) y *desarrollo compromisos personales y sociales*. Ejemplo 1.º-3.º: "Me reconozco como ser social e histórico, miembro de un país con diversas etnias y culturas, con un legado que genera identidad nacional."
   Fuentes: https://plumaedu.com/es-co/estandares-basicos-de-competencias/ · https://es.scribd.com/document/406572103/Esta-ndares-Sociales
3. **Derechos Básicos de Aprendizaje (DBA) de Ciencias Sociales (MEN, 2016)** — aprendizajes estructurantes **grado por grado**, cada uno con evidencias de aprendizaje observables. Son la herramienta más práctica para mapear quests → aprendizaje. Ejemplos reales: grado 5.º DBA 4 "Analiza el periodo colonial en la Nueva Granada a partir de sus organizaciones políticas, económicas y sociales" y DBA 5 "Analiza el origen y consolidación de Colombia como república…". En grados 3.º-4.º aparecen diversidad étnica/cultural, pueblos indígenas y afrocolombianos, conquista y colonia.
   Fuentes: https://plumaedu.com/es-co/blog/que-son-los-dba/ · https://lasmatesfaciles.com/constructor-curricular/ciencias-sociales-grado-5/ · https://lasmatesfaciles.com/constructor-curricular/ciencias-sociales-grado-1/
4. **Lineamientos Curriculares de Ciencias Sociales** — enfoque interdisciplinario por ejes generadores (identidad/diversidad, pensamiento histórico, territorio y sostenibilidad, ciudadanía…), actualizados en el marco de la Ley 1874.
   Fuente: https://zabia.app/categories/docente-primaria-ciencias-naturales-sociales/ciencias-sociales-e-historia-de-colombia
5. **Colombia Aprende (MEN)** — portal oficial con colecciones de ciencias sociales e historia (incl. "Historia Hoy: Colección Bicentenario"), recursos para docentes y actualización curricular. Es el canal natural de difusión/distribución escolar a futuro.
   Fuente: https://www.colombiaaprende.edu.co/contenidos/coleccion/ciencias-sociales-e-historia
6. **Competencias ciudadanas y enfoque por competencias** — el juego también entrena convivencia, respeto por la diversidad, cuidado del patrimonio y del ambiente (transversal, Guía 6 del MEN).

**Conclusión práctica:** cada capítulo declara en su plantilla (§7) los **EBC y DBA** que trabaja, con evidencias observables ("al terminar, el niño puede explicar qué era el trueque y dar un ejemplo"). Eso convierte el juego de "bonito" a **adoptable por un docente** y presentable a convocatorias.

### Gamificación con criterio (qué sí, qué no)
- **Sí:** progreso visible (estrellas, colección, % descubierto), metas cortas (quests de 3-5 min), retroalimentación inmediata y amable, repaso mezclado con contenido nuevo (quiz que reutiliza glosario), un siguiente paso siempre claro (marcador ❗).
- **No (o con mucho cuidado en niños):** rachas diarias con castigo, ligas competitivas entre niños, corazones que bloquean el aprendizaje para monetizar. La evidencia de Duolingo muestra que esas mecánicas enganchan pero generan ansiedad y no equivalen a aprender; en Colombia Viva el error **enseña** (explicación breve) y las 3 vidas son del capítulo, no un muro de pago.
  Fuentes: https://lessonspec.com/articles/duolingo · https://math.kilowatto.com/en/research/mc-16-duolingo-gamification/

---

## 5. Referentes analizados — qué copiar de cada uno

| Referente | Qué es | Qué copiar en Colombia Viva |
|---|---|---|
| **Mission US** (PBS/Thirteen, EE. UU.) | Aventura por episodios históricos para aula; decisiones, vocabulario coleccionable, materiales para docentes; hecho con historiadores y educadores; millones de usuarios | Estructura por **episodios/capítulos**, decisiones con perspectiva histórica, **glosario coleccionable**, guía docente como parte del producto, asesoría histórica desde el inicio. Fuente: https://zenodo.org/records/15928270/files/Subm70_FL_Korr_ENG_picture_key.pdf |
| **Assassin's Creed Discovery Tour** (Ubisoft) | Modo educativo sin violencia: tours guiados, sitios de descubrimiento con objetos de museos, quiz, guías para docentes con universidad aliada | **Modo explorar sin peligro**, fichas de objetos con respaldo de museo, quiz de retención, alianzas con museos/universidades. Fuente: https://news.ubisoft.com/en-gb/article/6hdun1C45bTaxoopauvGY9/from-the-studio-to-the-classroom-ubisofts-educational-games-and-services-help-players-learn-around-the-world |
| **Minecraft Education** | Mundos/lecciones por materia, construir para demostrar lo aprendido, NPCs y tableros dentro del mundo | **Construir/crear como evaluación** (ej. armar tu bohío, tu muralla), lecciones cortas con objetivo declarado, trabajo en parejas. Fuente: https://education.minecraft.net/en-us/resources/social-studies |
| **The Oregon Trail** (1971→) | El clásico: decisiones con consecuencias (provisiones, ruta, río) basadas en datos históricos | **Decisiones con consecuencias** simples y memorables (qué llevar al viaje por el Magdalena, cuándo sembrar), gestión ligera de recursos. Fuente: https://artsandculture.google.com/asset/video-game-the-oregon-trail/HgHMu_aFbMs0fw |
| **Maguaré / MaguaRED** (MinCultura, Colombia) | Estrategia digital de cultura y primera infancia: 800+ contenidos, portal niños + portal adultos/docentes, versión offline | **Dos capas:** juego para niños + recursos para adultos/docentes; identidad cultural colombiana; **versión sin conexión** para territorios. Fuentes: https://www.maguared.gov.co/maguare/ · https://agenciadenoticias.unal.edu.co/detalle/maguare-nuevo-portal-interactivo-para-la-primera-infancia |
| **Mi Señal Colombia / RTVC** | Contenido infantil público colombiano (Guillermina y Candelario, Profesor Súper O Histórico…) | Tono, humor y diversidad regional colombiana; aliado potencial de difusión/coproducción. Fuente: https://www.rtvc.gov.co/mi-senal-historia-senal-colombia-infantil |
| **Duolingo** | Gamificación de hábito | Solo lo sano: camino claro, sesiones cortas, repaso espaciado, progreso visible (ver §4). |

**Síntesis:** Colombia Viva = estructura episódica y guía docente de Mission US + exploración segura y fichas de museo de Discovery Tour + crear para aprender de Minecraft Education + decisiones de Oregon Trail + identidad y capa docente/offline de Maguaré, alineado al currículo colombiano.

---

## 6. Fuentes históricas confiables (de dónde sale el contenido)

Toda afirmación del juego debe poder rastrearse a una fuente de esta lista (registrada en la plantilla del capítulo y en `docs/fuentes.md`):

- **Banco de la República — Enciclopedia Banrepcultural y Museo del Oro:** la fuente principal para pueblos prehispánicos (muisca, quimbaya, tairona…), orfebrería, balsa muisca. Ej.: https://enciclopedia.banrepcultural.org/Muisca
- **ICANH** (Instituto Colombiano de Antropología e Historia): patrimonio arqueológico, investigación antropológica e histórica. Ej.: https://www.icanh.gov.co/prensa/actualidad-icanh/en-santa-marta-y-bogota-el-icanh-lanzara-los-documentales-de-la-serie-el-futuro-del-pasado
- **Museo Nacional de Colombia:** colecciones de arqueología, etnografía, historia y arte; independencia y república. https://www.museonacional.gov.co/colecciones/arqueologia/Paginas/default.aspx
- **Colombia Aprende / MEN:** colecciones de historia y ciencias sociales, Historia Hoy-Bicentenario. https://www.colombiaaprende.edu.co/contenidos/coleccion/ciencias-sociales-e-historia
- **Biblioteca Nacional, Archivo General de la Nación, Biblioteca Luis Ángel Arango:** documentos, imágenes y mapas históricos (revisar derechos de uso por pieza).
- **Universidades** (historia, antropología, educación): asesoría, validación y posibles alianzas (prácticas, semilleros).
- **Comunidades y sabedores indígenas/afro:** para representación respetuosa de pueblos vivos — no solo libros: consulta y, cuando aplique, co-creación y crédito.
- **Fauna:** fichas con datos de rangos verificables (peso, vida, altura, dieta) de fuentes de biodiversidad colombiana (Instituto Humboldt, Parques Nacionales) — a registrar por animal en la plantilla.

Regla: **sin fuente, no entra al juego.** Si un dato es debatido (ej. cifras de población), se presenta como rango o se omite para niños.

---

## 7. ⭐ PLANTILLA ESTÁNDAR POR CAPÍTULO (el estándar que se llena)

Cada capítulo se produce llenando esta ficha. Un capítulo está "completo" solo cuando **todos** los bloques están marcados y validados. (Copiar esta sección a `docs/capitulos/capitulo-0X.md` por capítulo.)

### A. Identidad del capítulo
- [ ] Número, título, época y años (ej. Cap 1 · Pueblos indígenas · antes de 1536)
- [ ] Región principal y lugar jugable (ej. altiplano cundiboyacense, aldea muisca junto a laguna)
- [ ] Pueblo(s)/sociedad protagonista y frase de respeto ("siguen viviendo hoy en…")
- [ ] Escenario pixel art 16:9 (según [ESTANDAR-VISUAL.md](ESTANDAR-VISUAL.md)) ✅/pendiente
- [ ] Duración objetivo: 20-35 min primera vez; rejugable para colección

### B. Objetivos de aprendizaje (alineación Colombia)
- [ ] Grados objetivo (ej. 3.º-5.º) y edad
- [ ] EBC Ciencias Sociales que trabaja (grupo de grados + relación: historia/culturas, espacial/ambiental, ético-política)
- [ ] DBA específicos (grado + número + enunciado copiado del documento MEN)
- [ ] 3-5 evidencias observables: "Al terminar, el niño puede…"
- [ ] Competencias ciudadanas/ambientales transversales
- [ ] Pregunta guía del capítulo (ej. "¿Cómo vivía un pueblo sin dinero ni ruedas?")

### C. Introducción interactiva
- [ ] 5 escenas, 1-2 frases cortas por escena, palabra nueva tocable por escena (formato [introducciones.md](introducciones.md))
- [ ] Última escena: misión + reglas (3 corazones)
- [ ] Audio de lectura en voz alta (fase v2) / texto grande legible

### D. Mapa y mundo
- [ ] Mapa explorable (tamaño, zonas nombradas, caminos, puntos de interés)
- [ ] Componentes/objetos del escenario: lista (8-12) pixel sin fondo + render 3D, recorte limpio sin halo
- [ ] Tiles de piso propios de la región/época (hierba, tierra, arena, agua, piedra…)
- [ ] Ambiente: árboles/flora de la región, clima, hora del día, sonidos ambiente
- [ ] Minimapa, marcador de objetivo, puntos de colección

### E. Quests
- [ ] 5 quests principales encadenadas, cada una: objetivo, NPC que la da, mecánica, qué enseña, recompensa (⭐/palabra/objeto)
- [ ] 2-3 quests secundarias opcionales (exploración/colección)
- [ ] Sin bloqueos: completar fuera de orden no rompe el avance (probado)
- [ ] Al menos 1 decisión con consecuencia visible (estilo Oregon Trail, apta niños)

### F. NPCs (personajes del mundo)
- [ ] 7-9 NPCs con: nombre, rol, edad aproximada, pixel sin fondo + retrato 3D, diálogo corto (2-4 líneas), qué enseña
- [ ] Rutina/movimiento: dónde está, a dónde camina, qué hace (v2: caminan; v1: balanceo + nombre)
- [ ] Diversidad: mujeres, niños, ancianos, oficios; representación validada
- [ ] 1 NPC guía (pistas según quest actual)

### G. Animales y naturaleza de la región
- [ ] 6 animales propios de la región/época: pixel + foto 3D, ubicación en mapa
- [ ] Ficha por animal: peso, años de vida, dónde vive/altura, qué come, dato curioso, estado de conservación si aplica
- [ ] Contador de colección 🐾 x/6 y punto en minimapa
- [ ] 2-4 plantas/cultivos clave con mini-ficha (maíz, papa, yuca, café…)

### H. Personajes históricos del capítulo
- [ ] Lista del capítulo dentro de los 61 (ver PERSONAJES-TODO): pixel detallado + render 3D + bio corta + dato curioso
- [ ] Al menos 2 aparecen en el mapa o en diálogos (no solo galería)
- [ ] Mujeres y personajes no-militares incluidos deliberadamente

### I. Objetos históricos
- [ ] 3-5 objetos: imagen, nombre, para qué servía, dónde se ve hoy (museo), dato curioso
- [ ] Al menos 1 objeto interactuable en el mapa (no solo galería)

### J. Glosario y lenguaje
- [ ] 8-10 palabras nuevas: definición de niño (1 frase), ejemplo, dónde se desbloquea
- [ ] Palabras en lengua indígena cuando aplique, con respeto y fuente (ej. bohío, chagra, zipa)
- [ ] Revisión de lectura: frases cortas, vocabulario acorde a 7-12 años

### K. Minijuego de la época
- [ ] 1 minijuego propio que enseña la mecánica central de la época (sembrar, trueque, navegar el río, construir muralla, cruzar los Andes, tren del café, mapa de regiones)
- [ ] Reglas en 1 frase, duración 1-3 min, rejugable, sin castigo duro

### L. Quiz y evaluación
- [ ] 5 preguntas finales ligadas a las evidencias (B), con explicación amable al fallar
- [ ] 3 vidas; perderlas reinicia el capítulo (regla de Federico)
- [ ] Banco extra de preguntas para rejugabilidad (v2: aleatorias por edad 6-8 / 9-12)
- [ ] Diploma/estrella del capítulo + resumen "lo que aprendiste" (3 ideas)

### M. Assets (según estándar visual)
- [ ] Escenario, personajes, NPCs, componentes, animales: pixel sin fondo + 3D, hoja de contacto revisada
- [ ] Protagonista de la época (o niño mensajero adaptado) con animación de caminata
- [ ] Zip del capítulo + registro en el repo

### N. Audio
- [ ] Música de fondo suave propia/licenciada de la región (v2)
- [ ] Efectos: pasos, recoger, acierto, error amable, ambiente (pájaros, río, mercado)
- [ ] Voces: lectura de introducciones y diálogos clave (v2/v3)

### O. Accesibilidad e inclusión
- [ ] Texto grande, contraste, botones grandes táctiles
- [ ] Modo lectura en voz alta, subtítulos en audio
- [ ] Sin dependencia de color solo para información clave
- [ ] Funciona en celular modesto y sin conexión tras primera carga (v2)

### P. Validación (antes de publicar el capítulo)
- [ ] Revisión histórica: cada dato con fuente (bloque Q), firmada por asesor
- [ ] Revisión pedagógica: objetivos DBA/EBC, lenguaje, dificultad
- [ ] Revisión de representación: pueblos/comunidades retratados con respeto
- [ ] Prueba con niños (mín. 3-5) y 1 docente: ¿entienden la misión?, ¿dónde se atascan?
- [ ] Prueba técnica: quests en orden y fuera de orden, quiz ganar/perder, guardado

### Q. Fuentes y créditos
- [ ] Lista de fuentes usadas (institución, título, URL, fecha de consulta)
- [ ] Créditos: guion, arte, asesoría, voces; licencias de assets/audio
- [ ] Nota para docentes: qué DBA/EBC cubre y actividad de aula sugerida (10 min)

---

## 8. Los 6 capítulos llenados (resumen con la plantilla)

### Cap 1 — Pueblos indígenas (antes de 1536) · Aldea muisca, altiplano
- **Pregunta guía:** ¿Cómo vivía un pueblo sin dinero, sin ruedas y sin caballos?
- **Aprende:** bohíos, chagra (maíz/papa/yuca), trueque con sal, laguna sagrada y balsa, orfebrería, organización (zipa), diversidad de pueblos (muiscas, taironas, zenúes, quimbayas, San Agustín).
- **Quests:** abuela → cosecha → siembra → sal y trueque → quiz del cacique. **Minijuego:** siembra/trueque.
- **Animales:** oso de anteojos, cóndor, venado, puma, armadillo, colibrí. **Estado:** jugable (demo); falta validación formal, audio, NPCs caminando.

### Cap 2 — Llegada de los españoles (1499-1550) · Costa Caribe y río Magdalena
- **Pregunta guía:** ¿Qué pasa cuando dos mundos que no se conocían se encuentran?
- **Aprende:** llegada 1499, fundaciones (Santa Marta 1525, Cartagena 1533, Santafé 1538), resistencia indígena (La Gaitana, Tisquesusa), enfermedades y pérdida de territorio contados con verdad y cuidado, nuevos animales/plantas que cruzan el océano en ambos sentidos.
- **Quests:** aldea tairona → barcos en el horizonte → viaje por el Magdalena (decisiones de provisiones) → encuentro/diálogo → quiz. **Minijuego:** navegar el río esquivando troncos / cargar provisiones.
- **Animales:** manatí, caimán, guacamaya, mono aullador, iguana, flamenco (Caribe). **NPCs:** pescador tairona, cronista, marinero, cacique, curandera…

### Cap 3 — La Colonia (1550-1810) · Cartagena y Santafé
- **Pregunta guía:** ¿Cómo era vivir en una ciudad amurallada gobernada desde muy lejos?
- **Aprende:** virreinato, plazas y mercados, murallas de Cartagena, mezcla de culturas (indígena, española, africana), esclavitud y libertad (San Basilio de Palenque, Benkos Biohó), oficios, Mutis y la Expedición Botánica.
- **Quests:** mercado colonial → construir/reparar muralla → taller de oficios → expedición de plantas → quiz. **Minijuego:** construir la muralla (colocar bloques) / clasificar plantas de Mutis.
- **Animales:** pelícano, cangrejo, loro, burro (recién llegado), caballo, tortuga carey. **DBA ancla:** grado 5.º DBA 4 (periodo colonial).

### Cap 4 — Independencia (1810-1824) · Santafé, llanos y Boyacá
- **Pregunta guía:** ¿Cómo nace un país?
- **Aprende:** 20 de julio de 1810, Manuela Beltrán y los comuneros (antecedente), Policarpa, Nariño, Camilo Torres, Santander, Bolívar, cruce de los Andes, Batalla de Boyacá 1819, mujeres y pueblos en la independencia (no solo generales).
- **Quests:** plaza del 20 de julio → mensajería secreta (Policarpa) → llanos y caballos → cruce del páramo de Pisba (decisiones) → Puente de Boyacá y quiz. **Minijuego:** cruzar el páramo cuidando provisiones/abrigo.
- **Animales:** caballo llanero, chigüiro, garza, oso de anteojos (páramo), cóndor, frailejón como planta emblema.

### Cap 5 — República (1824-1900s) · Café, trenes y ciudades que crecen
- **Pregunta guía:** ¿Cómo se conecta un país de montañas?
- **Aprende:** Gran Colombia y su disolución, símbolos patrios, café y arrieros, ferrocarriles, Bogotá crece, abolición de la esclavitud (1851), constituciones, cultura y literatura.
- **Quests:** finca cafetera → arriería por la montaña → construir vía del tren → plaza y símbolos → quiz. **Minijuego:** tren del café (cargar y llevar sin derramar).
- **Animales:** mula, tucán, mariposa morpho, rana dorada (con cuidado: venenosa, solo mirar), perezoso, guacamaya.

### Cap 6 — Colombia hoy · Las regiones
- **Pregunta guía:** ¿Qué hace a Colombia un país de muchos países?
- **Aprende:** 6 regiones naturales/culturales, diversidad étnica y de lenguas, biodiversidad (Colombia megadiversa), patrimonio y cómo cuidarlo, Constitución de 1991, personajes de hoy (ciencia, arte, deporte).
- **Quests:** viaje por regiones (metrocable, río, mar, selva, llano, isla) → tesoro de cada región → cuidar el patrimonio → quiz final de todo el viaje. **Minijuego:** mapa rompecabezas de regiones.
- **Animales:** delfín rosado, jaguar, ballena jorobada, cóndor, oso, colibrí (cierre de colección total).

---

## 9. Funcionalidades interactivas por fases (que los muñecos se muevan)

### v1 — Contenido completo en web (prioridad de Federico)
- Los 6 capítulos con la plantilla §7, en el motor web actual mejorado.
- Protagonista y NPCs con **animación de caminata** (sprites por dirección o balanceo + pasos), NPCs con **rutinas simples** (caminan entre puntos, se detienen, miran al jugador al hablar).
- Diálogos con **opciones de respuesta** (decisiones cortas con consecuencia amable).
- Guardado de progreso local (estrellas, colección, glosario) y continuar donde ibas.
- Audio: música ambiente por capítulo + efectos; lectura en voz alta de introducciones.
- Guía docente descargable por capítulo (DBA/EBC, actividad de aula, fichas imprimibles).
- Modo sin conexión tras primera carga (PWA) y peso optimizado para celulares modestos.

### v2 — Juego mucho más interactivo (web/app)
- NPCs con rutinas por hora del juego, estados (trabajando, descansando), reacciones.
- Minijuegos completos por capítulo, colección global, álbum de personajes/animales, diplomas.
- Personalización del protagonista, mascota acompañante (ej. un colibrí que da pistas).
- Retos de repaso espaciado ("misión de memoria" semanal, sin castigo), preguntas por edad.
- Modo aula: código de clase, docente ve avance agregado (sin datos personales de niños), actividades en parejas.
- Versión en inglés y, a futuro, palabras/frases en lenguas indígenas con asesoría de comunidades.
- Publicación como app (envoltura) en tiendas, manteniendo la web gratuita.

### v3 — Unreal Engine 3D (visión final)
- Reconstrucción 3D de 1 capítulo piloto (aldea muisca) con los assets 3D ya producidos como referencia/modelos base, personajes animados (caminar, hablar, trabajar), cámara libre, modo Discovery Tour sin peligro.
- Si el piloto valida (rendimiento en equipos modestos, interés, aliados), escalar capítulo por capítulo reutilizando **el mismo contenido validado** de la v1.
- Posible multijugador cooperativo de aula (explorar juntos) solo en esta fase, con moderación y sin chat abierto entre niños.

---

## 10. Tecnología: web primero, Unreal después (con razones)

| Opción | Para qué sirve | Costos/límites | Veredicto |
|---|---|---|---|
| **Web actual (HTML/JS canvas)** | v1 contenido: link jugable ya, sin instalar, funciona en colegios | Hay que cuidar peso (hoy ~3 MB) y rendimiento móvil | ✅ **v1** |
| **Phaser (web)** | Motor 2D web maduro si el canvas propio se queda corto | Reescribir parte del motor; sigue siendo web ligera | Evaluar en v2 |
| **Godot** | 2D/3D ligero, gratis MIT sin regalías, exporta web/móvil/PC | Equipo debe aprenderlo; 3D menos potente que Unreal | Alternativa seria v2/v3 |
| **Unity** | Ecosistema enorme, móvil/consolas | Licencias por ingresos, builds web pesadas | Solo si el equipo ya lo domina |
| **Unreal Engine 5** | 3D de alta calidad, visión final de Federico | Gratis para educación; regalía 5% solo tras US$1M de ingresos del producto; pero exige PC potentes para desarrollar (recomendado 32 GB RAM, GPU 8 GB) y el juego final pesa/rinde mal en celulares modestos y web | ✅ **v3 piloto**, no v1 |

Fuentes: https://www.unrealengine.com/download · https://www.unrealengine.com:443/license-5.8 · https://auriontechglobal.com/godot-unity-web-export-browser-games · https://baocuongutm.dev/en/blog/choosing-a-2d-game-engine-godot-unity-or-web-based

**Ruta de migración de assets:** pixel sin fondo → sprites web (ya) y referencia de diseño 3D; renders 3D → guía de modelado; componentes por capítulo → lista de modelos 3D a construir (bohío, chagra, balsa…); textos/quests/fichas en datos → se importan tal cual a Unreal. Nada de lo producido se pierde si se mantiene la disciplina de datos (§3).

---

## 11. Equipo necesario (roles)

| Rol | Qué hace | Cuándo entra | Perfil dónde buscar |
|---|---|---|---|
| **Product Owner / dirección** | Visión, prioridades, aprueba capítulos | Ya (Federico) | — |
| **Historiador(a) asesor(a)** | Valida datos, guiones y representación; por época si se puede | **Ya, antes de Cap 2** | Universidades (historia/antropología), academias de historia, museos |
| **Asesor(a) muisca / sabedores indígenas y afro** | Representación respetuosa de pueblos vivos, lengua, cosmovisión | Cap 1 revisión + capítulos que apliquen | Cabildos/comunidades, ICANH, universidades |
| **Pedagogo(a) / diseñador(a) instruccional** | Alineación DBA/EBC, lenguaje por edad, guía docente, evaluación | **Ya** | Licenciaturas en ciencias sociales/educación, docentes en ejercicio |
| **Diseñador(a) de juego** | Quests, minijuegos, dificultad, flujo | v1 | Industria indie Colombia, game jams |
| **Artista pixel / 2D** | Sprites, escenarios, animación caminata | v1 | Ilustradores, comunidad pixel art |
| **Artista 3D / animador(a)** | Modelos y animación para v3; renders v1 | v1 parcial → v3 fuerte | Estudios 3D, universidades |
| **Programador(a) web** | Motor, guardado, PWA, rendimiento | v1 | Desarrollo web/juegos |
| **Programador(a) Unreal (C++/Blueprints)** | Piloto 3D v3 | v3 | Estudios Unreal, Epic community |
| **Sonido/música** | Ambiente por región, efectos, voces | v1-v2 | Músicos de folclor colombiano, locutores |
| **QA con niños y docentes** | Pruebas de comprensión y atascos | Cada capítulo | Colegios aliados, familias |
| **Producción/gestión** | Cronograma, convocatorias, alianzas, presupuesto | Desde v1 | Gestión cultural/educativa |

Equipo mínimo v1 (puede ser part-time/freelance): historiador asesor + pedagogo + diseñador de juego + artista pixel + programador web + QA/docentes aliados. Unreal se suma recién en v3.

---

## 12. Proceso de validación (histórica y pedagógica)

1. **Guion con fuentes:** cada capítulo nace como documento (plantilla §7) con fuente por dato.
2. **Doble revisión:** historiador (verdad) + pedagogo (edad/lenguaje/DBA) antes de producir arte/código.
3. **Revisión de representación** cuando hay pueblos vivos retratados.
4. **Prototipo jugable** → prueba con 3-5 niños observando sin ayudar (dónde se atascan, qué recuerdan al salir: 3 preguntas de salida).
5. **Prueba docente:** un docente lo usa en clase con la guía; retroalimentación de 15 min.
6. **Ajuste y publicación** del capítulo; registro de cambios y fuentes en el repo.
7. **Correcciones públicas:** si un dato se corrige, se actualiza el juego y se anota — la historia también se revisa.

---

## 13. Roadmap por fases e hitos

| Fase | Meta | Hitos verificables | Tiempo orientativo* |
|---|---|---|---|
| **F0. Ordenar la casa** | Plantilla, datos, validación Cap1 | Este plan; Cap1 revisado por historiador/pedagogo; contenido Cap1 en datos | 2-4 semanas |
| **F1. v1 contenido (web)** | 6 capítulos jugables | 1 capítulo cada 3-5 semanas con plantilla completa; guardado; audio; guía docente | 4-7 meses |
| **F2. v1.5 aula** | Adopción escolar | PWA offline, fichas imprimibles, piloto en 2-3 colegios, ajustes | 1-2 meses |
| **F3. v2 interactivo** | NPCs vivos, minijuegos, colección global | Rutinas NPC, decisiones, álbum, modo aula, inglés | 3-6 meses |
| **F4. v3 Unreal piloto** | Aldea muisca 3D explorable | Vertical slice 3D 10-15 min, prueba rendimiento | 3-6 meses |
| **F5. Escalar 3D** | Capítulos 3D / alianzas | Según validación y financiación | Por capítulo |

\*Tiempos con equipo part-time pequeño; con dedicación completa se acortan. Lo importante: **cada fase entrega algo jugable**, no documentos.

## 14. Presupuesto orientativo (estimados, a cotizar)

- **F0-F1 (v1 web, freelance part-time):** asesorías histórica/pedagógica por capítulo, arte pixel por capítulo, programación web, audio. Orden de magnitud: **decenas de millones COP** en total si es equipo pequeño part-time; puede bajar mucho con alianzas universitarias y trabajo de Federico + IA supervisada.
- **Referencia de financiación pública:** **Crea Digital** (MinTIC + MinCulturas + CoCrea) ha ofrecido reconocimientos para **desarrollo de videojuegos** del orden de **$97 millones COP por proyecto** (edición 2026), para personas jurídicas colombianas con proyecto en desarrollo — Colombia Viva con demo jugable encaja en el perfil; revisar términos vigentes al postular. Fuentes: https://www.mintic.gov.co/portal/inicio/Sala-de-prensa/Noticias/433618:Crea-Digital-2026-amplia-su-convocatoria-mas-tiempo-para-postularse-y-poder-acceder-a-reconocimientos-economicos-para-el-talento-nacional · https://mincultura.gov.co/noticias/Paginas/colombia-potencia-su-industria-creativa-con-la-convocatoria-crea-digital-2026-enfocada-en-asistencia-tecnica-y-fortalecimie.aspx
- **Otras rutas:** estímulos MinCulturas, secretarías de cultura/educación, universidades (prácticas/semilleros), museos (coproducción de contenido), patrocinio educativo, versión para colegios privados (licencia institucional) manteniendo acceso gratuito público.
- **v3 Unreal:** es la fase cara (equipo 3D + equipos potentes); solo con financiación/aliado confirmado.

## 15. Riesgos y mitigación

| Riesgo | Mitigación |
|---|---|
| Datos históricos erróneos o representación irrespetuosa | Fuentes obligatorias, doble revisión, consulta a comunidades, correcciones públicas |
| Saltar a Unreal antes de tener contenido | Regla: v1 contenido primero; Unreal como piloto acotado |
| Juego pesado para celulares/colegios | Presupuesto de peso por capítulo, PWA, prueba en equipo modesto |
| Alcance infinito (61 personajes, 6 capítulos, 3D…) | Plantilla con límites (5 quests, 6 animales, 7-9 NPCs), fases con hitos |
| Temas sensibles mal contados | Guion revisado, verdad con lenguaje de niño, guía docente para conversar |
| Dependencia de una sola persona | Datos y docs en repo, estándar escrito, equipo por roles |
| Privacidad de niños | Sin cuentas en v1, sin chat, datos mínimos y agregados en modo aula |

## 16. Métricas de éxito

- **Aprendizaje:** % de niños que responden las 3 preguntas de salida del capítulo; mejora pre/post en piloto de aula.
- **Juego:** % que termina el capítulo, tiempo por capítulo, dónde se atascan, colección descubierta.
- **Adopción:** docentes que lo usan y repiten, colegios piloto, descargas/visitas, menciones institucionales.
- **Calidad:** cero datos sin fuente publicados; correcciones atendidas; pruebas con niños por capítulo registradas.

---

## 17. Próximos pasos inmediatos (orden sugerido)

1. Federico aprueba este plan y la plantilla §7.
2. Conseguir **historiador(a) asesor(a)** y **pedagogo(a)** (aunque sea revisión por capítulo) y validar el Cap 1.
3. Pasar el contenido del Cap 1 a datos estructurados (base para los demás capítulos).
4. Producir **Cap 2** llenando la plantilla completa (primera prueba real del estándar).
5. En paralelo: NPCs caminando + guardado + audio en el motor web.
6. Preparar carpeta para **Crea Digital** u otra convocatoria (demo + este plan + resumen).

*Fuentes consultadas en diciembre de 2026; verificar versiones vigentes de DBA/EBC y términos de convocatorias al momento de usarlos.*
