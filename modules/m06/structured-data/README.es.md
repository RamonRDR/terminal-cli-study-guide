# Datos estructurados en la CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer diferencias en el manejo de JSON y CSV entre shells

## Prerrequisitos

[Ciclo de aplicación local](../local-app/README.es.md)

## Conceptos

JSON representa valores estructurados; CSV representa registros tabulares con reglas de delimitador, comillas y codificación. Coma dentro de campo CSV entre comillas es dato, no límite de columna. Bash/Zsh y CMD transportan texto, pero no ofrecen parser JSON/CSV nativo completo. PowerShell tiene cmdlets estructurados que producen objetos.

## Ejemplos

Prepare espacio privado vacío verificado, cree manualmente dos archivos ASCII regulares nuevos demo.json y demo.csv exactamente como se muestra (un salto final cada uno; LF o CRLF, sin BOM). Inspeccione rutas y propiedad, verifique cat o cmdlets PowerShell confiables, use ejemplo solo lectura de shell correspondiente. Primeros dos bloques son datos, no comandos. JSON y CSV usan nombres diferentes intencionalmente; compare cada uno con registro esperado propio. Sin instalar parser, sin jq obligatorio.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```json
{"name":"demo report","count":2}
```

```csv
name,count
"demo, report",2
```

```bash
cat './demo.json'
cat './demo.csv'
```

```batch
type "demo.json"
type "demo.csv"
```

```powershell
$j = Get-Content -LiteralPath './demo.json' -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
$c = @(Import-Csv -LiteralPath './demo.csv' -ErrorAction Stop)
$j.name
$j.count
$c[0].name
$c[0].count
```

## Resultados esperados

Shells textuales muestran registros originales, no campos analizados. PowerShell debe emitir demo report, 2, demo, report (un nombre con coma), 2 como cuatro salidas lógicas; count JSON es numérico mientras CSV importado es texto. Registro malformado/incorrecto debe detectarse por parser apropiado o check semántico independiente; parser aceptar valor no prueba esquema previsto. S4 comparará datos fijos con oráculo Python stdlib independiente y repetibilidad; sin Python obligatorio al estudiante.

## Errores comunes

No divida CSV en cada coma, analice JSON arbitrario con grep/findstr, confunda formato mostrado con valor ni suponga rechazo idéntico entre parsers. No compare CRLF/LF brutos como si siempre representaran registros distintos.

## Seguridad

Trate entrada como datos, nunca comandos shell. Sin eval, evaluación de expresión de datos, ejecución de fórmulas no confiables en hoja de cálculo, instalación de herramientas externas ni datos secretos. Fixtures propios, operación solo lectura, rechazo de estructura inesperada e inventario conservado.

## Actividad guiada

En papel identifique name/count de cada registro. Repita lectura correspondiente dos veces con entradas idénticas; compare observaciones lógicas e inventario. Como revisión negativa considere JSON sin count o CSV con campo extra; distinga validez sintáctica de divergencia semántica. Sin editar fixtures ni instalar parser.

## Resumen

Transporte, análisis y validación semántica son separados; conserve comillas, codificación y límites explícitos de evidencia.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ciclo de aplicación local](../local-app/README.es.md) · [Siguiente: Flujos CLI reproducibles](../reproducibility/README.es.md)
