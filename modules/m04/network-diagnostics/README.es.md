# Diagnóstico básico de red

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar indicadores locales de red sin cambiar configuraciones

## Prerrequisitos

[Información del sistema y recursos](../system-info/README.es.md)

## Conceptos

Interfaz puede tener varias direcciones. Loopback permanece en host local; socket escuchando no prueba servicio remoto funcionando. Puerto es endpoint de transporte, no identidad aplicación. DNS resuelve nombres; ninguna resolución o contacto externo necesario en lección.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

Use solo registros ficticios, sin enumerar interfaces reales: interfaz lo, dirección 127.0.0.1, endpoint 127.0.0.1:49152, estado LISTEN; interfaz sample0, dirección 192.0.2.10, endpoint 192.0.2.10:49153, estado LISTEN. Última es dirección ficticia de documentación, nunca objetivo. Tercer registro CLOSED no tiene listener. Interprete cada en texto.

Ilustraciones comandos solo lectura, no comandos a ejecutar aquí: Linux `ip addr show dev lo` y `ss -ltn`; macOS `ifconfig lo0` y `netstat -an`; Windows CMD `ipconfig` y `netstat -an`; PowerShell 5.1/7 `Get-NetIPAddress` y `Get-NetTCPConnection` (disponibilidad varía SO/módulos). ip/ss Linux no son sintaxis macOS; flags/salida netstat Windows/BSD difieren. Comandos pueden revelar interfaces y conexiones reales. No ejecute inventarios sin filtro en actividad.

Para experimento local supervisado futuro, especificación exige servidor propio vinculado explícitamente a `127.0.0.1` o `::1` numérico, puerto efímero SO, conexión acotada con marcador ficticio exacto, confirmación direcciones peer/bind y cierre ambos sockets. No use listener existente, adivine puerto, vincule todas interfaces ni haga experimento real sin supervisor. Interpretación offline de lección no es experimento socket probado.

## Resultados esperados

Primer registro ficticio escucha loopback; segundo dirección ficticia no loopback, no permiso contacto; tercero sin listener. LISTEN solo no prueba intercambio exitoso. Payload local supervisado coincidente probaría solo ese intercambio local, no DNS, Internet ni política firewall.

## Errores comunes

No iguale IP a identidad, LISTEN a alcance remoto ni conexión local a salud Internet. No suponga columnas o disponibilidad iguales Linux, macOS y Windows. Nunca trate direcciones documentación como objetivos.

## Seguridad

Sin ping hosts públicos, DNS, escaneos puertos, conexión a procesos ajenos, cambios adaptador/firewall ni bind wildcard. Sin IP crudo, inventario puertos o lista conexiones en informes. Solo datos ficticios, salvo supervisión loopback propia futura aprobada según especificación; sin elevación.

## Actividad guiada

Clasifique tres registros como loopback, no loopback o sin listener. Explique qué intercambio local propio adicional demostraría y qué no. Registre solo clasificaciones ficticias.

## Resumen

Interprete indicadores locales sin cambiar configuración; evidencia ficticia y observación loopback verificada son distintas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Información del sistema y recursos](../system-info/README.es.md) · [Siguiente: Diagnóstico de errores](../error-diagnostics/README.es.md)
