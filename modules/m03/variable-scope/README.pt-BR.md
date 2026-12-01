# Variáveis e escopo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir variáveis locais do shell e herdadas

## Pré-requisitos

[PATH e resolução](../path-variable/README.pt-BR.md)

## Conceitos

Variáveis locais não são necessariamente herdadas. Exportadas POSIX e valores Env: PowerShell chegam a filhos; set do CMD altera ambiente do processo, e setlocal/endlocal delimita alterações em scripts batch. Filho não altera ambiente do pai por atribuição normal.

## Exemplos

Em shell descartável defina variáveis fictícias abaixo, abra filho desse shell e leia M03_SHARED. Em outro shell limpo independente repita a leitura. Em POSIX e PowerShell confira também se M03_LOCAL não exportada chegou ao filho.

POSIX: `M03_LOCAL=local; export M03_SHARED=child`; CMD: `set M03_SHARED=child`; PowerShell: `$M03_LOCAL = 'local'; $env:M03_SHARED = 'child'`.

POSIX: `printf '%s\n' "${M03_SHARED-unset}"`; CMD: `if defined M03_SHARED (echo %M03_SHARED%) else echo unset`; PowerShell: `if (Test-Path Env:M03_SHARED) { $env:M03_SHARED } else { 'unset' }`.

[Escopo fixo de evidências](../../../docs/specs/environment-configuration/README.pt-BR.md).

## Resultados esperados

Filho vê child; local não é herdada em POSIX/PowerShell. Shell limpo isolado vê unset. CMD não possui mecanismo idêntico de variável não exportada.

## Erros comuns

Não suponha que fechar filho altera pai ou que setlocal CMD equivale a variável local POSIX.

## Segurança

Use somente ambiente filho descartável novo e conferido; nunca inspecione segredos reais, arquivos pessoais de perfil/histórico nem persista configurações. Feche o filho para descartar mudanças do processo. Sem elevação. Casos fixos de CI são separados dos exemplos didáticos; sem certificação Git Bash, WSL, emuladores ou histórico interativo.

## Atividade guiada

Desenhe limite pai/filho e explique por que sessão independente não possui marcador.

## Resumo

Separe escopo local, ambiente herdado do processo e configuração persistente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [PATH e resolução](../path-variable/README.pt-BR.md) · [Perfis e inicialização](../profiles/README.pt-BR.md)
