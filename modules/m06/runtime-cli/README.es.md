# Contexto de CLI de runtimes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar puntos de entrada de runtimes y ejecución dependiente de versión

## Prerrequisitos

[Contexto de la CLI de Git](../git-cli-context/README.es.md)

## Conceptos

Runtime ejecuta programa de lenguaje; shell selecciona ejecutable, pasa argumentos y observa estado de salida. Puntos de entrada difieren por plataforma e instalación; python, python3 y launcher Windows py no son garantías intercambiables. Node.js y npm son distintos: runtime frente a herramienta de paquetes.

## Ejemplos

Ejemplos solo documentales: primeras líneas ilustran consultas de versión, segundos programas inline fijos imprimen una línea sin dependencias de aplicación. Nombres ilustrativos, no rutas absolutas confiables; no ejecute copiando. Si runtime opcional ya instalado y verificado independientemente, consulte documentación de versión, use ejecutable absoluto verificado y sesión privada aislada; si no compare en papel. Flags Python ilustran aislamiento/sin imports site/sin bytecode, no sandbox de seguridad. Sin comandos npm ni paquetes.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```text
python --version
node --version
```

```text
python -I -S -B -c "print('ready')"
node -e "console.log('ready')"
```

## Resultados esperados

Consultas deben reportar versiones instaladas si punto de entrada existe y es confiable; programas fijos pretenden una línea ready y estado cero. Runtime ausente no es prerrequisito fallido del estudiante. S1 cubre resolución representativa, no todos comandos runtime. No implica homologación nativa Python o Node.js en M06.

## Errores comunes

No suponga python como Python 3, launcher como intérprete ni npm como Node.js. No deduzca soporte de versión por nombre ni ejecute código inline de entrada externa.

## Seguridad

Nunca instale runtime/dependencia ausente en lección, ejecute scripts no confiables, use registros de paquetes, cambie configuración de entorno ni publique rutas privadas absolutas. Ejemplos documentales salvo precondiciones locales verificadas independientemente; sin eval ni código arbitrario.

## Actividad guiada

Escriba contrato de runtime opcional: punto de entrada, consulta de versión, argumentos fijos, salida/estado esperados y alternativa ausente. Si ausente, complete en papel. Identifique parte de shell y parte de runtime.

## Resumen

Disponibilidad de runtime es opcional; verifique punto de entrada y contrato de invocación en vez de suponer sintaxis compartida.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Contexto de la CLI de Git](../git-cli-context/README.es.md) · [Siguiente: Ciclo de aplicación local](../local-app/README.es.md)
