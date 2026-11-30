# Anatomia de comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir nomes de comandos, argumentos e opções

## Pré-requisitos

[Configuração do terminal](../terminal-setup/README.pt-BR.md)

## Conceitos

Um comando tem nome e zero ou mais argumentos. Opções alteram o comportamento; um parâmetro pode receber valor. A sintaxe é específica do programa: ferramentas POSIX costumam usar opções com hífen, cmdlets PowerShell usam parâmetros nomeados e comandos internos CMD costumam usar opções com barra. O shell interpreta a linha antes de o programa tratar argumentos. Aliases e comandos internos podem diferir de executáveis com nomes semelhantes.

## Exemplos

CMD: `echo hello world` (interno, texto). PowerShell: `Write-Output -InputObject 'hello world'` (parâmetro nomeado e uma string). Bash/Zsh: `printf '%s\n' 'hello world'` (argumento de formato e um de dados). `dir /b` exemplifica opção CMD; `ls -a` é exemplo POSIX, não listagem equivalente.

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

Os três exemplos de saída devem exibir hello world. Uma listagem depende do diretório e opções. PowerShell pode transmitir objetos em pipelines, não texto.

## Erros comuns

Confundir argumentos e opções ou presumir que `ls` no PowerShell é o ls Unix pode alterar o comportamento. Espaço sem aspas pode dividir um argumento.

## Segurança

Leia a ajuda nativa antes de usar opções que modificam arquivos. Prefira inspeção inofensiva neste módulo.

## Atividade guiada

Identifique nome, opção/parâmetro e dados em cada exemplo. Troque apenas a saudação por `hello student` e preveja o resultado.

## Resumo

Interprete comandos por intenção, parsing do shell e regras de argumentos do programa, não pela semelhança de nomes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Configuração do terminal](../terminal-setup/README.pt-BR.md) · [Próxima: Ajuda e descoberta](../help-discovery/README.pt-BR.md)
