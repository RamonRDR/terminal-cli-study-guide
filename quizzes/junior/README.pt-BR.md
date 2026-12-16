# Quizzes Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Avaliar conhecimentos fundamentais de comandos e segurança

## Pré-requisitos

[Ambiente seguro de prática](../../modules/m00/safe-workspace/README.pt-BR.md)

## Instruções

Responda antes de consultar o gabarito público. Cada acerto vale um ponto, senão zero; informe x/12. Escolhas são IDs estáveis de opção, respostas Boolean são valores true/false reais e textos correspondem exatamente a uma string aceita. Não implica execução shell, correção por IA ou certificação profissional.

## Questões

### QJ01 · Distinguir terminal, shell e SO

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Terminal, shell e CLI](../../modules/m00/terminal-concepts/README.pt-BR.md)

Qual afirmação distingue terminal, shell e SO?

- A. Terminal é o SO.
- B. Terminal oferece interface, shell interpreta comandos, SO gerencia recursos.
- C. Shell é apenas a janela.
- D. CLI exige gráficos.

### QJ02 · Identificar o shell real, não o emulador

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Escolha do shell](../../modules/m00/shell-selection/README.pt-BR.md)

Uma aba do Windows Terminal está aberta. Como distinguir Windows PowerShell 5.1 de PowerShell 7?

- A. Esquema de cores.
- B. Nome do aplicativo terminal.
- C. Pasta atual.
- D. Inspecionar versão real e identidade do executável.

### QJ03 · Identificar comando, opção e argumento

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Anatomia de comandos](../../modules/m00/command-anatomy/README.pt-BR.md)

No Bash, identifique comando, opção e operando de caminho em `ls -l notes`, respectivamente.

- A. `ls`, `-l`, `notes`
- B. `notes`, `ls`, `-l`
- C. `-l`, `notes`, `ls`
- D. Os três são comandos.

### QJ04 · Prever um caminho literal com espaços em shell indicado

Dificuldade: Intermediária · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Aspas e escape](../../modules/m00/quoting-escaping/README.pt-BR.md)

No Bash, com `cat` verificado e arquivo regular de lab `task note.txt`, qual escrita envia um nome literal sem expansão?

- A. `cat task note.txt`
- B. `cat task*`
- C. `cat 'task note.txt'`
- D. `cat '$filename'`

### QJ05 · Resolver caminho relativo a partir de cwd fictício

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Caminhos e localizações](../../modules/m01/paths/README.pt-BR.md)

Cwd POSIX fictício é `/lab/data`, sem links. Onde `../notes` resolve?

- A. `/lab/data/notes`
- B. `/lab/data`
- C. `/notes`
- D. `/lab/notes`

### QJ06 · Distinguir nomes ocultos e atributos Windows

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Listagem de diretórios](../../modules/m01/listing/README.pt-BR.md)

Qual compara corretamente dotfiles POSIX e atributos Hidden Windows?

- A. Todo dotfile tem Hidden Windows.
- B. Ponto inicial é convenção POSIX; Hidden Windows é metadado.
- C. Nome sozinho prova atributo Windows.
- D. Arquivos ocultos não podem ser listados.

### QJ07 · Escolher cópia verificada sem sobrescrita

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Cópia e movimentação](../../modules/m01/copy-move/README.pt-BR.md)

Origem regular verificada tem destino de cópia existente inesperado. O que é seguro?

- A. Parar; inspecionar conflito e verificar destino ausente separado.
- B. Forçar sobrescrita.
- C. Excluir destino automaticamente.
- D. Copiar para todos diretórios próximos.

### QJ08 · Distinguir anexação de sobrescrita sem tocar a entrada

Dificuldade: Intermediária · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Redirecionamento](../../modules/m02/redirection/README.pt-BR.md)

No Bash, `out.txt` privado verificado contém uma linha. Qual operador anexa stdout sem tocar entrada `records.txt`?

