# Link de descarga app Red MAS + QR

## Qué es
Una página web estática (sin servidor ni base de datos) que detecta el celular:
- **Android** → redirige a Google Play: https://play.google.com/store/apps/details?id=com.tarjetaredmas
- **iPhone/iPad** → redirige a App Store: https://apps.apple.com/ar/app/redmas/id1383719601
- **PC** → muestra el logo y dos botones (Google Play / App Store)

Reemplaza al link pago `qrly.org/bX9DNA` (vence). Hoy está publicada en https://evillarrumaos.github.io/redmas-app/

## Archivos a publicar (solo estos 2, en la misma carpeta)
- `index.html` — la página (la detección está en el `<script>` del `<head>`; los links de tiendas en las variables `ANDROID` e `IOS`)
- `logo.png` — logo Red MAS (verde #018b74)

## Cómo publicarla en el sitio institucional
1. Subir `index.html` y `logo.png` a una carpeta del sitio, por ejemplo `https://www.redmercosur.com/app/`
   (cualquier hosting sirve: Apache, IIS, Nginx, WordPress como archivo, etc. Es HTML estático).
2. Abrir el link desde una PC: tiene que verse el logo y los dos botones.
3. Abrirlo desde un Android y un iPhone: tiene que ir directo a la tienda.

Alternativa sin subir archivos: configurar en el sitio una redirección del link institucional
(ej. `redmercosur.com/app`) hacia `https://evillarrumaos.github.io/redmas-app/`.

## Regenerar el QR con el link nuevo
El QR **contiene el link**, así que si cambia el link hay que generar el QR de nuevo **antes de imprimir**.
1. En `generar_qr.py` cambiar la línea `URL="https://evillarrumaos.github.io/redmas-app/"` por el link institucional.
2. Ejecutar: `python generar_qr.py` (requiere `pip install qrcode pillow`; usa la fuente de Windows Arial Rounded MT Bold).
3. Sale `QR descarga app.png` (1470×1470 px, corrección de errores alta, logo verde con letras blancas al centro) y `logo.png`.

Recomendación: usar un link corto y estable (ej. `redmercosur.com/app`) que nunca cambie;
si después cambian las tiendas, se edita la página y el QR impreso sigue sirviendo.
