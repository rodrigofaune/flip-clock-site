# Flip Clock + Clima para iPad (iOS 9.3.5)

Reloj de escritorio / velador tipo **flip clock** autocontenido en un único `index.html`, diseñado específicamente para ser compatible con **Safari en iOS 9.3.5** (iPad de 32 bits, sin jailbreak ni dependencias externas).

## Características

- **JavaScript 100% ES5**: `var`, `function() {}`, `setInterval`, `XMLHttpRequest` (sin `fetch`, `const`/`let`, arrow functions ni sintaxis ES6+).
- **CSS compatible con WebKit de iOS 9**: prefijos `-webkit-`, sin CSS Grid ni CSS custom properties.
- **Reloj autónomo**: sigue funcionando normalmente aunque falle la red o la API de clima.
- **Clima con Open-Meteo**: temperatura actual, viento en km/h y pronóstico para mañana; actualización cada 20 minutos, caché en `localStorage` (con manejo seguro de excepciones) y soporte opcional de proxy HTTP local.
- **Modo velador**: formato 12h/24h, °C/°F y modo Noche (pantalla casi negra) automático entre las 22:30 y las 7:30, según la hora local, con opción de anulación manual hasta el siguiente cambio programado.

## Despliegue

### Opción A: GitHub Pages (estático)
1. Sube `index.html` a un repositorio público en GitHub.
2. Activa GitHub Pages en **Settings > Pages**.
3. Abre `https://<usuario>.github.io/<repo>/` en Safari del iPad.

> **Nota sobre TLS en iOS 9.3.5**: Si Safari muestra pantalla en blanco o error de conexión segura con GitHub Pages o con `api.open-meteo.com`, usa la Opción B.

### Opción B: Puente HTTP local en la misma red Wi-Fi (contingencia TLS)
Ejecuta el servidor incluido (sin dependencias externas, solo Python 3):

```bash
python3 server.py 8080
```

1. En el iPad, abre Safari y navega a `http://<IP-LOCAL-DE-TU-EQUIPO>:8080`.
2. Si el clima directo por HTTPS falla en el iPad, toca **Ajustes** en la esquina superior derecha y en **Endpoint / Proxy local opcional** escribe `/api/weather` y guarda.

## Configuración recomendada en el iPad

1. En Safari, toca el botón **Compartir** y selecciona **Agregar a pantalla de inicio**.
2. Abre la app desde el icono creado para usarla a pantalla completa.
3. Ve a **Ajustes > General > Bloqueo automático > Nunca** y mantén el iPad conectado a la corriente.
