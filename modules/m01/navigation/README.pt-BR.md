# Navegação em diretórios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Navegar e confirmar o diretório atual

## Pré-requisitos

[Caminhos e localizações](../paths/README.pt-BR.md)

## Conceitos

Mudar a localização altera o significado dos caminhos relativos seguintes. CMD usa `cd /d` quando um destino absoluto conferido também muda de unidade; Set-Location no PowerShell aceita LiteralPath, evitando interpretação de curingas. Bash e Zsh usam cd para diretórios; pwd físico resolve o diretório atual. Uma mudança malsucedida pode manter o diretório antigo.

## Exemplos

Crie uma pasta filha workspace em um laboratório novo pelo gerenciador de arquivos. A partir do laboratório conferido, entre nela e verifique a localização em passos separados. Pare se o primeiro comando falhar.

CMD: `cd workspace`; `cd`.

Windows PowerShell 5.1 / PowerShell 7: `Set-Location -LiteralPath workspace`; `Get-Location`.

Bash / Zsh: `cd workspace`; `pwd -P`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

A localização deve ser a pasta workspace dentro do laboratório. Retorne usando o caminho absoluto exato conferido e inspecione novamente.

## Erros comuns

Uma pasta digitada incorretamente, outra unidade, espaços sem aspas ou falta de acesso podem impedir a navegação. Um prompt inalterado não comprova sucesso.

## Segurança

Não execute comandos de alteração antes de confirmar o destino completo. Não use a navegação para o pai para sair do laboratório nem siga links.

## Atividade guiada

Crie outra pasta filha chamada study folder pelo gerenciador. Navegue até ela usando caminho relativo entre aspas a partir do laboratório; compare a localização antes e depois e retorne pelo caminho absoluto conferido.

## Resumo

Navegue primeiro, confira depois e altere somente após confirmar os limites.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Caminhos e localizações](../paths/README.pt-BR.md) · [Próxima: Listagem de diretórios](../listing/README.pt-BR.md)
