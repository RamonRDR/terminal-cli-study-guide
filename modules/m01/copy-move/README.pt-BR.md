# Cópia e movimentação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Copiar, mover e renomear arquivos descartáveis com verificação

## Pré-requisitos

[Criação de arquivos e diretórios](../create-files/README.pt-BR.md)

## Conceitos

Copiar duplica dados preservando a origem; mover muda localização ou nome. Um destino existente pode mudar o efeito, inclusive sobrescrever ou colocar arquivo dentro de diretório. Cópia entre sistemas de arquivos pode não preservar todos os metadados; mover entre sistemas pode copiar e remover em vez de renomear atomicamente.

## Exemplos

Prepare um laboratório novo com pasta regular workspace contendo note.txt fictício. Confira que copy.txt e renamed.txt não existem e nenhum item é link. Copie, inspecione os dois arquivos e compare conteúdo, depois mova apenas a cópia. Pare se falhar ou pedir sobrescrita.

CMD: `copy /-y workspace\note.txt workspace\copy.txt`; `move /-y workspace\copy.txt workspace\renamed.txt`; `dir /b workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Copy-Item -LiteralPath workspace/note.txt -Destination workspace/copy.txt -ErrorAction Stop`; `Move-Item -LiteralPath workspace/copy.txt -Destination workspace/renamed.txt -ErrorAction Stop`; `Get-ChildItem -LiteralPath workspace`.

Bash / Zsh: `cp -i workspace/note.txt workspace/copy.txt`; `mv -i workspace/copy.txt workspace/renamed.txt`; `ls workspace`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

note.txt permanece igual; copy.txt existe após copiar e desaparece após mover; renamed.txt tem o mesmo texto fictício. Confira nomes e conteúdos pelo gerenciador ou editor.

## Erros comuns

Colisões de destino e separador final de diretório podem mudar o comportamento. Confirmações de sobrescrita variam por shell; PowerShell sem Force não garante ausência de sobrescrita em todos os casos.

## Segurança

Nunca aprove sobrescrita nesta atividade. Não use cópia recursiva, curingas ou links; mantenha original e novos destinos dentro do laboratório.

## Atividade guiada

Após verificar que o original permanece, faça segunda cópia com nome livre e renomeie. Explique a diferença entre duplicação e realocação.

## Resumo

Copiar e mover são operações diferentes; confira origem, destino, conteúdo e nomes finais.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Criação de arquivos e diretórios](../create-files/README.pt-BR.md) · [Próxima: Exclusão segura](../delete-safely/README.pt-BR.md)
