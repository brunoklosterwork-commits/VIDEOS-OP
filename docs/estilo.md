# Estilo OP — "Maqueta blanca" (borrador v0.1)

Referencias: `referencias/ejemplo_1..6.jpg` (elegidas por Bruno).
Prueba actual: `estilo/prueba-01/` (`cuadro.jpg`, `prueba-movimiento.mp4`).

## Idea
El mundo es una **maqueta de arcilla blanca** vista en isométrico. Todo es blanco y suave;
**lo único con color es lo que importa**: la puerta OP, el recorrido, el dato clave.

## Reglas
- **Material**: blanco cálido-frío (#F6F7FA), sombreado por cara, sin contornos, filo de luz en bordes superiores.
- **Luz**: una sola, arriba-izquierda. Sombras largas y muy difusas + sombra de contacto corta.
- **Fondo**: estudio gris-azulado muy claro (#F3F5F9 → #E4E8F0) con viñeta suave.
- **Acento único**: azul OP (#265CEB) — puerta, camino luminoso, barras de progreso, palabra clave del titular. (A confirmar contra la marca: azul u naranja.)
- **Cámara**: isométrica. En cada toma, zoom-in lento (4–9 %) + traveling lateral suave (`camara()` en op.js); mueve solo la maqueta, títulos/tarjetas/subtítulos quedan fijos (parallax). Cortes limpios con destello blanco suave, sin zoom de golpe.
- **UI flotante**: tarjetas blancas redondeadas con sombra suave (cronómetros, precios, medidas, checklist).
- **Tipografía**: DM Sans. Titular 800, tinta #1B2233; dato clave en azul.
- **Subtítulos**: texto tinta 800 con halo blanco suave (sin píldora, para que la maqueta se vea), centrado **sobre la línea del tercio inferior** (y = 1280 de 1920), 3–4 palabras, minúscula. Nunca pegados al borde inferior. Tarjetas y datos van por encima o por debajo de esa franja, nunca encima del subtítulo.

- **Composición**: lo importante de cada toma va por encima del tercio inferior; debajo solo piso de la maqueta y tarjetas.
- **SFX**: pocos y suaves, ~10 dB bajo la voz. render.py ya agacha los SFX cuando habla la voz (sidechain) y usa `--sfx-gain 0.6` por defecto; nada fuerte en los primeros 2 s (Bruno: al principio tapaban la voz): `tok` cuando una pieza se apoya, `pop` en tildes/cotas, whoosh corto en cada corte, `chime` solo en el dato final.

## Pendiente
- Logo y color real de OP.
- Modelo fiel de la K64 (fotos del producto).
- Optimizar el render (hoy ~1,4 s por cuadro por los desenfoques de sombra).

## Modo 3D (opcional, usado en 04 y 05)
> Por defecto los videos se hacen con la maqueta isométrica 2.5D (render ~1 min). El 3D queda disponible solo si se pide, porque tarda ~15 min por video.
- Motor: `motor/escena3d.js` + `motor/personaje3d.js` (three.js en `motor/vendor/three`, render con WebGL por software).
- Mismo lenguaje: arcilla blanca, luz suave de una sola fuente, un solo acento azul (puertas, flechas, resaltes).
- **Personaje**: arcilla, gorro de lana, buzo azul OP, pantalón topo, zapatillas blancas. Gestos: caminar, saludar, señalar, pensar, asustarse, saltar. Extras (gente) en blanco/gris para no competir con el acento.
- **Cámara en perspectiva**: dolly-in + traveling lateral en cada toma, distancia 10–17 m con FOV 30 para que entre el ancho en 9:16; lo importante por encima del tercio inferior.
- Render ~1,2 s/cuadro (un video de 25 s ≈ 15 min).

## Estilo "Plumilla OP" (elegido el 22/11/2026, para el video 06 en adelante)
Prueba de referencia: `estilo/prueba-plumilla-2/`.
- **Papel** crema `#E8E3D6`, **tinta** `#2A2826`, **acento** azul `#2456D6` (solo para el dato o el accesorio clave).
- **Tres niveles de valor**, sin mezclar:
  1. Papel limpio en lo protagonista (la abertura, el vidrio, la pared de frente).
  2. Rayado paralelo solo en medios tonos (pared en sombra, borde del cielo, piso que se desvanece, lado de luz del follaje).
  3. Negro pleno en las sombras profundas (aleros, interior del vano, alféizares, lado oscuro).
- Contornos limpios en la abertura (marco 6 px, hojas 5 px, contramarco 2 px); vidrio casi vacío, 2–3 reflejos.
- **Animación**: las líneas se trazan solas en orden; los negros se pintan con un barrido; después actúa la abertura (hojas que se corren, etc.) y aparece el acento azul.
- Render ~2 s por segundo de video.

## Logo (nuevo, 24/11/2026)
`marca/logo-op-nuevo.png` (PNG sin fondo, negro): isotipo de círculos concéntricos con punto central + "OP Sistemas". **El logo (y el isotipo) va SIEMPRE en negro o en blanco, nunca en azul ni en otro color** (regla de Bruno): negro sobre fondos claros, blanco sobre oscuros o de color (se tiñe en el render). El `marca/logo.png` anterior es solo el isotipo viejo: no usar.

## Maqueta blanca (aprobada 24/11)
Islas tipo maqueta blanca flotando sobre fondo claro, conectadas por **líneas blancas con resplandor azul suave** y puntos de luz que viajan (opción B, elegida 2/12). Productos (puerta, mueble, abertura/vidrio) en azul pleno; isotipo, etiquetas y titulares en blanco y negro, sin halos azules en el logo. Prueba: `estilo/prueba-maqueta-azul/`. Uso: red completa = presentación de marca; videos del día a día = una sola isla en primer plano. Sin 3D (motor iso.js), ~35 s de render cada 5 s.

## Noche en corte (aprobada 24/11) — ESTILO PRINCIPAL desde el 07 (2/12: "me gusta mucho más que todos los otros")
Ambiente cortado tipo maqueta sobre fondo azul noche; arranca apagado y frío, se prende una lámpara (luz cálida, multiply + screen), la cámara se acerca al producto. Paleta más rica: cálidos (madera, ámbar) contra fríos (afuera, vidrio). Cotas/etiquetas en líneas blancas finas; logo en blanco. Ideal para confort (frío, ruido, condensación). Prueba: `estilo/prueba-noche-corte/`.

### Receta del 07 (plantilla para los próximos)
- Plano secuencia sobre un departamento en corte (keyframes de cámara: escala + punto del mundo + posición en pantalla), con 1–2 cortes duros a primeros planos 2D (vaso, sección del DVH) con destello suave.
- Luz: mapa de luz a media resolución (multiply) con ambiente azul de amanecer + luces cálidas por ambiente que se prenden cuando la voz los nombra (+ click suave); resplandor screen en las lámparas.
- Partículas (vapor, aire) en screen; aire fresco = líneas blancas con resplandor azul (estilo B).
- Esquemas técnicos en 2D: fondo partido frío/cálido, rótulos DM Sans 800 + subtítulo 500.
- Subtítulos blancos con halo oscuro, palabras clave en celeste [150,192,255]. Logo blanco chico arriba a la derecha.
- Ojo con la proyección iso: objetos con el mismo (x−y) que el foco quedan delante en los primeros planos (la lámpara tapaba la ventana).

## Línea formal (desde 8/12) — público: arquitectos, ingenieros, gerentes
Bruno: "tiene que ser algo super super serio... de ahora en más el contenido tiene que ser así, super profesional".
- Portadas: foto completa (cuadro limpio renderizado sin subtítulos desde `videos/<n>/portada.html`), sin fondos desenfocados.
  Tipografía Inter Display Medium, alineada a la izquierda; arriba isotipo + "OP SISTEMAS" espaciado; abajo "N.º 07", filete corto,
  título técnico de 2 líneas y rubro en versalitas ("ABERTURAS · DVH"). Texto negro sobre cuadros claros, blanco sobre oscuros.
  Script: `portadas/hacer.py`.
- Títulos técnicos y afirmativos (no preguntas de gancho ni emojis): "Condensación en carpinterías", "Medición de vanos".
- Nada de personajes caricaturescos en piezas nuevas.

## SFX: sutiles, finos y suaves (Bruno, 8/12)
- `archivo()` ya recorta graves (<110 Hz) y agudos (>7 kHz por defecto; 4,5–6 kHz para los que brillan), con ataque y cola suaves.
- Un solo SFX protagonista por video (el del momento clave, ej. el barrido); el resto apenas se oye (ganancias 0,07–0,15).
- Videos sin voz (para subir con audio de tendencia): mezcla final con `loudnorm=I=-26:TP=-8`, no -16.
- Nada de clicks secos para textos: usar un aire suave (air-woosh-quick con agudos a 5 kHz) o nada.

## Serie "El detalle que nadie mira" (estilo tornillo) — decidido 10/12
Referencias: @autoperforantestel.ben "Cada tornillo es un agujero en tu techo" y @rafa_reyes_estructuras "Sin estas X…".
- Una sola pieza en primer plano, 3D real (three.js: metal, vidrio, sombras suaves, luz de estudio + contraluz). Prueba: `estilo/prueba-detalle-3d/`.
- Fondo: formal pero con color, nunca gris aburrido → ambientes según la historia (cielo de lluvia, atardecer con viento, noche fría).
- Acento: ROJO marca el problema (anillos, rendijas, flechas), AZUL la solución.
- Carteles: caja oscura con barra de color (roja o azul) + palabra clave grande en el tercio inferior.
- Voz: masculina grave, tono técnico-documental (no Sofía en esta serie).
- A mitad del video: botón "Seguir" animado que se toca ("Seguinos para aprender a elegir aberturas").
- Estructura: gancho sobre un detalle chico con consecuencia grande → cómo funciona → [Seguir] → el problema → la solución.

## Fondos (desde el 11 y 12)
- Gradiente infinito tipo estudio (sin horizonte), foco de luz que deriva despacio, viñeta suave (`motor/fondos.js: infinito`).
- Líneas finas que fluyen lento (`lineas`), en zonas libres de la pantalla (arriba en estudio claro, abajo en fondos oscuros).
- Granulado suave sobre todo el cuadro (`granulado`, 0.08–0.09).
- Ganchos siempre con movimiento desde el primer frame (cámara que entra/sale, piezas que se mueven). Todo en 3D.

## Datos de producto (confirmados por Bruno, 11/12)
- Vidrio que más sale: **laminado 3+3** (dos vidrios de 3 mm con lámina PVB). Priorizarlo en guiones y comparativas.
- DVH también lo trabajan, pero no es el eje.
- Desagües: hacen más de uno y también en el riel.
- Confirmado: Módena lleva burletes EPDM y ruedas con rulemán ("siempre usamos lo mejor").

## Datos de la web opsistemas.co (12/12)
- Puerta placa **línea K64**: placa de MDF melamínico 5,5 mm, marco de aluminio (Módena), **cerradura magnética**, incluye herrajes.
- A medida hasta 2,50 m de alto × 1 m de ancho (a medida cuesta más que estándar).
- Colocación: hasta 15 minutos por puerta, sin ajustes extra.
- Descuento comprando más de 5 puertas (presupuesto personalizado). Envíos solo a empresas/obras grandes; venta minorista Rosario y zona hasta Maciel.
- Aberturas: líneas Módena y Herrero (banderola, puerta ciega, corrediza, paño fijo, abatible, proyectante, puerta c/vidrio, mosquitero).
- WhatsApp +54 3476 305096 · oppuertasplaca@gmail.com · San Lorenzo.
- Dirección de guiones (12/12): problema/errores/tips → venta directa con CTA "Comentá PALABRA". Nada emotivo ni de folleto. Mezclar motion 3D + clips reales.
