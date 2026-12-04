# Argumentos e entrada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Validar argumentos de scripts e tratar entradas ausentes

## Pré-requisitos

[Estrutura de scripts](../script-basics/README.pt-BR.md)

## Conceitos

Argumentos são dados posicionais, não código executável. Valide quantidade e valores permitidos antes de usar. POSIX usa `$#` e `$1` entre aspas; CMD usa parâmetros batch como `%~1`; PowerShell tem `$args` e parâmetros nomeados. Ausente e vazio podem diferir; este exercício considera ambos inválidos.

## Exemplos

Use um workspace de treinamento novo, vazio e privado e um shell dedicado sem elevação. Siga as aulas de workspace seguro e ambiente descartável; verifique caminho absoluto, todos os pais e interpretador confiável. Salve apenas o script fixo abaixo como arquivo novo regular de link único, texto ASCII, LF para POSIX e CRLF para CMD; PowerShell pode usar ASCII com CRLF. Invoque no interpretador confiável correspondente em processo separado não interativo sem perfis pessoais nem AutoRun, espere conclusão e confira status imediatamente. Não altere política de execução; se política ou precondições impedirem execução, apenas leia. São exemplos didáticos, não evidência nativa M05. Os futuros testes representativos estão na [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Use um script novo `args.sh`, `args.cmd` ou `args.ps1`. Execute apenas com o token fixo `demo`, depois sem argumentos. O exemplo CMD pressupõe exatamente essas entradas confiáveis, não texto arbitrário com metacaracteres ou argumentos extras; não é validador geral. POSIX e PowerShell verificam quantidade e valor.

Bash / Zsh:

```bash
if [ "$#" -ne 1 ] || [ "$1" != demo ]; then
  printf '%s\n' 'invalid input' >&2
  exit 2
fi
printf '%s\n' 'accepted'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
if not "%~1"=="demo" goto invalid
echo accepted
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
if ($args.Count -ne 1 -or $args[0] -cne 'demo') {
    [Console]::Error.WriteLine('invalid input')
    exit 2
}
Write-Output 'accepted'
exit 0
```

## Resultados esperados

Com `demo`: accepted em stdout, stderr vazio, status zero. Ausente: stdout vazio, invalid input em stderr, status 2. Sem alterações de arquivos.

## Erros comuns

Não confunda aspas com validação. Expansão percentual CMD pode reintroduzir metacaracteres; não passe strings externas ou controladas por usuário a este batch. Evite defaults não verificados e imprimir entrada bruta em erros.

## Segurança

Nunca execute scripts não confiáveis, interpole dados como comandos, use segredos reais, eleve ou altere configurações do sistema. Pare diante de saída, status, tipo ou caminho inesperado; limpe apenas arquivos próprios verificados, não entradas desconhecidas. Checagens manuais não são atômicas contra substituição concorrente hostil.

## Atividade guiada

Faça tabela de duas linhas para entrada fixa válida e ausente. Execute apenas esses casos se precondições forem atendidas e compare stdout, stderr e status.

## Resumo

Valide dados antes do uso; entrada obrigatória ausente é falha explícita.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Estrutura de scripts](../script-basics/README.pt-BR.md) · [Próxima: Condicionais](../conditions/README.pt-BR.md)
