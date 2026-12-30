# Radar: por dónde seguir (30-12-2026)
Hecho y probado: `radar.py` (mirar, analizar, copias, informe), 131 canales vigilados, filtro de nicho, tarea diaria «Radar de ideas» a las 10:46 de Madrid.
Falta, por orden:
1. **Comprobar la primera tarea diaria** (31-12, 10:46). Sin el repositorio añadido en https://claude.ai/code/routines/trig_01NLxEa9Bv95f76i9eVYmJ5s puede fallar: preguntar al usuario si lo ha puesto.
2. **Búsqueda de verdad en todo YouTube.** Las búsquedas por la web se cortan (429) a las 3-5 seguidas. La vía buena es la API oficial (YouTube Data API v3, gratis con límite diario): filtra por fecha, visitas y duración. Necesita una clave de Google con esa API activada, para el host www.googleapis.com, cabecera X-Goog-Api-Key. Explicárselo fácil y pedirla con el formulario seguro (request_credential), NUNCA por el chat. Después, añadir a `radar.py` un paso que busque los Shorts en inglés más vistos de los últimos 7 y 30 días con las frases de `busquedas.txt`.
3. **Más canales del nicho** (cárceles, atracos, policías): sembrar con `sembrar.py ID` los que salgan de esas búsquedas y quitar los que no son de lo nuestro.
4. **Repasar el filtro con ejemplos ya juzgados por él:** tienen que pasar 8S33JTpQq24 (barrotes), u6CeN9218iQ (camión), CL6H1IlZ3v8 (puerta) y 9RAOG4Szx0o (postes); y no pasar kqYyYJOALz8 (gasolina) ni DlWFs3HNtSE (oficina).
5. Avisos de «está subiendo» para pillar las historias antes de que las copien en español.
