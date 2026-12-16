# Flujos CLI reproducibles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar entradas, versiones, salidas y pasos repetibles

## Prerrequisitos

[Datos estructurados en la CLI](../structured-data/README.es.md)

## Conceptos

Flujo reproducible registra intención, entradas sanitizadas, versión runtime/shell, contexto cwd, operación, resultado esperado, estado y efectos. Repetibilidad exige comparar observaciones bajo mismas premisas, no solo ejecutar dos veces. Registro solo es evidencia cuando se basa en ejecución observada.

## Ejemplos

Use espacio privado nuevo verificado y prepare solo demo report.txt con línea ASCII ready y salto final, como en organización workspace. Verifique herramientas de lectura confiables e inventario; ejecute bloque solo lectura correspondiente dos veces en shell dedicado. Bloque texto final es registro ilustrativo a completar tras observar, no evidencia ya obtenida. Registre versión shell por separado, sin rutas privadas.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```bash
cat './demo report.txt'
printf 'status=%s\n' "$?"
```

En CMD, antes del comando observado, ejecuta `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicies CMD con `/e:off`).

```batch
set "ERRORLEVEL="
type "demo report.txt"
echo status=%ERRORLEVEL%
```

```powershell
try {
    Get-Content -LiteralPath './demo report.txt' -ErrorAction Stop
    'status=ok'
} catch {
    'status=failed'
}
```

```text
input=demo report.txt
expected=ready
observed=ready
status=ok
repeat=2
effect=read-only
```

## Resultados esperados

Ambas lecturas deben producir ready y éxito (cero nativo Bash/Zsh y CMD, ok explícito PowerShell). Registre líneas lógicas y fixture propio/inventario intactos; saltos pueden diferir. Si alguna lectura falla, flujo no reproducido. S4 dará evidencia representativa repetida de datos estructurados con validación semántica independiente.

## Errores comunes

No copie esperado a observado sin ejecutar, compare duración como si fuera salida exacta ni cuente sonda de versión como flujo aprobado. No afirme igualdad de bytes por texto lógico solo.

## Seguridad

No registre entorno completo, rutas privadas absolutas, secretos ni registros personales brutos. Sin mutación, instalación ni comandos arbitrarios. Detenga si identidad/contenido fixture o premisas difieren; verifique inventario antes/después, limpie solo estado propio conocido.

## Actividad guiada

Complete dos registros de observación con versión, salida esperada y observada, estado explícito y efectos. Si no disponible, marque no ejecutado y compare contrato propuesto en papel. Explique cómo entrada ausente o mutación inesperada invalida repetibilidad.

## Resumen

Repita mismo contrato con evidencia observada; flujo reproducible explicita premisas y efectos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Datos estructurados en la CLI](../structured-data/README.es.md) · [Siguiente: Prácticas profesionales de CLI](../professional-practice/README.es.md)
