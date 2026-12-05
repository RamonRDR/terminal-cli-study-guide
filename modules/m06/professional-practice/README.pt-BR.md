# Práticas profissionais de CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar fluxo local quanto a segurança, clareza e verificação

## Pré-requisitos

[Fluxos CLI reproduzíveis](../reproducibility/README.pt-BR.md)

## Conceitos

Prática profissional CLI combina intenção previsível, menor privilégio, verificação explícita e documentação reproduzível. Boa revisão distingue efeito pretendido de evidência real e explica tratamento de falha. Comando bem-sucedido não autoriza alterar ambiente compartilhado.

## Exemplos

Checklist documental para fluxo fictício somente leitura; bloco é contrato proposto, não script. Revise identidade de ferramenta, cwd, entradas confiáveis, aspas, resultado exato esperado, status explícito de falha, execução limitada e cleanup próprio antes de executar comando. Compare com atividades M06 anteriores. Sem instalação ou execução obrigatória.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```text
intent=inspect fictional report
input=demo report.txt
expected=ready
effect=read-only
missing-input=stop
cleanup=owned workspace only
evidence=manual or unverified
```

## Resultados esperados

Revisor identifica fixture própria, efeito somente leitura, resultado esperado, condição de parada e escopo cleanup sem caminhos privados. Evidência ausente permanece não verificada. S1–S4 futuros cobrem operações representativas, não cada ferramenta ou prática profissional.

## Erros comuns

Não rotule exemplo manual como homologado nativamente, trate status verde como aprovação, esconda falha, pule cleanup ou suponha um SO/shell provar outro. Não misture slots planejados com invocações reais.

## Segurança

Use menor privilégio e escopo explícito; sem elevação, código arbitrário, rede externa, credenciais reais, mudanças globais, exclusão ampla ou serviços persistentes. Encaminhe estado inseguro/desconhecido em vez de improvisar. Mantenha limites aprovados e contextos não verificados visíveis.

## Atividade guiada

Revise contrato proposto com cinco perguntas: ferramenta confiável, workspace correto, saída/status esperado explícito, falha e cleanup, classe de evidência. Marque cada como verificado, manual/documental ou não verificado, com motivo. Explique por que mudança de entrada ou identidade exige nova conferência. Não alegue execução real se apenas leitura.

## Resumo

Trabalho profissional CLI é contrato verificável: intenção, pré-requisitos, efeitos, evidência e falha segura.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fluxos CLI reproduzíveis](../reproducibility/README.pt-BR.md)
