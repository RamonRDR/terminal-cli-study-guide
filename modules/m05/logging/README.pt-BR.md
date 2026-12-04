# Logs e observabilidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar eventos úteis sem dados sensíveis

## Pré-requisitos

[Tratamento de erros](../error-handling/README.pt-BR.md)

## Conceitos

Observabilidade responde o que aconteceu, se houve sucesso e qual etapa lógica falhou. Evento útil tem nome estável, categoria e resultado; horários ou IDs de execução podem ajudar em sistemas reais, mas não devem expor dados pessoais. stdout é canal de resultado e stderr pode carregar diagnóstico limitado; mensagem em stderr não é status de saída.

## Exemplos

Use workspace de treinamento novo, vazio e privado e shell dedicado sem elevação. Verifique caminho absoluto, todos os pais e interpretador confiável. Salve somente o exemplo fixo como script novo regular de link único (ASCII, LF para POSIX, CRLF para CMD). Execute no interpretador correspondente verificado, em processo separado não interativo sem perfis pessoais nem AutoRun; espere e confira status imediatamente. Não altere política de execução; se precondições falharem, apenas leia. Exemplos didáticos, não evidência nativa M05. Consulte [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

A operação fictícia tem sucesso e emite evento fixo em stderr seguido de resultado fixo em stdout. Capture canais separadamente se ambiente permitir; caso contrário, preveja conteúdo no papel. Compare com falha explícita da aula anterior.

Bash / Zsh:

```bash
printf '%s\n' 'event=completed category=demo' >&2
printf '%s\n' 'ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
>&2 echo event=completed category=demo
echo ready
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
[Console]::Error.WriteLine('event=completed category=demo')
Write-Output 'ready'
exit 0
```

## Resultados esperados

stdout contém `ready`; stderr contém `event=completed category=demo`; saída zero. Cada canal tem uma linha. Canal diagnóstico não vazio é permitido neste contrato específico documentado, não em todo script.

## Erros comuns

Não combine streams antes de conferir papéis, despeje ambiente ou registre mensagens brutas de exceção. Não infira sucesso de evento completed sem status. Streams warning, verbose e information do PowerShell não são simplesmente idênticos a stderr nativo.

## Segurança

Use categorias fictícias fixas e registros limitados. Nunca registre credenciais, tokens, caminhos brutos, nomes de host/usuário, ambiente completo ou entrada arbitrária. Mantenha capturas privadas e limpe somente artefatos próprios verificados. Sem serviço externo de logs.

## Atividade guiada

Monte tabela de três colunas evento, resultado e status para sucesso e falha anterior. Decida informação mínima necessária ao mantenedor sem expor dados da máquina.

## Resumo

Registre o necessário, separe resultados e diagnósticos, preserve status e omita dados sensíveis.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tratamento de erros](../error-handling/README.pt-BR.md) · [Próxima: Idempotência e simulação](../idempotency/README.pt-BR.md)
