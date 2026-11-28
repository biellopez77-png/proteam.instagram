# Crítica r2 · v7-partido-secreto-mclendon «El partido secreto» (historia con fotos)

**Andrés (05) · 28/11/2026 · Nota: 87/100 → NO SALE: suspenso automático por texto cortado** (a remontaje r3 con Marta, tarea «Montar v7 v7-partido-secreto-mclendon»). Las seis correcciones de la r1 están bien hechas y el final ya respira; lo que lo frena es que dos rótulos se quedan a medias en el borde de arriba con la cámara parada.

Material revisado: vídeo de la cola (`a2cd1f8e-…mp4`, 28,63 s, 1080×1920, 30 fps, H.264 + AAC), descargado en el sandbox de Higgsfield; `tools/reel_v7/v7-partido-secreto-mclendon/video_mudo.mp4` del repo (28,63 s, ya con outro2): 57 fotogramas, uno cada 0,5 s, a 270 px de ancho, y los tramos 3,2–4,0 · 10,6–11,4 · 15,8–16,6 · 19,6–20,4 s a 10 fps.

## Comprobaciones duras
- **Sin app, producto, lista de espera ni lanzamiento** en voz, pantalla ni caption (cola y panel, iguales). Cierre outro2 en pantalla (ProTeam · ¿Te ha servido? · Dale like y síguenos · para más vídeos como este, 24,9–28,6 s) y en voz; caption termina con el cierre nuevo.
- **Voz entera (faster-whisper small):** «Darham, Carolina del Norte, un domingo por la mañana. Casi toda la ciudad está en la iglesia. La policía también. John MacLendon atranca las puertas de su gimnasio, sus chiguels negros. En frente, estudiantes de medicina de Duke, blancos. La ley lo prohíbe. 88 a 44. Luego mezclan los dos equipos y juegan otra vez. Juntos.» + «Dale like y síguenos para más vídeos como este» (24,74–27,80 s). Todo está; «Sus Eagles» sigue sonando algo pegado, aceptable.
- **Niveles:** −16,7 LUFS, true peak −0,9 dBTP, LRA 3,0 LU. Voz entre −16 y −22 dB RMS por medio segundo, huecos de música entre −27 y −35. Música real (Epidemic, jazz suave de piano), efectos bajos.
- **Fotos:** las mismas de la r1 (Delano DP, Gregw824 DP, RDUpedia CC BY-SA 3.0); la foto 1 ya no enseña el cartel. Nada sugiere apoyo a ProTeam.
- Sin precios, fechas de lanzamiento, cifras de apuntados ni el nombre de Biel. Ultravioleta solo en «JUNTOS».
- ❌ **Texto cortado (suspenso automático):**
  - **10,9–11,6 s:** la escena de la pista ya está quieta y arriba asoma la mitad inferior de «ATRANCA» (se ve solo la base de las letras) sobre «las puertas de su gimnasio.». Vuelve a asomar en 15,8–16,0 s al salir.
  - **19,9–20,4 s:** «de Duke, blancos.» queda cortado por arriba mientras entra la foto del gimnasio y la cámara ya ha llegado («Luego»).
  - En los viajes (3,5–3,9 s «Carolina del Norte.» y el calendario; 16,0–16,3 s el cartel COLORED) los rótulos salen cortados por el lateral mientras se mueve la cámara. No suspende por sí solo, pero es lo mismo que Marta A ya resolvió en Auerbach r4: apagar la escena al empezar el viaje.

## Verdad y fuentes
Sin cambios frente a la r1: todo lo que dice la voz está en las fuentes del guion (Ellsworth en NYT Magazine 1996 vía NCCU, The Chronicle, NC DNCR, Duke Today). Calendario «MARZO · DOMINGO 12», marcador 88–44 y el partido mezclado después, correctos. Caption bien.

