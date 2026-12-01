# Caminhos e localizações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir caminhos relativos e absolutos entre plataformas

## Pré-requisitos

[Ambiente seguro de prática](../../m00/safe-workspace/README.pt-BR.md)

## Conceitos

Um caminho absoluto começa na raiz de um sistema de arquivos; um relativo é interpretado a partir da localização atual. No Windows, um caminho com raiz da unidade, como `C:\Users\student\lab`, difere de um relativo à unidade, como `C:lab`. Linux e macOS usam uma barra na raiz, por exemplo `/home/student/lab` ou `/Users/student/lab`. Um ponto indica o diretório atual e dois pontos o pai; nenhum garante confinamento. Coloque caminhos com espaços entre aspas. O PowerShell também possui provedores que não são sistemas de arquivos; permaneça no sistema de arquivos.

## Exemplos

Em uma pasta vazia nova de prática M00, inspecione a localização absoluta. Compare um filho hipotético chamado `notes.txt` com seu caminho completo. Estes comandos apenas mostram a localização.

CMD: `cd`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Location`.

Bash / Zsh: `pwd -P`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

A saída indica o diretório absoluto atual; separadores e letras de unidade variam. Um nome relativo sozinho não identifica um arquivo único.

## Erros comuns

Um caminho relativo à unidade no Windows não tem raiz da unidade; a expansão do til depende do shell. A sensibilidade a maiúsculas depende do sistema de arquivos e da configuração, não apenas do SO.

## Segurança

Não adivinhe uma raiz nem confie em prefixos de texto para decidir se um caminho é seguro. Resolva e inspecione a localização pretendida; não atravesse links ou junções.

## Atividade guiada

Anote o caminho absoluto do laboratório, depois os nomes relativos de dois filhos fictícios. Explique como cada um seria resolvido após mudar de diretório.

## Resumo

Caminhos absolutos e relativos expressam pontos de partida diferentes; sempre confira a localização atual.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Navegação em diretórios](../navigation/README.pt-BR.md)
