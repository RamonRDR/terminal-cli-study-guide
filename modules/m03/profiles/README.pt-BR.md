# Perfis e inicialização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar arquivos de inicialização e alterações temporárias seguras

## Pré-requisitos

[Variáveis e escopo](../variable-scope/README.pt-BR.md)

## Conceitos

Inicialização Bash login e interativa difere (.bash_profile, .profile, .bashrc); Bash não interativo pode usar BASH_ENV. Zsh usa .zshenv e .zshrc interativo, com arquivos de sistema possíveis mesmo sob -f. Perfis PowerShell dependem de host/usuário; CMD /d desativa AutoRun. Flags limpas não são sandbox de segurança.

## Exemplos

Crie profile.txt em ambiente descartável novo e conferido com a única linha fictícia M03_PROFILE=loaded usando editor de texto. Inspecione como texto, nunca execute. Os comandos de inicialização abaixo ilustram flags, não constituem receita segura autônoma. Não os execute diretamente de sessão pessoal. Para praticar inicialização, use somente a preparação conferida de filho descartável da [aula de ambiente](../environment/README.pt-BR.md), incluindo home/histórico POSIX temporários e conta de treinamento descartável Windows. Se indisponível, faça apenas a atividade textual em sessão existente confiável, sem abrir novo shell interativo.

Antes de testar ausência do marcador, remova somente M03_PROFILE no filho descartável, sem mostrar valor antigo. POSIX: `unset M03_PROFILE`; CMD: `set "M03_PROFILE="`; PowerShell: `if (Test-Path Env:M03_PROFILE) { Remove-Item Env:M03_PROFILE -ErrorAction Stop }`. Confira ausência: POSIX `test "${M03_PROFILE+x}" != x` (status 0); CMD `if defined M03_PROFILE (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_PROFILE` (False). Pare se falhar ou houver presença inesperada. Flags limpas não removem variáveis herdadas; CI usa flags não interativas e ambiente explícito.

Bash: `bash --noprofile --norc`; Zsh: `zsh -f`; CMD: `cmd.exe /d`; Windows PowerShell: `powershell.exe -NoProfile`; PowerShell 7: `pwsh -NoProfile`.

POSIX: `cat profile.txt`; CMD: `type profile.txt`; PowerShell: `Get-Content -LiteralPath profile.txt`.

[Escopo fixo de evidências](../../../docs/specs/environment-configuration/README.pt-BR.md).

## Resultados esperados

Inspeção imprime M03_PROFILE=loaded. Processo limpo isolado não tem marcador M03_PROFILE. Configuração de inicialização do sistema não é certificada.

## Erros comuns

Não edite perfil pessoal, AutoRun do registro ou execute código de inicialização baixado. NoProfile não implica ambiente vazio.

## Segurança

Use somente ambiente filho descartável novo e conferido; nunca inspecione segredos reais, arquivos pessoais de perfil/histórico nem persista configurações. Feche o filho para descartar mudanças do processo. Sem elevação. Casos fixos de CI são separados dos exemplos didáticos; sem certificação Git Bash, WSL, emuladores ou histórico interativo.

## Atividade guiada

Compare finalidade de arquivos de inicialização e flags limpas sem ler perfis reais.

## Resumo

Trate configuração de inicialização como código executável; inspecione texto fictício isolado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Variáveis e escopo](../variable-scope/README.pt-BR.md) · [Aliases e funções](../aliases/README.pt-BR.md)