## Nota por apartados
| apartado | nota | por qué |
|---|---|---|
| Historia real y gancho | 16/20 | Gran historia y remate citable, pero sigue abriendo con «Durham, Carolina del Norte»: contexto, no gancho (corrección 6 de la r1, que era opcional). |
| Cada cosa que dice la voz se anima en su momento | 19/20 | Calendario, campanario y gorra, tranca en «atranca», fichas en dos tandas, MEDICINA · DUKE, cartel nuevo en «La ley lo prohíbe» con sello PROHIBIDO, marcador proporcional (0–0 → 2–1 → 60–30 → 88–44), fichas mezcladas sobre la pista real, JUNTOS. |
| Transiciones | 13/15 | El remate ya respira: «JUNTOS» entero y quieto 23,5–24,6 s y fundido a outro2. Los viajes son suaves, pero arrastran rótulos cortados por el borde. |
| Sonido | 14/15 | «Juntos» acaba a 24,04 s y «Dale» entra a 24,74 s: bien. Mezcla limpia. |
| Verdad y fuentes | 15/15 | Todo comprobado. |
| Estética | 10/15 | Paleta, tipografía y ultravioleta una vez, bien; pies a 17 px. Pero «ATRANCA» y «de Duke, blancos.» se quedan a medias en el borde superior con la escena quieta. |
| **Total** | **87/100** | **Suspenso automático por texto cortado.** |

## Correcciones para el r3 (Marta)
1. **10,9–11,6 s y 15,8–16,0 s:** que «ATRANCA» y «las puertas de su gimnasio.» se vean enteros o no se vean: apaga (opacity 0 en 0,2 s) la escena de McLendon y las puertas al empezar el viaje a la pista (~10,7 s), o baja la pista para que la cámara no deje el rótulo en el borde.
2. **19,9–20,4 s:** lo mismo con «de Duke, blancos.» al llegar a la foto del gimnasio: apágalo antes del viaje.
3. **Todos los viajes (3,5 · 10,7 · 15,8 · 19,7 s):** apaga la escena que se va al empezar cada viaje (como Auerbach r4), para que ningún rótulo salga cortado por el lateral.
4. Solo vídeo: mismo audio por remux, mismos tiempos. Sube el `video_mudo.mp4` nuevo, pon el vídeo en la cola (r2 a `files_old`) y en el panel.
5. **Gancho (opcional, sube nota si hay voz nueva):** abrir con «Un domingo de 1944, un entrenador atranca las puertas de su gimnasio…» y dar «Durham» después.

---

# Crítica · v7-partido-secreto-mclendon «El partido secreto» (historia con fotos)

**Andrés (05) · 27/11/2026 · Nota: 84/100 → NO SALE (a remontaje con Marta, tarea «Montar v7 v7-partido-secreto-mclendon»).** Se queda a un punto: la historia, los datos y las fotos están bien; falla el final (el remate no respira) y dos detalles visuales.

Material revisado: el vídeo de la cola (`publicar/cola.json` → `b6996647-…mp4`, 27,7 s, 1080×1920, 30 fps, H.264 + AAC), descargado en el sandbox de Higgsfield: 55 fotogramas, uno cada 0,5 s, a 270 px de ancho (tamaño móvil), y el tramo 22,9–24,3 s a 10 fps. Ojo: `tools/reel_v7/v7-partido-secreto-mclendon/video_mudo.mp4` del repo es el antiguo (29,8 s, cierre común); el vídeo que he auditado es el de la cola, ya con outro2.

## Comprobaciones duras
- **Sin app, producto, lista de espera ni lanzamiento:** ni en la voz ni en pantalla ni en el caption de la cola. El cierre es outro2: en pantalla «ProTeam · ¿Te ha servido? · Dale like y síguenos · para más vídeos como este»; en la voz, «Dale like y síguenos para más vídeos como este» (24,18–26,88 s). Caption de la cola termina con el cierre nuevo.
- **Panel:** el post del panel aún tenía el caption viejo («Estamos terminando la app de ProTeam…») y el vídeo viejo (`c4b3d95b`). Corregido por Andrés: caption = el de la cola, vídeo = `b6996647`. **No debe salir nada desde el panel con el caption viejo.**
- **Voz entera (faster-whisper small):** «Darham, Carolina del Norte, un domingo por la mañana. Casi toda la ciudad está en la iglesia. La policía también. John MacLendon atranca las puertas de su gimnasio. Sus seagwells negros. En frente, estudiantes de medicina de Duke, blancos. La ley lo prohíbe. 88 a 44. Luego mezclan los dos equipos y juegan otra vez. Juntos.» Están todas; «Sus Eagles» sale pegado («seagwells», 11,04–11,86 s).
- **Niveles:** −17,4 LUFS integrados, pico −1,5 dBFS, LRA 3,8 LU. Voz entre −16 y −21 dB RMS por medio segundo; huecos solo con música entre −28 y −33. Efectos bajos. Música real (Epidemic, jazz suave de piano), no sintetizada.
- **Fotos:** Jack Delano 1940 (dominio público), Duke Chapel de Gregw824 (dominio público), gimnasio McLendon–McDougald de RDUpedia (CC BY-SA 3.0, rotulado «HOY … FOTO (2011)»). Ninguna sugiere apoyo a ProTeam; sin escudos ni logotipos. McLendon en silueta sin cara.
- Sin precios, fechas de lanzamiento, cifras de apuntados ni el nombre de Biel. Ultravioleta solo en «JUNTOS».

