# Ajuda e descoberta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar ajuda nativa e identificar comandos disponíveis

## Pré-requisitos

[Anatomia de comandos](../command-anatomy/README.pt-BR.md)

## Conceitos

A ajuda nativa é mais confiável do que adivinhar opções. CMD tem ajuda interna; PowerShell inspeciona tipos de comando e parâmetros; Bash e Zsh oferecem descoberta e manuais. Busca no PATH difere da resolução do shell (aliases, funções e internos podem ter precedência). `where.exe` localiza arquivos no Windows, não todo comando interno. Ferramentas GNU e BSD podem ter opções diferentes.

## Exemplos

CMD: `help echo`, `where cmd.exe`. PowerShell: `Get-Command Write-Output`, `Get-Help Write-Output`. Bash: `command -v printf`, `type printf`, `help printf`. Zsh: `command -v printf`, `type printf`; `man zshbuiltins` se instalado. `man` pode abrir paginador; pressione q para sair.

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

Texto de ajuda, idioma e caminhos variam. A descoberta pode retornar nome interno em vez de caminho absoluto; Get-Command informa o tipo. Manuais podem estar ausentes.

## Erros comuns

`where echo` não precisa encontrar o echo interno do CMD; `help` do Bash não é ajuda geral do Zsh. A ajuda PowerShell local pode estar incompleta.

## Segurança

Use ajuda somente de leitura; sem downloads obrigatórios ou execução de exemplos copiados da internet.

## Atividade guiada

Escolha um comando de saída no seu shell. Descubra seu tipo e ajuda; anote um argumento suportado e como confirmou.

## Resumo

Descubra a resolução do comando antes de escolher sintaxe; a ajuda depende do ambiente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Anatomia de comandos](../command-anatomy/README.pt-BR.md) · [Próxima: Aspas e escape](../quoting-escaping/README.pt-BR.md)
