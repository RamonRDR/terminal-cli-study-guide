# Variáveis de ambiente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler variáveis de ambiente sem expor segredos

## Pré-requisitos

[Ambiente seguro de prática](../../m00/safe-workspace/README.pt-BR.md)

## Conceitos

Variáveis de ambiente são pares nome/valor do processo, herdados por filhos. Nomes distinguem caixa no POSIX; no Windows geralmente não. Ausência difere de valor vazio onde o shell suporta essa distinção.

## Exemplos

Use o ambiente conferido do M00. Um filho novo herda o ambiente do pai; flags de inicialização limpa não são sandbox. Trabalhe somente a partir de sessão/conta de treinamento confiável e descartável, sem segredos reais ou perfil/histórico pessoal. Se não puder estabelecer essa condição, pare e use a atividade textual fictícia da aula de perfis. Não inicie PowerShell ou CMD interativo de conta pessoal para este laboratório.

Crie pelo gerenciador de arquivos um diretório home comum dentro do ambiente conferido, ou confira o já preparado. Deve estar vazio antes do primeiro filho; filhos aninhados posteriores só podem reutilizá-lo se contiver exclusivamente dados fictícios deste laboratório. No ambiente, inicie um filho descartável usando somente o shell correspondente abaixo; confira esses executáveis do sistema antes de invocá-los. No POSIX, home/histórico temporários e remoção de BASH_ENV/ENV valem apenas para o filho; código de inicialização do sistema ainda pode executar. No Windows, a conta de treinamento descartável é necessária, pois flags limpas não isolam a conta do SO nem o histórico do host.

Bash: `/usr/bin/env -u BASH_ENV -u ENV HOME="$PWD/home" ZDOTDIR="$PWD/home" HISTFILE="$PWD/home/history" /bin/bash --noprofile --norc`; Zsh no macOS: `/usr/bin/env -u BASH_ENV -u ENV HOME="$PWD/home" ZDOTDIR="$PWD/home" HISTFILE="$PWD/home/history" /bin/zsh -f`. CMD: `"%SystemRoot%\System32\cmd.exe" /d /v:off`. No motor PowerShell correspondente: Windows PowerShell `& "$PSHOME\powershell.exe" -NoProfile`; PowerShell 7 `& "$PSHOME\pwsh.exe" -NoProfile`.

Dentro do filho, remova somente o marcador do exercício antes da leitura; não exiba o valor anterior. Pare se a limpeza falhar. POSIX: `unset M03_VALUE`; CMD: `set "M03_VALUE="`; PowerShell: `if (Test-Path Env:M03_VALUE) { Remove-Item Env:M03_VALUE -ErrorAction Stop }`. Confira ausência sem mostrar valor: POSIX `test "${M03_VALUE+x}" != x` (status 0); CMD `if defined M03_VALUE (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_VALUE` (False). Prossiga apenas se ausente. Depois use os exemplos de leitura e atribuição abaixo; repita a leitura após definir o marcador fictício.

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
