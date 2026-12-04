# Funções e reutilização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Organizar lógica reutilizável com entradas e resultados explícitos

## Pré-requisitos

[Laços e iteração](../loops/README.pt-BR.md)

## Conceitos

Unidade reutilizável deve ter propósito nomeado, entradas explícitas, saída observável e contrato de status. Funções POSIX compartilham shell; rótulos e subrotinas CALL de CMD não são funções de primeira classe; funções PowerShell emitem objetos no fluxo de sucesso. Retornar dados difere de retornar status.

## Exemplos

Use workspace de treinamento novo, vazio e privado e shell dedicado sem elevação. Verifique caminho absoluto, todos os pais e interpretador confiável. Salve somente o exemplo fixo como script novo regular de link único (ASCII, LF para POSIX, CRLF para CMD). Execute no interpretador correspondente verificado, em processo separado não interativo sem perfis pessoais nem AutoRun, espere e confira status imediatamente. Não altere política de execução; se precondição falhar, apenas leia. Exemplos didáticos, não evidência nativa M05. Consulte [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Processe duas entradas fixas reutilizando a mesma unidade nomeada. A chamada CMD usa apenas argumentos literais confiáveis porque CALL reinterpreta texto de comando. A função PowerShell emite evento, depois script define explicitamente seu código de saída. Não trate return como saída de processo.

Bash / Zsh:

```bash
report() {
  if [ "$1" = ready ]; then printf '%s\n' process
  else printf '%s\n' skip; fi
}
report ready || exit 2
report pending || exit 2
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
call :report ready
if errorlevel 1 exit /b 2
call :report pending
if errorlevel 1 exit /b 2
exit /b 0
:report
if "%~1"=="ready" (echo process) else (echo skip)
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
$ErrorActionPreference = 'Stop'
function Write-Report($State) {
    if ($State -ceq 'ready') { Write-Output 'process' }
    else { Write-Output 'skip' }
}
Write-Report 'ready'
Write-Report 'pending'
exit 0
```

## Resultados esperados

Duas linhas em ordem: `process`, depois `skip`. Ambas chamadas retornam normalmente e script sai zero. Nenhum estado externo muda.

## Erros comuns

Não confunda status return POSIX com stdout, deixe CMD cair dentro da subrotina nem suponha que números de return PowerShell viram exit codes. Não use CALL ou nomes de função fornecidos por entrada não confiável.

## Segurança

Nunca execute scripts não confiáveis, interpole dados como comandos, use segredos, eleve ou altere configurações do sistema. Pare diante de status ou caminhos inesperados; limpe apenas artefatos próprios verificados. Checagens manuais não são atômicas contra substituição hostil.

## Atividade guiada

Escreva contrato entrada/saída em tabela. Rastreie chamadas e identifique ponto de sucesso do script. Descreva como trataria entrada inválida separada antes da chamada.

## Resumo

Reutilize lógica com entradas, resultado e status explícitos; mecanismos de shell diferem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Laços e iteração](../loops/README.pt-BR.md) · [Próxima: Tratamento de erros](../error-handling/README.pt-BR.md)
