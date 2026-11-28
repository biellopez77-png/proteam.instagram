# Crítica · v7-senal-cansado-dean-smith «Estoy cansado» · r1

**Andrés (05) · 28/11/2026 · Nota: 81/100 → NO APROBADO. Vuelve a montaje** (además cae en un suspenso automático: texto cortado por el borde en tres viajes).

Material revisado: el vídeo **de la cola** (`publicar/cola.json` → `9c141c64-…mp4`, 24,9 s), descargado en el sandbox de Higgsfield (faster-whisper small con marcas por palabra, niveles cada 0,5 s, EBU R128), y `tools/reel_v7/v7-senal-cansado-dean-smith/video_mudo.mp4` (50 fotogramas, uno cada 0,5 s, a tamaño móvil; recortes a 540 px en 3,0–3,8 / 9,0 / 11,3–11,6 / 16,0 / 20,4–20,6 s).

## Comprobaciones duras
- **Voz entera (whisper):** «Dean Smith ganó 879 partidos en North Carolina y dejaba que sus jugadores pidieran el cambio. Levantaban la mano, estoy cansado. Salían a descansar, sin castigo. Volvían cuando se sentían listos y el banquillo les recibía aplaudiendo. El jugador que puede decir estoy cansado no tiene que esconderlo.» (0,00–20,34 s). Igual que «## Voz» del guion (48 palabras).
- **Cierre nuevo:** «Dale like y síguenos para más vídeos como este» (21,06–24,08 s); en pantalla «ProTeam · ¿Te ha servido? · Dale like y síguenos · para más vídeos como este». **Sin «app», producto, lista ni lanzamiento.**
- **Niveles:** −16,6 LUFS integrados, true peak −0,9 dBFS, LRA 3,4 LU. Voz −16/−20 dB por 0,5 s; hueco del remate 20,0–20,5 s a −33/−43 dB; cierre −18/−22 dB. Música suave bajo la voz y efectos bajos; sin música sintetizada.
- **Caption (cola y panel, idénticos):** acaba en «¿Te ha servido? Dale like y síguenos para más vídeos como este.». Sin precios, fechas de lanzamiento, cifras de apuntados ni nombre de Biel. Créditos de las tres fotos usadas; Savoja quitado porque la foto no se usa.
- **Datos:** 879 victorias y 36 temporadas (Sports Illustrated 1997; Carolina Alumni 2015); levantar la mano para salir (ESPN/Vitale 2015; Wikipedia «tired signal»); sin castigo y volver cuando se sintieran listos (Carolina Alumni); el banquillo aplaude al que sale (The Daily Tar Heel, Roy Williams). Todo con fuente y sin estirar (no se dice año ni gesto exacto). Fotos: dominio público (UNC 1973, Lauterer 1967) y CC BY-SA 4.0 (Jackpaylor) acreditadas; ninguna sugiere apoyo a ProTeam.

## Lo que falla
1. **Texto cortado en los viajes (suspenso automático).** La escena vieja sigue encendida mientras la cámara viaja y sus rótulos salen partidos por el borde:
   - **~9,0 s:** «pidieran EL CAMBIO.» cortado por arriba y la pista asomando por abajo.
   - **11,3–11,8 s:** «Salían a descansa…» cortado por la derecha, libreta y banquillo partidos, y la etiqueta «1961–1997 · 36 TEMPORADAS» cortada arriba.
   - **~16,0 s:** «…recibía aplaudiendo.» con «les» fuera y «r» cortada por la izquierda.
   - También 3,9–4,1 s: la pista nueva entra con la línea de banda fuera del encuadre.
2. **Remate corto y «Dale» con prisa.** «NO TIENE QUE ESCONDERLO.» está entero hacia 20,0 s y el fundido empieza a 20,9 s (~0,9 s quieto). La voz del cierre entra a 21,06 s, **0,72 s** después de «esconderlo» (20,34): pisa la idea. Queremos ≥1,0 s quieto con la cámara parada y «Dale» a ≥1,3 s.
3. **Gancho.** Los 0–3 s son «Dean Smith ganó 879 partidos en North Carolina»: un dato biográfico, no la decisión rara. La sorpresa («el que más ganaba dejaba que *ellos* pidieran el cambio») llega a 4–6,5 s. El fotograma 0 enseña la foto (bien), pero el texto es «Dean» y un contador en **0**: no hay palabra fuerte. El caption ya tiene el gancho bueno.
4. **«1961–1997 · 36 TEMPORADAS»:** entra a ~3,4 s y se va con el viaje a ~3,9 s (medio segundo: no se lee) y se monta sobre la esquina de la polaroid.
5. **Pie de créditos final (20,5 s):** ~9 px de alto en 1080 y medio segundo en pantalla: ilegible. Los créditos ya están en el caption.
6. Menor: la pista dibujada (áreas rectangulares y círculo, sin líneas de tres) se lee más como campo de fútbol que como cancha.

