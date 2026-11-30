# Terminal, shell e CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diferenciar SO, shell, CLI, console e emulador

## Pré-requisitos

Nenhum; basta ter um terminal disponível.

## Conceitos

O terminal é a interface textual de interação; um emulador como Windows Terminal ou um aplicativo de terminal Linux oferece essa interface em uma janela. O console é uma interface oferecida pelo sistema (historicamente física); o shell interpreta comandos. CLI é a interface de comandos de um programa. O sistema operacional gerencia processos e arquivos. Um terminal pode hospedar vários shells; Git é uma CLI, não um shell. O prompt é exibido pelo shell e não faz parte do comando.

## Exemplos

Observe o prompt; use `echo hello` no CMD, `Write-Output 'hello'` no PowerShell ou `printf '%s\n' hello` no Bash/Zsh. Não digite os caracteres do prompt.

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

Cada exemplo deve imprimir hello em uma linha. A aparência do prompt depende da configuração e não identifica o SO com segurança.

## Erros comuns

Digitar o prompt como parte do comando causa erro. A janela de terminal não informa sozinha qual shell está em execução.

## Segurança

Use conta de usuário comum. Os exemplos apenas imprimem texto; não cole comandos desconhecidos.

## Atividade guiada

Abra um terminal, identifique aplicativo, shell, SO e uma CLI. Imprima hello e explique qual componente interpretou a instrução.

## Resumo

O terminal hospeda a interação, o shell interpreta comandos, a CLI expõe operações e o SO fornece os recursos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Escolha do shell](../shell-selection/README.pt-BR.md)
