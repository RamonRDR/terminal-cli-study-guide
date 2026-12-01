# Criação de arquivos e diretórios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar arquivos fictícios e árvores de diretórios localmente

## Pré-requisitos

[Listagem de diretórios](../listing/README.pt-BR.md)

## Conceitos

Um diretório agrupa entradas; um arquivo guarda conteúdo e metadados. mkdir cria diretório, touch cria arquivo ausente mas atualiza datas se ele já existir, e New-Item cria o tipo solicitado. Echo do CMD com redirecionamento cria ou trunca arquivo; aqui cria apenas um novo texto fictício.

## Exemplos

Comece em um laboratório novo, vazio e conferido. Confirme que draft não existe, crie, verifique que é diretório regular e não link, depois crie new.txt ausente. Execute um comando por vez e pare em erros.

CMD: `mkdir draft`; `echo sample>draft\new.txt`; `dir /b draft`.

Windows PowerShell 5.1 / PowerShell 7: `New-Item -ItemType Directory -Path draft`; `New-Item -ItemType File -Path draft/new.txt`; `Get-ChildItem -LiteralPath draft`.

Bash / Zsh: `mkdir draft`; `touch draft/new.txt`; `ls draft`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

Um diretório draft novo contém new.txt. CMD escreve sample mais uma quebra de linha, enquanto os comandos PowerShell e Unix ilustrados criam arquivo vazio. Liste para verificar; são efeitos de conteúdo distintos.

## Erros comuns

Nomes existentes, permissões ou localização incorreta podem causar falhas. Redirecionamento pode truncar arquivo existente; touch não garante que um arquivo foi criado do zero.

## Segurança

Não sobrescreva dados existentes. Se algum nome existir, pare e use laboratório novo; nunca acrescente opções de força para fazer o exemplo funcionar.

## Atividade guiada

Repita em outro laboratório novo com diretório notes e arquivo de texto fictício ausente. Explique por que os conteúdos diferem entre comandos.

## Resumo

Crie, confira tipo e localização e só então crie o arquivo ausente pretendido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Listagem de diretórios](../listing/README.pt-BR.md) · [Próxima: Cópia e movimentação](../copy-move/README.pt-BR.md)