- A. `> out.txt`
- B. `< out.txt`
- C. `>> out.txt`
- D. `> records.txt`

### QJ09 · Julgar se diretório inesperado é alvo seguro de exclusão

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [Exclusão segura](../../modules/m01/delete-safely/README.pt-BR.md)

Caminho de arquivo descartável resolve inesperadamente para diretório. É seguro passá-lo a comando de exclusão sem verificações.

Escolha um valor Boolean: true ou false.

### QJ10 · Reconhecer por que listagens integrais do ambiente expõem segredos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [Variáveis de ambiente](../../modules/m03/environment/README.pt-BR.md)

Listagem integral do ambiente pode expor credenciais mesmo quando só um marcador fictício é necessário.

Escolha um valor Boolean: true ou false.

### QJ11 · Informar o token exato do status observado do filho

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto exato.

Referências curriculares: [Status de saída](../../modules/m00/exit-status/README.pt-BR.md)

Subshell Bash `(exit 7)` termina. Informe token decimal de `$?` imediato, sem espaços.

Informe somente o texto exato solicitado (sensível a caixa, sem trim ou conversão de tipo implícitos).

### QJ12 · Informar o comando fixo exato de ajuda e descoberta em shell indicado

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto exato.

Referências curriculares: [Ajuda e descoberta de comandos](../../command-reference/command-discovery/README.pt-BR.md)

Informe o comando Bash fixo M08 de descoberta: `command` com opção `-v` e operando `printf`, espaços ASCII simples, sem aspas externas.

Informe somente o texto exato solicitado (sensível a caixa, sem trim ou conversão de tipo implícitos).

## Gabarito

**QJ01 · Resposta:** B.

B separa interface, interpretador e recursos. A confunde interface com SO; C confunde shell com emulador; D exige gráficos indevidamente.

**QJ02 · Resposta:** D.

D verifica o interpretador; `$PSVersionTable.PSVersion` informa versão. A é visual; B identifica emulador; C identifica localização.

**QJ03 · Resposta:** A.

A identifica nome do comando, opção de listagem longa e operando de caminho; se ls resolve para executável, alias ou função depende do shell. B torna caminho comando; C torna opção comando; D ignora papéis dos argumentos.

**QJ04 · Resposta:** C.

C agrupa nome literal. A divide em dois argumentos; B expande glob; D fornece `$filename` literal, não o nome. Aspas CMD diferem.

**QJ05 · Resposta:** D.

D sobe um pai e seleciona notes. A omite pai; C sobe dois níveis; B omite filho. Não prova existência ou permissão.

**QJ06 · Resposta:** B.

B distingue nome de metadado. A e C inferem atributos por nomes; D ignora opções explícitas de listagem.

**QJ07 · Resposta:** A.

A preserva entrada inesperada; verifique bytes após cópia aprovada. B destrói dados anteriores; C exclui item não verificado; D amplia escopo.

**QJ08 · Resposta:** C.

C anexa à saída verificada. A trunca; B redireciona entrada; D arrisca truncar origem. Regras de encoding diferem por shell.

**QJ09 · Resposta:** false.

Falso: pare e preserve alvo; CMD `del` pode atuar no conteúdo do diretório. Verdadeiro ignora tipo e propriedade.

**QJ10 · Resposta:** true.

Verdadeiro: variáveis alheias podem conter segredos; use allowlist fictícia em filho descartável. Falso presume valores herdados seguros.

**QJ11 · Resposta:** `7`.

O filho sai explicitamente 7; capture imediatamente. `0` e `True` não representam status; não diagnostica causa.

**QJ12 · Resposta:** `command -v printf`.

A invocação documentada observa resolução, não identidade confiável ou certificação entre shells. Outras grafias podem funcionar, mas não são a transcrição exata pedida.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próximo: Quizzes Mid-level](../mid/README.pt-BR.md)
