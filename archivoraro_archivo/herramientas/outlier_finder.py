#!/usr/bin/env python3
"""outlier_finder.py · Detecta Shorts con muchas más visitas de lo normal en su canal.

Para cada canal calcula la mediana de visitas de sus Shorts recientes y muestra los que
la multiplican por MIN_MULTIPLICADOR o más. Instalación y clave de API: al final del archivo.
"""

import csv
import json
import logging
import os
import re
import statistics
import sys
import unicodedata
from datetime import date, datetime, timedelta, timezone

try:
    import httplib2
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
except ImportError:
    sys.exit("Falta una librería. Instálala con:  pip install google-api-python-client")

# ============================== CONFIGURACIÓN ==============================

# Se lee de la variable de entorno; si no existe, usa lo que pongas entre las comillas.
API_KEY = os.environ.get("YOUTUBE_API_KEY") or ""

# Vale el @handle, el channel_id (UC...) o la URL del canal.
CANALES = [
    "@RicksClips3000",
    "@KnoxClips7000",
    "@segmentzero",
    "@Celyxi",
    "@JapanimationCLIPS",
    "@Emuuexplains",
]

DIAS_ATRAS = 30          # Solo vídeos publicados en los últimos X días
MIN_MULTIPLICADOR = 4.0  # Mínimo de veces la mediana del canal
MAX_DURACION_SEG = 65    # Duración máxima para contar como Short
MIN_SHORTS = 5           # Con menos Shorts la mediana no es fiable: se salta el canal

# Excel en español: ";" y ",".  Excel en inglés o de México: "," y "."
SEPARADOR_CSV = ";"
DECIMAL_CSV = ","

# ===========================================================================

MOTIVOS_CUOTA = {"quotaExceeded", "dailyLimitExceeded", "rateLimitExceeded",
                 "userRateLimitExceeded", "RATE_LIMIT_EXCEEDED"}
MOTIVOS_CLAVE = {"keyInvalid", "keyExpired", "API_KEY_INVALID", "accessNotConfigured",
                 "SERVICE_DISABLED", "API_KEY_SERVICE_BLOCKED", "ipRefererBlocked",
                 "API_KEY_IP_ADDRESS_BLOCKED", "API_KEY_HTTP_REFERRER_BLOCKED"}


class CuotaAgotada(Exception):
    """No quedan unidades de la API por hoy."""


class ClaveInvalida(Exception):
    """La clave no vale o la API no está habilitada."""


class CanalOmitido(Exception):
    """Este canal no se puede analizar; se sigue con el siguiente."""


def ejecutar(peticion):
    """Lanza una petición y traduce los errores de la API a errores con sentido."""
    try:
        return peticion.execute(num_retries=3)
    except HttpError as error:
        try:
            info = json.loads(error.content)["error"]
        except (ValueError, KeyError, TypeError):
            info = {}
        detalles = info.get("errors", []) + info.get("details", [])
        motivos = {d.get("reason") for d in detalles}
        mensaje = info.get("message") or "sin detalles"
        if motivos & MOTIVOS_CUOTA or error.resp.status == 429:
            raise CuotaAgotada from None
        if motivos & MOTIVOS_CLAVE or error.resp.status == 401:
            raise ClaveInvalida(mensaje) from None
        raise CanalOmitido(f"error {error.resp.status} de la API: {mensaje}") from None
    except (httplib2.HttpLib2Error, OSError) as error:
        raise CanalOmitido(f"fallo de conexión ({type(error).__name__})") from None


def resolver_canal(youtube, referencia):
    """Convierte un @handle, un ID o una URL en (id, nombre, lista de subidas)."""
    texto = re.sub(r"^https?://(www\.|m\.)?youtube\.com/(channel/)?", "", referencia.strip())
    texto = re.split(r"[/?#]", texto)[0]
    if re.fullmatch(r"UC[\w-]{22}", texto):
        filtro = {"id": texto}
    else:
        filtro = {"forHandle": "@" + texto.lstrip("@")}

    respuesta = ejecutar(youtube.channels().list(part="snippet,contentDetails", **filtro))
    if not respuesta.get("items"):
        raise CanalOmitido("no existe ese canal en YouTube (revisa el @ o el ID)")
    canal = respuesta["items"][0]
    return (canal["id"], canal["snippet"]["title"],
            canal["contentDetails"]["relatedPlaylists"]["uploads"])


