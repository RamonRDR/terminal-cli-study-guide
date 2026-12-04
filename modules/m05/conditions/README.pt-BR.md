# Condicionais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Expressar decisões com condições explícitas e verificações de status

## Pré-requisitos

[Argumentos e entrada](../script-arguments/README.pt-BR.md)

## Conceitos

Uma condição escolhe um ramo. Testes POSIX retornam status; CMD compara valores ou testa errorlevel; expressões PowerShell avaliam booleanos. Status não zero não é número impresso, e CMD `if errorlevel 2` significa pelo menos 2.

## Exemplos

Use um workspace de treinamento novo, vazio e privado e um shell dedicado sem elevação. Siga as aulas de workspace seguro e ambiente descartável; verifique caminho absoluto, todos os pais e interpretador confiável. Salve apenas o script fixo abaixo como arquivo novo regular de link único, texto ASCII, LF para POSIX e CRLF para CMD; PowerShell pode usar ASCII com CRLF. Invoque no interpretador confiável correspondente em processo separado não interativo sem perfis pessoais nem AutoRun, espere conclusão e confira status imediatamente. Não altere política de execução; se política ou precondições impedirem execução, apenas leia. São exemplos didáticos, não evidência nativa M05. Os futuros testes representativos estão na [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Use valor fixo `ready` no script abaixo, depois crie cópia nova separada mudando apenas o literal para `pending`. Ambos os ramos são decisões normais, não falhas de execução.

Bash / Zsh:

```bash
state=ready
if [ "$state" = ready ]; then
  printf '%s\n' 'process'
else
  printf '%s\n' 'skip'
fi
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "state=ready"
if "%state%"=="ready" (echo process) else (echo skip)
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
$state = 'ready'
if ($state -ceq 'ready') { Write-Output 'process' }
else { Write-Output 'skip' }
exit 0
```

## Resultados esperados

Ready imprime `process`; pending imprime `skip`; ambos status zero. Decisão negativa bem-sucedida difere de comando que falhou.

## Erros comuns

Não compare texto true com status de shell. No CMD evite expansão percentual desatualizada dentro de blocos; PowerShell `$?` e `$LASTEXITCODE` têm significados diferentes. Use comparações explícitas, não valor lógico de texto não vazio.

## Segurança

Nunca execute scripts não confiáveis, interpole dados como comandos, use segredos reais, eleve ou altere configurações do sistema. Pare diante de saída, status, tipo ou caminho inesperado; limpe apenas arquivos próprios verificados, não entradas desconhecidas. Checagens manuais não são atômicas contra substituição concorrente hostil.

## Atividade guiada

Preveja cada ramo e explique por que status zero é válido nos dois. Descreva falha de entrada separada status 2 sem transformar exemplo em erro.

## Resumo

Condições descrevem decisões; status descreve sucesso ou falha de execução.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Argumentos e entrada](../script-arguments/README.pt-BR.md) · [Próxima: Laços e iteração](../loops/README.pt-BR.md)
