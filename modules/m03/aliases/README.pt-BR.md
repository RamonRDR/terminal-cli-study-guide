# Aliases e funções

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir aliases, funções e executáveis nativos

## Pré-requisitos

[Perfis e inicialização](../profiles/README.pt-BR.md)

## Conceitos

Aliases expandem ou redirecionam nomes, funções contêm código do shell e executáveis são arquivos separados. Expansão POSIX depende do modo; aliases PowerShell nomeiam comando, não string arbitrária de argumentos. Macros DOSKEY são interativas, não equivalentes a funções.

## Exemplos

Use a preparação conferida de filho descartável da [aula de ambiente](../environment/README.pt-BR.md). Para CMD conclua primeiro o [laboratório PATH](../path-variable/README.pt-BR.md) com first selecionado; pare em resolução ou macro inesperada. Execute o nome da fixture no CMD não interativo conferido como descrito lá. Não inspecione aliases pessoais ou histórico DOSKEY.

Use nomes fictícios exclusivos em shell isolado. Inspecione alias e execute função fixa separadamente. CMD demonstra comando interno e executável fictício do PATH; comportamento DOSKEY é apenas didático.

Bash/Zsh: `alias m03alias='printf alias-marker'`; `alias m03alias`; `m03func() { printf '%s\n' function-marker; }`; `m03func`.

PowerShell: `Set-Alias -Name m03alias -Value Write-Output -Scope Local`; `(Get-Command m03alias).CommandType`; `function m03func { 'function-marker' }`; `m03func`. CMD (no CMD não interativo conferido do laboratório PATH, nunca em console DOSKEY interativo): `echo internal-marker`; `m03-probe.cmd`.

[Escopo fixo de evidências](../../../docs/specs/environment-configuration/README.pt-BR.md).

## Resultados esperados

Inspeção identifica alias; funções imprimem function-marker. CMD echo imprime internal-marker e executável controlado imprime first. CI testa existência/classificação do alias e execução da função, não DOSKEY interativo ou expansão Bash.

## Erros comuns

Não oculte comandos comuns nem suponha que aliases aceitem parâmetros como funções.

## Segurança

Use somente ambiente filho descartável novo e conferido; nunca inspecione segredos reais, arquivos pessoais de perfil/histórico nem persista configurações. Feche o filho para descartar mudanças do processo. Sem elevação. Casos fixos de CI são separados dos exemplos didáticos; sem certificação Git Bash, WSL, emuladores ou histórico interativo.

## Atividade guiada

Classifique cada operação como alias, função, interno ou executável; explique a diferença CMD.

## Resumo

Resolva o tipo de comando antes de tratar nomes como intercambiáveis.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Perfis e inicialização](../profiles/README.pt-BR.md) · [Histórico e privacidade](../shell-history/README.pt-BR.md)
