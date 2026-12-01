# Busca de arquivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar arquivos por nomes e atributos sem assumir globbing equivalente

## Pré-requisitos

[Exclusão segura](../delete-safely/README.pt-BR.md)

## Conceitos

A busca pesquisa uma árvore pretendida sem alterá-la. CMD dir /s percorre descendentes e /a-d exclui diretórios; a correspondência de curingas é específica do Windows. Filter do PowerShell delega correspondência ao provedor de arquivos, retorna objetos, e File seleciona arquivos. Find do Unix testa entradas e recebe padrão entre aspas; padrões sem aspas podem ser expandidos pelo shell antes de find. Maiúsculas, ocultos e curingas variam.

## Exemplos

Monte um workspace regular novo com note.txt, nested/report.txt e image.bin pelo gerenciador, todos fictícios. Inspecione a árvore para detectar links antes e pesquise somente workspace. Os comandos listam resultados sem excluir.

CMD: `dir /b /s /a-d workspace\*.txt`.

Windows PowerShell 5.1 / PowerShell 7: `Get-ChildItem -LiteralPath workspace -Filter '*.txt' -File -Recurse`.

Bash / Zsh: `find workspace -type f -name '*.txt'`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

Resultados pretendidos incluem note.txt e nested/report.txt, não image.bin. Saída pode ser caminhos absolutos, objetos ou caminhos relativos. Compare pertencimento em vez de ordem ou formatação.

## Erros comuns

Padrões sem aspas podem expandir cedo; comandos recursivos podem percorrer árvores inesperadas. Tratamento de ocultos varia. Resultado de busca não é permissão para alterar arquivo.

## Segurança

Use laboratório pequeno e conhecido, sem links/junções, sem pesquisas na raiz, sem opções de seguir links e sem ações que excluam ou executem algo.

## Atividade guiada

Crie outro arquivo fictício com nome .txt livre na árvore conhecida e pesquise novamente. Compare nomes e explique por que a sintaxe não é intercambiável.

## Resumo

Busque pela intenção, coloque padrões entre aspas conforme o shell e trate resultados como evidência de leitura.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Exclusão segura](../delete-safely/README.pt-BR.md) · [Próxima: Metadados e links](../metadata-links/README.pt-BR.md)
