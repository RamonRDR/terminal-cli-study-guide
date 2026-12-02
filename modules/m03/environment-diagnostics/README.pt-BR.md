# Diagnóstico de ambiente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar configurações isoladas e identificar diferenças de ambiente

## Pré-requisitos

[Histórico e privacidade](../shell-history/README.pt-BR.md)

## Conceitos

Diagnostique diferenças isolando um fator: shell/versão, diretório atual, marcador de ambiente ou resolução de executáveis. Compare valores conhecidos, não dumps completos; redigir após coleta é mais fraco que não coletar segredos.

## Exemplos

Use a preparação conferida de filho descartável da [aula de ambiente](../environment/README.pt-BR.md). Antes de ler M03_SETTING sobrescreva com valor fictício fixo, nunca inspecione valor herdado. POSIX: `export M03_SETTING=alpha`; CMD: `set "M03_SETTING=alpha"`; PowerShell: `$env:M03_SETTING = 'alpha'`. Em filho separado repita com beta no lugar de alpha. Para busca use o [laboratório PATH](../path-variable/README.pt-BR.md) completo, incluindo conferência de colisão e caminho selecionado antes de executar.

Em dois ambientes descartáveis independentes defina apenas M03_SETTING como alpha e beta. Leia marcador abaixo. Para investigar resolução use fixture conferida da aula PATH; busca é didática e deve usar caminho de sistema conferido para where.exe se necessário.

POSIX: `printf '%s\n' "${M03_SETTING-unset}"`; CMD: `if defined M03_SETTING (echo %M03_SETTING%) else echo unset`; PowerShell: `if (Test-Path Env:M03_SETTING) { $env:M03_SETTING } else { 'unset' }`.

POSIX: `command -v m03-probe`; CMD: `where.exe m03-probe.cmd`; PowerShell: `Get-Command m03-probe.cmd -CommandType Application`.

[Escopo fixo de evidências](../../../docs/specs/environment-configuration/README.pt-BR.md).

## Resultados esperados

Marcadores isolados são alpha e beta. Resultado diferente identifica diferença controlada, não defeito geral da máquina. Inspeção de resolução identifica caminho candidato, não prova procedência.

## Erros comuns

Não despeje ambiente, perfil ou histórico para diagnosticar; não altere configuração persistente para forçar igualdade.

## Segurança

Use somente ambiente filho descartável novo e conferido; nunca inspecione segredos reais, arquivos pessoais de perfil/histórico nem persista configurações. Feche o filho para descartar mudanças do processo. Sem elevação. Casos fixos de CI são separados dos exemplos didáticos; sem certificação Git Bash, WSL, emuladores ou histórico interativo.

## Atividade guiada

Compare marcadores e descreva relato mínimo reproduzível sem caminhos pessoais ou credenciais.

## Resumo

Mude um fator, compare evidência fixa e preserve privacidade.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Histórico e privacidade](../shell-history/README.pt-BR.md)