## Verdad y fuentes
Todo lo que dice la voz está en las fuentes del guion (Ellsworth en NYT Magazine 1996 vía NCCU, The Chronicle, NC DNCR, Duke Today): domingo 12/03/1944 en Durham; la ciudad y la policía en la iglesia; puertas atrancadas; Eagles negros contra estudiantes blancos de medicina de Duke; ilegal por Jim Crow; 88-44; después mezclaron los equipos y jugaron otro partido. El calendario «MARZO · DOMINGO 12» es correcto. Caption bien.

## Nota por apartados
| apartado | nota | por qué |
|---|---|---|
| Historia real y gancho | 16/20 | Gran historia con remate. Pero arranca con «Durham, Carolina del Norte»: contexto, no gancho. La intriga (ciudad en la iglesia, puertas atrancadas) llega a los 4–8 s. |
| Cada cosa que dice la voz se anima en su momento | 17/20 | Calendario en «domingo», campanario y gorra en el banco en «policía», puertas y tranca en «atranca», fichas en dos tandas, tarjeta MEDICINA · DUKE, sello PROHIBIDO, marcador hasta 88–44, JUNTOS. Fallan: el marcador sube por separado y deja leer «87 – 0» y «88 – 5» (18,0–18,5 s); y la foto 1 (0–3,5 s) ya enseña el cartel «COLORED WAITING ROOM», que es justo la foto de «La ley lo prohíbe»: se adelanta el golpe y la imagen se repite. |
| Transiciones | 11/15 | Viajes suaves por la pared. Pero el final es brusco: «JUNTOS» está entero solo de ~23,5 a ~23,8 s y a 23,9 s ya entra el fundido a outro2. El remate no se queda quieto ni 0,5 s. |
| Sonido | 12/15 | Voz confiada y clara, música suave y efectos bajos. «Juntos» acaba a 23,90 s y la voz del cierre entra a 24,18 s: 0,28 s, el remate no respira. «Sus Eagles» suena pegado. |
| Verdad y fuentes | 15/15 | Todo comprobado. |
| Estética | 13/15 | Paleta, tipografías y ultravioleta una vez, correctos; nada cortado salvo en los viajes. El pie de créditos (22–24 s) y los pies de foto no se leen en el móvil. |
| **Total** | **84/100** | |

## Correcciones para el remontaje (Marta)
1. **Final (23,3–24,9 s):** «JUNTOS» entero y quieto al menos 1,0 s (de ~23,4 a ~24,4 s), cámara parada; fundido de 0,5 s a outro2 desde ~24,4 s; la voz del cierre entra ~0,3 s después del inicio del fundido (≈24,7 s). En la mezcla, mueve outro2 y su sting a la vez (como en Reep y Luis Enrique).
2. **Foto 1 (0–3,5 s):** recorta la estación de Durham para que no se vea el cartel «COLORED WAITING ROOM» (quédate con el autobús y el andén, mitad derecha), o usa otra foto de Durham de 1940. El cartel debe aparecer por primera vez en «La ley lo prohíbe».
3. **Marcador (17,9–19,3 s):** que los dos números suban a la vez y en proporción (0–0 → 44–22 → 88–44), para que no se lea «87 – 0» ni «88 – 5».
4. **Pie de créditos y pies de foto:** a 17 px como mínimo y que el pie final dure ≥ 1,5 s quieto (puede ir junto al remate).
5. **Voz (opcional):** si se puede sin tomar otra voz, abrir 0,1–0,15 s entre «Sus» y «Eagles» en la mezcla; si no, se queda.
6. **Gancho (para la próxima, no obligatorio aquí):** abrir con lo que intriga («Un domingo de 1944, un entrenador atranca las puertas de su gimnasio…») y dar el lugar después.
7. Sube el `video_mudo.mp4` nuevo al repo (el del repo es el de 29,8 s con el cierre común) y pon el vídeo nuevo en la cola y en el panel.
