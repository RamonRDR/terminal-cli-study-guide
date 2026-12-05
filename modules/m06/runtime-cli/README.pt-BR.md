# Contexto de CLI de runtimes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar pontos de entrada de runtimes e execução dependente de versão

## Pré-requisitos

[Contexto da CLI do Git](../git-cli-context/README.pt-BR.md)

## Conceitos

Runtime executa programa de linguagem; shell seleciona executável, passa argumentos e observa exit status. Pontos de entrada diferem por plataforma e instalação; python, python3 e launcher Windows py não são garantias intercambiáveis. Node.js e npm são distintos: runtime versus ferramenta de pacotes.

## Exemplos

Exemplos somente documentais: primeiras linhas ilustram consultas de versão, segundos programas inline fixos imprimem uma linha sem dependências de aplicação. Nomes ilustrativos, não caminhos absolutos confiáveis; não execute por copiar. Se runtime opcional já instalado e verificado independentemente, consulte documentação da versão, use executável absoluto verificado e sessão privada isolada; senão compare no papel. Flags Python ilustram isolamento/sem imports site/sem bytecode, não sandbox de segurança. Sem comandos npm ou pacotes.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```text
python --version
node --version
```

```text
python -I -S -B -c "print('ready')"
node -e "console.log('ready')"
```

## Resultados esperados

Consultas devem reportar versões instaladas se ponto de entrada existe e é confiável; programas fixos pretendem uma linha ready e status zero. Runtime ausente não é pré-requisito do aluno falho. S1 cobre resolução representativa, não todos comandos de runtimes. Não implica homologação nativa Python ou Node.js em M06.

## Erros comuns

Não suponha python como Python 3, launcher como interpretador ou npm como Node.js. Não deduza suporte de versão pelo nome, nem execute código inline de entrada externa.

## Segurança

Nunca instale runtime/dependência ausente nesta aula, execute scripts não confiáveis, use registros de pacotes, mude configuração de ambiente ou publique caminhos privados absolutos. Exemplos documentais salvo precondições locais verificadas independentemente; sem eval ou código arbitrário.

## Atividade guiada

Escreva contrato de runtime opcional: ponto de entrada, consulta de versão, argumentos fixos, saída/status esperados e alternativa ausente. Se ausente, complete no papel. Identifique parte do shell e parte do runtime.

## Resumo

Disponibilidade de runtime é opcional; verifique ponto de entrada e contrato de invocação em vez de supor sintaxe compartilhada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Contexto da CLI do Git](../git-cli-context/README.pt-BR.md) · [Próximo: Ciclo de aplicação local](../local-app/README.pt-BR.md)
