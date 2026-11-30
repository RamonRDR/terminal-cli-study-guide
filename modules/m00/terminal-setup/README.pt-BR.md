# Configuração do terminal

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Abrir e identificar terminais locais incluindo VS Code e Windows Terminal

## Pré-requisitos

[Escolha do shell](../shell-selection/README.pt-BR.md)

## Conceitos

No Windows, abra Prompt de Comando ou PowerShell pelo Iniciar, ou escolha um perfil instalado no Windows Terminal. No Linux, use o aplicativo de terminal da distribuição; no macOS, abra Terminal. No VS Code, Terminal > Novo Terminal abre o terminal integrado; o seletor permite escolher shells instalados. Perfil define configurações de inicialização, não uma nova linguagem. Novos terminais podem iniciar no diretório do projeto.

## Exemplos

CMD: `cd` mostra o diretório atual, `cls` limpa a tela. PowerShell: `Get-Location`, `Clear-Host`. Bash/Zsh: `pwd`, `clear` (exige terminal e TERM adequados). Use as consultas de versão da aula anterior.

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

A localização é um caminho; limpar a tela altera a exibição, não arquivos nem histórico de comandos. Terminais de IDE podem abrir no workspace em vez da pasta pessoal.

## Erros comuns

Usar perfil errado ou presumir que o diretório atual é a pasta pessoal gera confusão. Limpar a tela pode falhar em ambiente não interativo.

## Segurança

Não modifique arquivos de inicialização nem instale extensões. Evite terminal como administrador. Verifique o diretório antes de executar comandos que afetam arquivos.

## Atividade guiada

Abra um terminal nativo ou integrado, identifique o perfil, exiba a localização atual e limpe a tela. Confirme que o diretório não mudou.

## Resumo

Configurar o terminal significa selecionar um perfil conhecido e confirmar seu shell e localização de trabalho.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escolha do shell](../shell-selection/README.pt-BR.md) · [Próxima: Anatomia de comandos](../command-anatomy/README.pt-BR.md)
