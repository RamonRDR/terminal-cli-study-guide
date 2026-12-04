# Estrutura de scripts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer pontos de entrada e requisitos do interpretador

## Pré-requisitos

[Codificação e finais de linha](../../m02/encoding/README.pt-BR.md) · [Diagnóstico de ambiente](../../m03/environment-diagnostics/README.pt-BR.md) · [Fluxo de diagnóstico](../../m04/troubleshooting/README.pt-BR.md)

## Conceitos

Um script é uma sequência armazenada executada por um interpretador. Bash/Zsh usam sintaxe de shell; arquivos batch CMD usam rótulos e expansão percentual; scripts PowerShell usam cmdlets e objetos. Extensão ou shebang não comprova qual interpretador executou. Invocação explícita separa o arquivo do shell interativo atual.

## Exemplos

Use um workspace de treinamento novo, vazio e privado e um shell dedicado sem elevação. Siga as aulas de workspace seguro e ambiente descartável; verifique caminho absoluto, todos os pais e interpretador confiável. Salve apenas o script fixo abaixo como arquivo novo regular de link único, texto ASCII, LF para POSIX e CRLF para CMD; PowerShell pode usar ASCII com CRLF. Invoque no interpretador confiável correspondente em processo separado não interativo sem perfis pessoais nem AutoRun, espere conclusão e confira status imediatamente. Não altere política de execução; se política ou precondições impedirem execução, apenas leia. São exemplos didáticos, não evidência nativa M05. Os futuros testes representativos estão na [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Salve o exemplo correspondente como `hello.sh`, `hello.cmd` ou `hello.ps1`. Use Bash ou Zsh absoluto verificado com opções de inicialização sem perfil, CMD verificado com `/d /v:off /c` ou PowerShell verificado com `-NoProfile -NonInteractive -File` e caminho verificado do script entre aspas. Não carregue o script na sessão atual. Em POSIX a invocação explícita do interpretador não requer permissão de execução no script.

Bash / Zsh:

```bash
printf '%s\n' 'ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
echo ready
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
Write-Output 'ready'
exit 0
```

## Resultados esperados

Uma linha `ready`, status zero. LF ou CRLF depende do ambiente; texto de sucesso sozinho não prova sucesso.

## Erros comuns

Não execute sintaxe batch no Bash, suponha que sh significa Bash ou invoque apenas pela extensão. BOM ou quebra de linha errada pode afetar parsing. Não contorne política PowerShell bloqueada.

## Segurança

Nunca execute scripts não confiáveis, interpole dados como comandos, use segredos reais, eleve ou altere configurações do sistema. Pare diante de saída, status, tipo ou caminho inesperado; limpe apenas arquivos próprios verificados, não entradas desconhecidas. Checagens manuais não são atômicas contra substituição concorrente hostil.

## Atividade guiada

Identifique interpretador, caminho do script, linha esperada e status antes de executar uma vez. Registre apenas resultados lógicos, não caminhos da máquina. Se não puder executar, preveja no papel.

## Resumo

Script tem interpretador explícito, ponto de entrada controlado e status observável.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Argumentos e entrada](../script-arguments/README.pt-BR.md)
