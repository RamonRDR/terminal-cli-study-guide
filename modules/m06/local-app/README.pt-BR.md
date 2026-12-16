# Ciclo de aplicação local

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Planejar iniciar, verificar e encerrar uma aplicação local descartável

## Pré-requisitos

[Contexto de CLI de runtimes](../runtime-cli/README.pt-BR.md)

## Conceitos

Ciclo local inclui preparação, início, prontidão, verificação, encerramento cooperativo, saída confirmada e cleanup. Existência de processo não é prontidão, solicitação de stop não prova saída e PID isolado não identifica processo próprio. Script de shell finito em foreground ilustra ciclo simples sem Python.

## Exemplos

Alternativa manual ao aluno sem Python: em workspace privado verificado e shell dedicado confiável, script fixo em foreground correspondente emite três marcadores estado/resultado e retorna naturalmente. É demonstração de sequência de estados finita, não aplicação em background independente ou verificação externa de prontidão. Salve como script ASCII regular próprio novo com LF para POSIX/PowerShell e CRLF para CMD apenas se precondições M05 satisfeitas; invoque com interpretador verificado sem mudanças de política, registre status final; senão apenas leia. Sem jobs em background ou rede.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```bash
printf '%s\n' 'state=ready'
printf '%s\n' 'result=ok'
printf '%s\n' 'state=stopped'
```

```batch
@echo off
echo state=ready
echo result=ok
echo state=stopped
```

```powershell
Write-Output 'state=ready'
Write-Output 'result=ok'
Write-Output 'state=stopped'
```

## Resultados esperados

Três linhas lógicas state=ready, result=ok, state=stopped e conclusão bem-sucedida no exemplo fixo foreground. Marcadores isolados não são evidência externa de processo. O harness S3 separado, homologado no CI da Sprint 08, usou filho direto próprio retido, identidade/prontidão, check nativo shell, encerramento cooperativo, saída/status reais, timeout e cleanup; supervisão harness distinta de observação nativa. Sem seis gerenciadores nativos independentes.

## Erros comuns

Não use espera fixa como prova de prontidão, confunda marcador stop impresso com saída confirmada ou pare processos por nome/PID antigo. Exemplo foreground não alega gestão de serviços ou controle background.

## Segurança

Somente filho direto próprio descartável; nunca mate processos alheios, abra portas de escuta, inicie serviços persistentes ou exija elevação. Confirme propriedade/identidade antes de stop; se incerto pare exercício, não processo arbitrário. Cleanup QA limitado não é sandbox de código hostil.

## Atividade guiada

Desenhe estados ausente, iniciando, pronto, encerrando, finalizado. Para cada indique observação distinta, timeout e resposta segura à falha. Compare marcadores foreground com a evidência S3 supervisionada mais forte, homologada separadamente; este trecho exato não foi executado pelo CI. Sem instalar Python.

## Resumo

Inicie, observe prontidão, encerre cooperativamente, confirme saída e limpe somente estado próprio; marcadores isolados não provam saída.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Contexto de CLI de runtimes](../runtime-cli/README.pt-BR.md) · [Próximo: Dados estruturados na CLI](../structured-data/README.pt-BR.md)
