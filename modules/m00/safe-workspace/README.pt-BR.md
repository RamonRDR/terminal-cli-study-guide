# Ambiente seguro de prática

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar um ambiente descartável e verificar seus limites

## Pré-requisitos

[Status de saída](../exit-status/README.pt-BR.md)

## Conceitos

Um ambiente descartável separa exercícios de arquivos pessoais e de produção. Escolha uma pasta nova e vazia dentro da pasta pessoal pelo gerenciador de arquivos, com nome único como cli-study-sandbox-01 (escolha outro se existir). Use somente dados fictícios. Confira caminho completo, confirme que está vazia e permaneça nela. Não siga symlinks ou junctions para outras pastas.

## Exemplos

Abra a pasta nova no shell, usando caminho absoluto entre aspas que você verificou. CMD: `cd /d "C:\path\to\cli-study-sandbox-01"`, depois `cd` e `dir /a`. PowerShell: `Set-Location -LiteralPath 'C:\path\to\cli-study-sandbox-01'`, `Get-Location`, `Get-ChildItem -Force`. Bash/Zsh: `cd '/path/to/cli-study-sandbox-01'`, `pwd -P`, `ls -a`. Substitua caminhos ilustrativos pelo seu caminho exato.

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

A localização deve resolver para a pasta nova. A listagem não deve mostrar arquivos pessoais; Bash/Zsh podem mostrar entradas ponto. Se falhar ou o caminho divergir, pare. Não é necessário excluir nada.

## Erros comuns

Caminhos relativos, arquivos ocultos ou links podem esconder o alvo real. Um cd que falha pode deixar ativo o diretório anterior. Confira localização após mudar.

## Segurança

Nunca use root/administrador, credenciais reais, pastas de produção, exclusão recursiva ou limpeza por curingas. Feche o terminal e deixe a pasta para depois; se quiser limpar, inspecione e remova apenas a pasta vazia pelo gerenciador.

## Atividade guiada

Crie a pasta pelo gerenciador; navegue e confira localização absoluta e conteúdo vazio. Crie nota fictícia pelo editor, confirme que está dentro do ambiente e feche o terminal.

## Resumo

Verifique limites antes de alterar arquivos. Prefira dados descartáveis e privilégio mínimo; falha de navegação é sinal para parar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Status de saída](../exit-status/README.pt-BR.md)
