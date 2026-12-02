# Variáveis e escopo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir variáveis locais do shell e herdadas

## Pré-requisitos

[PATH e resolução](../path-variable/README.pt-BR.md)

## Conceitos

Variáveis locais não são necessariamente herdadas. Exportadas POSIX e valores Env: PowerShell chegam a filhos; set do CMD altera ambiente do processo, e setlocal/endlocal delimita alterações em scripts batch. Filho não altera ambiente do pai por atribuição normal.

## Exemplos

Inicie um filho descartável com a preparação conferida da [aula de ambiente](../environment/README.pt-BR.md). Limpe somente os marcadores nomeados antes de atribuir; nunca exiba valores anteriores. Variável POSIX previamente exportada continua exportada após atribuição comum; remova-a primeiro. Pare se a limpeza falhar.

POSIX: `set +a`; `unset M03_LOCAL M03_SHARED`; CMD: `set "M03_LOCAL="`, depois `set "M03_SHARED="`; PowerShell: `if (Test-Path Env:M03_LOCAL) { Remove-Item Env:M03_LOCAL -ErrorAction Stop }`, `if (Test-Path Env:M03_SHARED) { Remove-Item Env:M03_SHARED -ErrorAction Stop }`, `if (Test-Path Variable:M03_LOCAL) { Remove-Variable M03_LOCAL -ErrorAction Stop }`.

Defina as variáveis fictícias abaixo no filho, que será o pai na próxima etapa. Use novamente o comando de inicialização de filho correspondente da aula de ambiente (no mesmo ambiente conferido). Esse filho aninhado herda M03_SHARED; leia pelo segundo exemplo abaixo. POSIX: `test "${M03_LOCAL+x}" != x` (status 0 se ausente); PowerShell: `Test-Path Env:M03_LOCAL` (False). CMD não tem variável local não exportada equivalente. Feche o filho aninhado e depois o pai do exercício. A partir da sessão descartável confiável original, inicie um filho separado, repita a limpeza e confira ausência antes da leitura; não o inicie do pai que contém child. Confira M03_SHARED ausente sem ler o valor: POSIX `test "${M03_SHARED+x}" != x` (status 0); CMD `if defined M03_SHARED (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_SHARED` (False). Pare caso contrário. Compare os dois resultados.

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
