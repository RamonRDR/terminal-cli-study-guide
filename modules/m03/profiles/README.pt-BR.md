# Perfis e inicialização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar arquivos de inicialização e alterações temporárias seguras

## Pré-requisitos

[Variáveis e escopo](../variable-scope/README.pt-BR.md)

## Conceitos

Inicialização Bash login e interativa difere (.bash_profile, .profile, .bashrc); Bash não interativo pode usar BASH_ENV. Zsh usa .zshenv e .zshrc interativo, com arquivos de sistema possíveis mesmo sob -f. Perfis PowerShell dependem de host/usuário; CMD /d desativa AutoRun. Flags limpas não são sandbox de segurança.

## Exemplos

Crie profile.txt em laboratório descartável com linha fictícia M03_PROFILE=loaded. Inspecione como texto, nunca execute. Comandos de inicialização limpa abaixo são didáticos: use somente filho controlado com HOME/ZDOTDIR temporários e sem BASH_ENV, não sessão pessoal real. CI usa flags limpas não interativas e confere marcador ausente, não execução arbitrária de arquivos de inicialização.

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