def subidas_recientes(youtube, lista_subidas, desde):
    """IDs de los vídeos publicados desde la fecha `desde`."""
    ids = []
    pagina = None
    while True:
        respuesta = ejecutar(youtube.playlistItems().list(
            part="contentDetails", playlistId=lista_subidas, maxResults=50, pageToken=pagina))
        # Los vídeos privados o borrados no traen fecha de publicación.
        fechados = [(i["contentDetails"]["videoId"], i["contentDetails"]["videoPublishedAt"])
                    for i in respuesta.get("items", [])
                    if i["contentDetails"].get("videoPublishedAt")]
        recientes = [video for video, fecha in fechados if leer_fecha(fecha) >= desde]
        ids += recientes
        pagina = respuesta.get("nextPageToken")
        # La lista va de más nuevo a más viejo: una página entera de viejos es el final.
        if not pagina or (fechados and not recientes):
            return ids


def datos_shorts(youtube, ids):
    """Título, visitas y fecha de los vídeos que duran MAX_DURACION_SEG o menos."""
    shorts = []
    for inicio in range(0, len(ids), 50):
        respuesta = ejecutar(youtube.videos().list(
            part="snippet,contentDetails,statistics", id=",".join(ids[inicio:inicio + 50])))
        for video in respuesta.get("items", []):
            segundos = duracion_segundos(video["contentDetails"].get("duration", ""))
            visitas = video.get("statistics", {}).get("viewCount")
            # Duración 0 = directo o estreno pendiente; sin viewCount = visitas ocultas.
            if visitas is None or not 0 < segundos <= MAX_DURACION_SEG:
                continue
            shorts.append({
                "titulo": video["snippet"]["title"],
                "visitas": int(visitas),
                "fecha": leer_fecha(video["snippet"]["publishedAt"]).astimezone().date(),
                "duracion": segundos,
                "url": f"https://www.youtube.com/shorts/{video['id']}",
            })
    return shorts


def buscar_outliers(canal, shorts):
    """Devuelve (mediana del canal, Shorts que la superan MIN_MULTIPLICADOR veces)."""
    if len(shorts) < MIN_SHORTS:
        raise CanalOmitido(f"solo {len(shorts)} Shorts en {DIAS_ATRAS} días "
                           f"(mínimo {MIN_SHORTS})")
    mediana = statistics.median(s["visitas"] for s in shorts)
    if mediana == 0:
        raise CanalOmitido("la mediana de visitas es 0")
    outliers = []
    for short in shorts:
        score = short["visitas"] / mediana
        if score >= MIN_MULTIPLICADOR:
            outliers.append({**short, "canal": canal, "mediana": mediana, "score": score})
    return mediana, outliers


def leer_fecha(texto):
    return datetime.fromisoformat(texto.replace("Z", "+00:00"))


def duracion_segundos(iso):
    """'PT1M5S' -> 65"""
    partes = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", iso)
    if not partes:
        return 0
    dias, horas, minutos, segundos = (int(p or 0) for p in partes.groups())
    return dias * 86400 + horas * 3600 + minutos * 60 + segundos


def miles(numero):
    return f"{numero:,.0f}".replace(",", ".")


def ajustar(texto, ancho, derecha=False):
    """Recorta y rellena a un ancho fijo; los emojis ocupan dos columnas."""
    def columnas(cadena):
        return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in cadena)

    texto = " ".join(texto.split())
    if columnas(texto) > ancho:
        while columnas(texto) > ancho - 1:
            texto = texto[:-1]
        texto += "…"
    relleno = " " * (ancho - columnas(texto))
    return relleno + texto if derecha else texto + relleno


def imprimir_tabla(outliers):
    anchos = [20, 44, 12, 12, 8, 10]
    derecha = [False, False, True, True, True, False]
    filas = [["CANAL", "TÍTULO", "VISITAS", "MEDIANA", "MULT.", "FECHA", "URL"]]
    for o in outliers:
        filas.append([o["canal"], o["titulo"], miles(o["visitas"]), miles(o["mediana"]),
                      f"{o['score']:.1f}x", o["fecha"].isoformat(), o["url"]])
    print()
    for numero, fila in enumerate(filas):
        celdas = [ajustar(c, a, d) for c, a, d in zip(fila, anchos, derecha)]
        print("  ".join(celdas + [fila[-1]]))
        if numero == 0:
            print("-" * (sum(anchos) + 2 * len(anchos) + 43))


