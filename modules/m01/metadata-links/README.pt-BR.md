# Metadados e links

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspecionar metadados e distinguir links de arquivos regulares

## Pré-requisitos

[Busca de arquivos](../search-files/README.pt-BR.md)

## Conceitos

Metadados incluem tamanho, tipo, datas e atributos. Permissões Unix e atributos/ACLs Windows não são equivalentes. Link simbólico guarda referência a outro caminho e pode apontar fora do laboratório ou estar quebrado; hard links são nomes para o mesmo arquivo subjacente, não ponteiros simbólicos. Junções Windows são outra forma de reparse point. Formatos/opções do stat GNU e BSD diferem; use saída padrão para inspeção.

## Exemplos

Crie workspace regular e note.txt fictício em laboratório novo. Inspecione o arquivo sem editar. CMD dir /al lista entradas reparse point e pode informar ausência; propriedades PowerShell variam por versão; ls -ld inspeciona a entrada nomeada. Demonstração opcional somente Unix: após verificar que link.txt está ausente, crie link simbólico relativo com `ln -s note.txt workspace/link.txt` e inspecione o próprio link com `ls -ld workspace/link.txt`. Não abra nem siga o link. Criar links no Windows não é obrigatório.

CMD: `dir /a workspace\note.txt`; `dir /al workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Item -LiteralPath workspace/note.txt | Select-Object Name,Length,Attributes,LinkType,Target`.

Bash / Zsh: `stat workspace/note.txt`; `ls -ld workspace/note.txt`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

O arquivo regular tem nome, tamanho e metadados; o link simbólico opcional é entrada distinta apontando para note.txt. Link e alvo não são equivalentes. Nenhuma data, sequência de permissões ou formato fixo é presumido.

## Erros comuns

Tamanho é em bytes, não quantidade de caracteres. Link pode parecer caminho regular; alguns comandos seguem links por padrão ou por opções. LinkType vazio não comprova segurança de todos os pais.

## Segurança

Não mude permissões, eleve privilégios, crie junções Windows, siga links ou exclua o alvo. Deixe o link opcional no laboratório e não reutilize essa árvore nas buscas recursivas anteriores.

## Atividade guiada

Compare metadados de dois arquivos regulares fictícios de tamanhos diferentes. Se usar a demonstração Unix opcional, identifique link e alvo relativo sem atravessá-lo.

## Resumo

Inspecione metadados e diferencie entradas de alvos; não suponha formatos ou semânticas de links idênticos entre plataformas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Busca de arquivos](../search-files/README.pt-BR.md)
