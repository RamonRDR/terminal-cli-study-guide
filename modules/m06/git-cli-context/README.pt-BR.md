# Contexto da CLI do Git

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer comandos opcionais de fluxo Git e referenciar o guia Git independente

## Pré-requisitos

[Terminal integrado ao editor](../editor-terminal/README.pt-BR.md)

## Conceitos

Git é CLI opcional de controle de versões. Shell fornece argumentos e cwd; Git interpreta contexto do repositório, working tree, índice e histórico local. Guia de terminal ensina invocação e inspeção, Git Study Guide independente ensina Git.

## Exemplos

Referência documental, não prática obrigatória: comandos abaixo ilustram versão, raiz do repositório, status e diff local limitado a demo.txt. Não execute contra este guia ou repositório arbitrário. Se Git instalado e já houver repositório descartável confiável verificado com dados fictícios e configuração confiável, consulte guia independente para prática manual. Senão leia o exemplo. Primeira opção suprime locks opcionais em status; diff desativa diff externo/conversão de texto e pager. Não são garantias universais de ausência de escrita.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md) · [Git Study Guide](https://github.com/RamonRDR/git-study-guide)

```text
git --version
git rev-parse --show-toplevel
git --no-optional-locks status --short
git --no-pager diff --no-ext-diff --no-textconv -- demo.txt
```

## Resultados esperados

Versão depende da instalação; rev-parse identifica raiz somente em repositório. Status curto limpo ou diff vazio pode ser válido; fora de repositório consulta de contexto falha. Git opcional é documental aqui, sem gate Git nativo M06 ou crédito de execução.

## Erros comuns

Não confunda cwd do shell e raiz do repositório, diff vazio e comando falho, estado local e remoto. Status/diff não ensinam staging ou publicação. Não suponha aliases ou configuração Git seguros em repositórios desconhecidos.

## Segurança

Sem clone, fetch, push, acesso remoto, credenciais, mudanças de configuração, hooks, staging, commit, reset ou clean nesta aula. Use executável/configuração confiável ou apenas leia; não compartilhe caminhos ou diffs privados.

## Atividade guiada

No papel identifique comando que observa versão, raiz, status e mudança. Explique identificar contexto errado antes de modificar. Se Git ausente, complete mesma atividade sem instalação. Continue estudo específico Git no guia independente.

## Resumo

Git é ferramenta especializada opcional; identifique contexto antes de invocar e mantenha estudo de terminal independente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Terminal integrado ao editor](../editor-terminal/README.pt-BR.md) · [Próximo: Contexto de CLI de runtimes](../runtime-cli/README.pt-BR.md)