def guardar_csv(outliers):
    def decimal(numero):
        return f"{numero:.1f}".replace(".", DECIMAL_CSV)

    def texto_seguro(texto):
        # Excel toma por fórmula lo que empieza por estos signos.
        return "'" + texto if texto.startswith(("=", "+", "-", "@")) else texto

    nombre = f"outliers_{date.today().isoformat()}.csv"
    # utf-8-sig: sin esa marca Excel estropea las tildes.
    with open(nombre, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.writer(archivo, delimiter=SEPARADOR_CSV)
        escritor.writerow(["canal", "titulo", "visitas", "mediana_canal", "multiplicador",
                           "fecha", "duracion_seg", "url"])
        for o in outliers:
            escritor.writerow([texto_seguro(o["canal"]), texto_seguro(o["titulo"]),
                               o["visitas"], decimal(o["mediana"]), decimal(o["score"]),
                               o["fecha"].isoformat(), o["duracion"], o["url"]])
    return nombre


def main():
    # Evita que un emoji en un título rompa la consola de Windows.
    sys.stdout.reconfigure(errors="replace")
    logging.getLogger("googleapiclient").setLevel(logging.ERROR)

    if not API_KEY:
        sys.exit("Falta la clave de la API. Crea la variable de entorno YOUTUBE_API_KEY "
                 "(pasos al final de este archivo).")

    youtube = build("youtube", "v3", developerKey=API_KEY, cache_discovery=False)
    desde = datetime.now(timezone.utc) - timedelta(days=DIAS_ATRAS)
    outliers = []
    vistos = set()
    incompleto = False

    print(f"Analizando {len(CANALES)} canales, últimos {DIAS_ATRAS} días, "
          f"vídeos de hasta {MAX_DURACION_SEG} s\n")
    for referencia in CANALES:
        try:
            canal_id, nombre, lista_subidas = resolver_canal(youtube, referencia)
            if canal_id in vistos:
                raise CanalOmitido("está repetido en la lista")
            vistos.add(canal_id)
            ids = subidas_recientes(youtube, lista_subidas, desde)
            shorts = datos_shorts(youtube, ids)
            mediana, encontrados = buscar_outliers(nombre, shorts)
        except CanalOmitido as motivo:
            print(f"  [omitido] {referencia}: {motivo}")
        except ClaveInvalida as motivo:
            sys.exit(f"\nLa clave no funciona o la YouTube Data API v3 no está habilitada.\n"
                     f"Google dice: {motivo}")
        except CuotaAgotada:
            print(f"  [cuota agotada] en {referencia}. Se renueva a medianoche, hora del "
                  f"Pacífico (las 9:00 en España). Resultado parcial.")
            incompleto = True
            break
        else:
            outliers += encontrados
            print(f"  [ok] {nombre}: {len(shorts)} Shorts, mediana {miles(mediana)}, "
                  f"{len(encontrados)} outliers")

    outliers.sort(key=lambda o: o["score"], reverse=True)
    if outliers:
        imprimir_tabla(outliers)
        try:
            print(f"\nGuardado en {os.path.abspath(guardar_csv(outliers))}")
        except PermissionError:
            sys.exit("\nNo se pudo guardar el CSV: ciérralo en Excel y vuelve a ejecutar.")
    else:
        # Sin CSV vacío: así no se pisa uno bueno del mismo día.
        print(f"\nNingún Short llega a {MIN_MULTIPLICADOR}x la mediana de su canal.")
    if incompleto:
        sys.exit(1)


if __name__ == "__main__":
    main()


# ============================ PUESTA EN MARCHA =============================
#
# 1) INSTALAR (Python 3.9 o superior)
#      pip install google-api-python-client
#
# 2) CLAVE GRATUITA (sin tarjeta)
#      a. Entra en https://console.cloud.google.com con tu cuenta de Google.
#      b. Arriba, en el selector de proyectos: «Proyecto nuevo» > Crear, y selecciónalo.
#      c. Menú > «APIs y servicios» > «Biblioteca» > busca «YouTube Data API v3» > Habilitar.
#      d. «APIs y servicios» > «Credenciales» > «Crear credenciales» > «Clave de API».
#         En las restricciones de API elige solo «YouTube Data API v3».
#      e. Copia la clave. No la subas a GitHub ni la compartas.
#
# 3) EJECUTAR
#      Windows (PowerShell):
#        $env:YOUTUBE_API_KEY = "TU_CLAVE"
#        python outlier_finder.py
#      Mac / Linux:
#        export YOUTUBE_API_KEY="TU_CLAVE"
#        python3 outlier_finder.py
#
# CUOTA: la gratuita es de 10.000 unidades al día. Cada canal gasta unas 3 (algo más si
# publica más de 50 vídeos en el periodo).
