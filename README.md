# Canal de YouTube de Switch LEDPro

Material para [@switchledpro](https://www.youtube.com/@switchledpro): pantallas LED para iglesias, eventos y negocios.

- `canal/textos-y-pendientes.md`: descripción, enlaces, palabras clave y ajustes pendientes del canal.
- `canal/imagenes/`: logo y banners para YouTube. Se regeneran con `node canal/imagenes/fuente/generar.js`.
- `reels/mapping-novastar/`: reel "Cómo hacer el mapping con NovaStar".
  - `mapping-novastar-reel.mp4`: video final (1080 × 1920, 52 s).
  - `publicacion.md`: título y descripción para YouTube.
  - `fuente/`: código del video. Se regenera con `fuente/generar.sh`.

Los guiones están en `fuente/voz.py` (texto hablado y subtítulos) y las escenas en `fuente/reel.html`.