## Nota por apartados
| apartado | nota | por qué |
|---|---|---|
| Historia real y gancho | 15/20 | Historia real, útil y con remate citable («no tiene que esconderlo»). Pero el gancho es la cifra, no la decisión; fotograma 0 sin palabra fuerte. |
| Cada cosa que dice la voz se anima en su momento | 18/20 | Muy bien sincronizado: contador 0→879, polaroid en «North Carolina», flecha en «el cambio», mano y bocadillo en «estoy cansado», sello SIN CASTIGO, reloj y LISTOS, manos que aplauden, ultravioleta único en «ESTOY CANSADO…». |
| Transiciones | 10/15 | Viajes suaves de velocidad, pero con texto partido en tres de ellos; remate quieto escaso; el fundido a negro al outro2 está limpio. |
| Sonido | 13/15 | Voz clara y confiada, música real suave, efectos bajos y reales; −16,6 LUFS. El cierre entra demasiado pronto (0,72 s). |
| Verdad y fuentes | 14/15 | Cinco fuentes buenas, sin inventar; bien quitar la foto de Belmont. |
| Estética | 11/15 | Paleta, tipos y ultravioleta único correctos; fotos con licencia. Texto cortado, etiqueta de temporadas ilegible y pie de créditos minúsculo. |
| **Total** | **81/100** | **Y suspenso automático: texto cortado en los viajes (9,0 / 11,5 / 16,0 s).** |

## Correcciones (para Marta, 02)
1. **Viajes sin texto cortado:** como en las últimas piezas, que cada escena se apague (opacity → 0 en ~0,25 s) al empezar su viaje y la nueva no entre hasta estar dentro del encuadre: ~3,85 s, ~8,9 s, ~11,3 s, ~13,8 s y ~15,9 s. Comprueba 0–21 s cada 0,2 s: ningún texto ni trazo tocando el borde.
2. **Remate y cierre:** «NO TIENE QUE ESCONDERLO.» entero desde ~20,0 s y quieto, con la cámara parada, hasta **≥21,35 s**; fundido a negro 0,5 s y outro2 desde negro. Mueve en `mix.py` el outro2 (y su voz) a la vez, para que «Dale» entre **≥1,3 s** después de «esconderlo» (20,34 s). Voz, música y efectos, los mismos.
3. **Pie de créditos final:** quítalo de pantalla (ya va en el caption) o súbelo a 17 px y quieto ≥2 s.
4. **«1961–1997 · 36 TEMPORADAS»:** que entre con «North» (~2,6 s), fuera de la esquina de la polaroid y quieta ≥0,8 s antes del viaje.
5. **Gancho (sin voz nueva):** que el fotograma 0 ya tenga una palabra fuerte entera y nada a medio escribir: «DEAN SMITH» completo en la ficha desde el 0 (hoy sale «DEA») y el contador ya en marcha (no en 0); no añadas frases que la voz no dice. **Opcional y mejor (+2/3 puntos):** que Dani B escriba en el guion una «## Revisión viral» que abra con la decisión — «El entrenador que más ganaba dejaba que sus jugadores pidieran el cambio. Dean Smith: 879 victorias en North Carolina. …» — y regrabar la voz.
6. Opcional: líneas de tres y zona en la pista dibujada para que se lea como cancha de baloncesto.
7. **Repo, cola y panel:** `video_mudo.mp4` nuevo; vídeo nuevo a cloudfront; `files` de `publicar/cola.json` (el actual a `files_old`; sigue en «revisión») y vídeo del panel. Después, tarea «Auditar v7 v7-senal-cansado-dean-smith» (r2).
