# Terminal integrado ao editor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar perfil e diretório do terminal integrado

## Pré-requisitos

[Organização do workspace](../workspace-layout/README.pt-BR.md)

## Conceitos

Terminal integrado hospeda um shell no editor. Editor, interface terminal, shell e diretório atual são camadas distintas; duas abas podem ter ambientes e perfis diferentes. VS Code e Windows Terminal são interfaces opcionais, não certificações adicionais de shell.

## Exemplos

Manual/documental: se editor confiável já disponível, abra apenas pasta privada descartável verificada, inspecione perfil de terminal e abra sessão dedicada sem mudanças de inicialização pessoal. Senão use shell independente existente. Leia indicadores de cwd e versão correspondentes; variáveis Bash/Zsh indicam shell ativo correspondente somente quando interpretadas nele. Sem automação GUI ou mudança de configuração.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```bash
pwd -P
printf '%s\n' "$BASH_VERSION" "$ZSH_VERSION"
```

```batch
cd
ver
```

```powershell
Get-Location
$PSVersionTable.PSVersion
```

## Resultados esperados

Cwd exibido corresponde ao workspace pretendido após verificação privada. Variável de versão Bash ou Zsh pode estar preenchida e outra vazia; CMD exibe versão Windows, PowerShell sua versão. Registre apenas shell/perfil sanitizado e correspondência cwd. S2 cobre cwd do shell, não GUI do editor.

## Erros comuns

Não deduza shell pelo título do editor, suponha aba nova herdar cwd de outra ou equipare Windows Terminal a PowerShell. Variável de shell isolada não é identidade confiável do executável.

## Segurança

Não abra workspaces desconhecidos, execute tarefas/extensões, altere configurações pessoais, instale componentes do editor ou cole comandos não confiáveis. Se sessão ou inicialização incerta, apenas leia. Git Bash/WSL e emuladores não homologados.

## Atividade guiada

Compare duas sessões dedicadas por perfil e cwd sem mudar configuração global. Sem editor instalado, desenhe quatro camadas e registre evidência do shell independente; marque GUI não verificada.

## Resumo

Identifique shell real e cwd antes do comando de projeto; integração ao editor é opcional.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Organização do workspace](../workspace-layout/README.pt-BR.md) · [Próximo: Contexto da CLI do Git](../git-cli-context/README.pt-BR.md)
