# Tratamento de erros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Tratar falhas sem mascarar status de saída

## Pré-requisitos

[Funções e reutilização](../functions/README.pt-BR.md)

## Conceitos

Tratamento de falhas preserva evidência da operação malsucedida. POSIX `$?` e CMD `%ERRORLEVEL%` devem ser capturados imediatamente; PowerShell `$?` descreve sucesso da última operação e `$LASTEXITCODE` o último programa nativo ou saída explícita de script, não todo cmdlet. Log posterior bem-sucedido não deve apagar falha anterior.

## Exemplos

Use workspace de treinamento novo, vazio e privado e shell dedicado sem elevação. Verifique caminho absoluto, todos os pais e interpretador confiável. Salve somente o exemplo fixo como script novo regular de link único (ASCII, LF para POSIX, CRLF para CMD). Execute no interpretador correspondente verificado, em processo separado não interativo sem perfis pessoais nem AutoRun, espere e confira status imediatamente. Não altere política de execução; se precondição falhar, apenas leia. Exemplos didáticos, não evidência nativa M05. Consulte [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Simule falha benigna intencional, não recurso real ausente. Função POSIX e subrotina CMD retornam 7; PowerShell captura erro sintético terminante e mapeia para saída explícita 7. Categoria de erro é fixa, não texto bruto da exceção.

Bash / Zsh:

```bash
simulate() { return 7; }
simulate
rc=$?
if [ "$rc" -ne 0 ]; then
  printf '%s\n' 'event=failed category=demo' >&2
fi
exit "$rc"
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "ERRORLEVEL="
call :simulate
set "rc=%ERRORLEVEL%"
if not "%rc%"=="0" >&2 echo event=failed category=demo
exit /b %rc%
:simulate
exit /b 7
```

PowerShell 5.1 / 7:

```powershell
try {
    throw 'demo failure'
} catch {
    [Console]::Error.WriteLine('event=failed category=demo')
    exit 7
}
exit 0
```

## Resultados esperados

Sem stdout, um diagnóstico fixo em stderr, saída de processo 7. Escrita bem-sucedida do diagnóstico não é conclusão bem-sucedida. Status PowerShell é mapeamento explícito, não exit code nativo de cmdlet.

## Erros comuns

Não leia status após outra operação, dependa de errexit POSIX como estratégia completa, use variável CMD desatualizada em bloco nem suponha que catch captura todo erro PowerShell não terminante sem `-ErrorAction Stop` quando aplicável.

## Segurança

Nunca execute scripts não confiáveis, interpole dados como comandos, use segredos, eleve ou altere configurações do sistema. Pare diante de status ou caminhos inesperados; limpe apenas artefatos próprios verificados. Checagens manuais não são atômicas contra substituição hostil.

## Atividade guiada

Compare falha controlada com script status zero da primeira aula. Explique como chamador distingue sucesso e falha mesmo se ambos emitem mensagem.

## Resumo

Capture ou mapeie falha imediatamente, emita diagnóstico limitado e preserve status não zero.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Funções e reutilização](../functions/README.pt-BR.md) · [Próxima: Logs e observabilidade](../logging/README.pt-BR.md)
