# Permisos y acceso

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar permisos Unix y conceptos de acceso Windows

## Prerrequisitos

[Finalización de procesos desechables](../stop-process/README.es.md)

## Conceptos

Modos POSIX describen bits lectura/escritura/ejecución de dueño, grupo y otros; ejecución en directorio significa recorrido. umask limita permisos iniciales, no modos existentes. Atributos Windows como ReadOnly son separados de entradas ACL y acceso efectivo; ACL lista reglas, token real y herencia influyen acceso. Modo o atributo solo no prueba denegación.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

Cree note.txt ficticio ausente con editor en nuevo espacio verificado. Compruebe regular, enlace único, propio de cuenta entrenamiento, todos padres directorios ordinarios, sin symlink/junction/reparse point, registre privadamente metadatos y bytes iniciales. Si identidad, link count o confinamiento no verificables, no cambie; use ejemplo ficticio.

Linux Bash usa `stat -c '%a %h %d %i' note.txt`; macOS Bash/Zsh usa `stat -f '%Lp %l %d %i' note.txt`; ambos pueden usar `ls -ld note.txt`. Campos son modo, link count, dispositivo, inode en ese orden. Confirme modo exacto 600, link count 1 y mismo dispositivo/inode en cada comprobación; si modo inicial difiere, no cambie para ejercicio. Solo en esas condiciones, `chmod u-w note.txt`, inspeccione 400 esperado, compruebe bytes intactos, luego `chmod u+w note.txt` y confirme 600 original e identidad. Si divergencia o sustitución, pare; no restaure otro archivo a ciegas.

CMD: `attrib note.txt` y `icacls note.txt` son inspección solo lectura (icacls sin opciones de modificación). PowerShell 5.1/7: `Get-Item -LiteralPath 'note.txt' -Force` y `Get-Acl -LiteralPath 'note.txt'` en mismo fixture, ACL solo lectura. `fsutil hardlink list note.txt` puede ayudar inspección link count solo si disponible sin elevación; un nombre listado no prueba confinamiento padres ni identidad estable. LinkType vacío insuficiente. Demostración reversible atributo Windows, solo con identidad regular enlace único verificada independientemente, ReadOnly=false inicial y ACL intacta: `attrib +r note.txt`, compruebe ReadOnly=true y misma identidad, luego `attrib -r note.txt` y confirme ReadOnly=false y bytes/ACL intactos. Misma herramienta atributo puede invocarse desde ambos PowerShell con ruta sistema verificada. Si comprobaciones inviables, no cambie nada. Restaure solo mientras identidad probada; nunca eleve ni cambie ACL para rescatar limpieza.

Traza POSIX ficticia: mismo inode, link count 1, 600 a 400 a 600. Windows ficticia: mismo archivo, ReadOnly false a true a false, ACL intacta.

## Resultados esperados

Modos POSIX esperados 600, 400, 600; solo bit escritura dueño cambia. Atributo Windows esperado false, true, false; ACL intacta. Son observaciones de metadatos, no garantía de denegación de escritura. Bytes del fixture y metadatos originales deben restaurarse.

## Errores comunes

No iguale chmod a icacls ni atributo a ACL; no infiera denegación efectiva a partir de administrador, root o bit dueño solo. No cambie umask esperando cambiar archivos existentes. Comando de metadato exitoso no prueba objetivo correcto.

## Seguridad

Sin cambios recursivos de permisos, propiedad, edición ACL, elevación ni archivos de sistema. Rechace hard links, reparse points e identidad incierta antes de mutación; prefiera operaciones vinculadas a handle/descriptor cuando disponibles. Comprobaciones manuales no son atómicas contra cambios hostiles concurrentes. Si guarda falla, deje laboratorio desechable verificado intacto y use registros ficticios; sin limpieza wildcard ni restauración ciega. Mantenga ACL e identidad reales privadas.

## Actividad guiada

Explique tres dígitos octales en 600 y 400 y por qué transición ReadOnly Windows no equivale. Compare traza ficticia con insegura donde link count pasa a 2; identifique condición de parada. Si todas precondiciones reales, compruebe metadato reversible y registre solo restored=true.

## Resumen

Inspeccione y restaure solo metadatos desechables verificados; permisos, atributos, ACL y acceso efectivo son distintos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Finalización de procesos desechables](../stop-process/README.es.md) · [Siguiente: Identidad y mínimo privilegio](../identity/README.es.md)
