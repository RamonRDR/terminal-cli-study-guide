# Escolha do shell

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar ambientes CMD, Windows PowerShell 5.1, PowerShell 7, Bash e Zsh, distinguindo Git Bash e WSL como ambientes, sem presumir compatibilidade testada

## Pré-requisitos

[Terminal, shell e CLI](../terminal-concepts/README.pt-BR.md)

## Conceitos

CMD é o interpretador tradicional do Windows; Windows PowerShell 5.1 usa .NET Framework, enquanto PowerShell 7 usa .NET moderno e é multiplataforma. Bash é comum no Linux; Zsh é o shell interativo padrão em instalações recentes do macOS. Git Bash oferece um ambiente baseado em Bash com ferramentas no Windows, não um sistema Linux nativo. WSL executa um ambiente Linux no Windows; distribuição e shell devem ser identificados separadamente. Escolha o shell exigido pela tarefa, não apenas o terminal.

## Exemplos

CMD: `ver` (build do Windows, não versão independente do shell). PowerShell: `$PSVersionTable.PSVersion`. Bash: `bash --version`. Zsh: `zsh --version`. Em Git Bash ou WSL, identifique primeiro o ambiente e confira executável e versão; não deduza compatibilidade pelo nome.

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

A saída varia. PowerShell 5.1 e 7 podem coexistir; a versão instalada de Bash pode diferir do shell interativo. Git Bash/WSL não são certificados pelos smoke tests nativos.

## Erros comuns

Supor que CMD entende cmdlets PowerShell ou que todo Bash possui utilitários GNU causa falhas. Um caminho de shell no perfil pode estar desatualizado.

## Segurança

Não instale software, mude o shell padrão ou eleve privilégios só para esta aula. Use um shell disponível.

## Atividade guiada

Registre SO, aplicativo de terminal, shell e versão/build. Explique qual shell escolheria para um script PowerShell e um script Bash e por quê.

## Resumo

Escolha pela sintaxe e ferramentas necessárias; registre o ambiente real antes de testar compatibilidade.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Terminal, shell e CLI](../terminal-concepts/README.pt-BR.md) · [Próxima: Configuração do terminal](../terminal-setup/README.pt-BR.md)
