# Listagem de diretórios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspecionar entradas visíveis e ocultas com opções por plataforma

## Pré-requisitos

[Navegação em diretórios](../navigation/README.pt-BR.md)

## Conceitos

Listar é inspecionar, não alterar. CMD dir /b mostra nomes simples e /a inclui todos os atributos; Get-ChildItem no PowerShell retorna objetos e Force inclui itens ocultos sem conceder acesso; ls imprime texto. Em sistemas tipo Unix, um ponto inicial oculta nomes no ls comum. Atributos de oculto do Windows são diferentes; um ponto inicial não torna necessariamente o nome oculto.

## Exemplos

Em um laboratório novo, crie pelo gerenciador workspace com note.txt e .hidden.txt, ambos fictícios. Se o gerenciador permitir, inspecione o atributo Oculto do Windows separadamente. Compare listagens comum e ampliada.

CMD: `dir /b workspace`; `dir /b /a workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-ChildItem -LiteralPath workspace`; `Get-ChildItem -LiteralPath workspace -Force`.

Bash / Zsh: `ls workspace`; `ls -a workspace`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

A listagem ampliada deve incluir os dois nomes; em Bash/Zsh ls -a também pode incluir ponto e dois pontos. Ordem, colunas e horários podem variar. Atributo oculto não é o mesmo que ponto inicial.

## Erros comuns

Não confunda formatação com conteúdo, suponha opções iguais entre shells ou que Force contorne permissões. Uma listagem de nomes não informa o tipo do arquivo.

## Segurança

Inspecione a pasta antes de alterar qualquer coisa. Não mude atributos de oculto em arquivos pessoais ou do sistema.

## Atividade guiada

Registre as duas listagens e explique por que um nome pode aparecer em ambas no Windows, mas apenas na ampliada em sistemas tipo Unix.

## Resumo

Opções de listagem dependem do shell; diferencie nomes, atributos e saída de objetos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Navegação em diretórios](../navigation/README.pt-BR.md) · [Próxima: Criação de arquivos e diretórios](../create-files/README.pt-BR.md)
