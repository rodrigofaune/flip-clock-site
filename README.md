# Flip Clock + Clima para iPad (iOS 9.3.5)

Reloj de escritorio / velador tipo **flip clock** autocontenido en un único `index.html`, diseñado específicamente para ser compatible con **Safari en iOS 9.3.5** (iPad de 32 bits, sin jailbreak ni dependencias externas).

## Características

- **JavaScript 100% ES5**: `var`, `function() {}`, `setInterval`, `XMLHttpRequest` (sin `fetch`, `const`/`let`, arrow functions ni sintaxis ES6+).
- **CSS compatible con WebKit de iOS 9**: prefijos `-webkit-`, sin CSS Grid ni CSS custom properties.
- **Reloj autónomo**: sigue funcionando normalmente aunque falle la red o la API de clima.
- **Clima con Open-Meteo**: GitHub Actions consulta Open-Meteo cada 20 minutos y publica `weather.json`; la página solo muestra ese archivo y lo vuelve a leer cada 20 minutos. Los datos con más de una hora se marcan como desactualizados.
- **Modo velador**: formato 12h/24h, °C/°F y modo Noche (pantalla casi negra) automático entre las 22:30 y las 7:30, según la hora local, con opción de anulación manual hasta el siguiente cambio programado.

## Despliegue

1. Activa GitHub Pages en **Settings > Pages** para servir el repositorio.
2. Deja activo el workflow **Update Weather JSON** en GitHub Actions. Se ejecuta cada 20 minutos y publica el resultado en `weather.json`; también se puede iniciar manualmente con **Run workflow**.
3. Abre `https://<usuario>.github.io/<repo>/` en Safari del iPad.

> El navegador del iPad no se conecta a Open-Meteo: solo descarga el `weather.json` publicado junto con la página.

## Configuración recomendada en el iPad

1. En Safari, toca el botón **Compartir** y selecciona **Agregar a pantalla de inicio**.
2. Abre la app desde el icono creado para usarla a pantalla completa.
3. Ve a **Ajustes > General > Bloqueo automático > Nunca** y mantén el iPad conectado a la corriente.

## URL Github Pages

https://rodrigofaune.github.io/flip-clock-site/
