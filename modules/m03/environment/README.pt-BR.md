# Variáveis de ambiente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler variáveis de ambiente sem expor segredos

## Pré-requisitos

[Ambiente seguro de prática](../../m00/safe-workspace/README.pt-BR.md)

## Conceitos

Variáveis de ambiente são pares nome/valor do processo, herdados por filhos. Nomes distinguem caixa no POSIX; no Windows geralmente não. Ausência difere de valor vazio onde o shell suporta essa distinção.

## Exemplos

Use shell novo descartável. Os dois exemplos leem somente M03_VALUE e definem marcador fictício. Repita a leitura após definir.

POSIX: `printf '%s\n' "${M03_VALUE-unset}"`; CMD: `if defined M03_VALUE (echo %M03_VALUE%) else echo unset`; PowerShell: `if (Test-Path Env:M03_VALUE) { $env:M03_VALUE } else { 'unset' }`.

POSIX: `M03_VALUE=fictional; export M03_VALUE`; CMD: `set M03_VALUE=fictional`; PowerShell: `$env:M03_VALUE = 'fictional'`.

[Escopo fixo de evidências](../../../docs/specs/environment-configuration/README.pt-BR.md).

## Resultados esperados

Antes da definição o exemplo isolado imprime unset; depois fictional. CMD com valor vazio remove a variável; PowerShell 5.1 e versões novas diferem em atribuições vazias.

## Erros comuns

Não confunda variável local com exportada nem suponha que todo shell preserve valor vazio.

## Segurança

Use somente ambiente filho descartável novo e conferido; nunca inspecione segredos reais, arquivos pessoais de perfil/histórico nem persista configurações. Feche o filho para descartar mudanças do processo. Sem elevação. Casos fixos de CI são separados dos exemplos didáticos; sem certificação Git Bash, WSL, emuladores ou histórico interativo.

## Atividade guiada

Compare ausência e definição; explique o que o filho recebe.

## Resumo

Inspecione um nome conhecido por vez e mantenha valores fictícios.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [PATH e resolução](../path-variable/README.pt-BR.md)
