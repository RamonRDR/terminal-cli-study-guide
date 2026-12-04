# Automação portável

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar intenção lógica de implementação por shell e testar premissas

## Pré-requisitos

[Conceitos de agendamento](../scheduling/README.pt-BR.md)

## Conceitos

Automação portável compartilha contrato lógico, não necessariamente sintaxe. Especifique entrada, saída, status, encoding, efeitos e ambiente suportado; escolha implementação por família de shell. Bash Linux, Bash/Zsh macOS, CMD, Windows PowerShell 5.1 e PowerShell 7 são contextos nativos planejados, não garantia sobre outras versões ou emuladores.

## Exemplos

Use workspace novo, vazio, privado verificado e shell dedicado sem elevação. Siga precondições de workspace seguro e ambiente; confira todos os componentes do caminho e interpretador absoluto confiável. Salve script fixo correspondente como arquivo ASCII novo regular de link único, LF para POSIX e CRLF para CMD. Invoque em processo separado não interativo sem perfis pessoais nem AutoRun, com argumento único fixo entre aspas `"demo report"`, espere e confira status. Não altere política de execução. Se condições falharem, apenas leia. CMD aceita somente os dois casos fixos de treino abaixo (literal entre aspas e ausência de argumento); nunca passe texto arbitrário. Trechos didáticos, não evidência nativa.

[especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Bash / Zsh:

```bash
if [ "$#" -ne 1 ] || [ "$1" != 'demo report' ]; then
  printf '%s\n' 'invalid input' >&2; exit 2
fi
printf '%s\n' 'report=ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
if not "%~1"=="demo report" goto invalid
echo report=ready
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
if ($args.Count -ne 1 -or $args[0] -cne 'demo report') {
    [Console]::Error.WriteLine('invalid input'); exit 2
}
Write-Output 'report=ready'
exit 0
```

## Resultados esperados

Para argumento fixo entre aspas: uma linha stdout `report=ready`, stderr vazio e status zero. Sem argumento: stdout vazio, uma linha stderr `invalid input` e status 2. Sem mudança de fixture. Compare linhas lógicas reconhecendo LF/CRLF e diferenças entre streams nativos e objetos; bytes exatos e status serão conferidos pelos testes representativos posteriores.

## Erros comuns

Não copie flags Unix para Windows, suponha aliases equivalentes, descarte stderr ou normalize diferenças significativas de saída. Expansão percentual CMD não é parser seguro de entrada arbitrária; versão PowerShell e passagem de argumentos nativos podem diferir. Não suponha regras iguais de inicialização ou aspas.

## Segurança

Use apenas scripts, entradas fixas e interpretadores confiáveis; nunca execute texto não confiável como comandos, eleve, altere política, contate serviços externos ou exponha dados pessoais. Pare se premissas falharem; limpe somente artefatos próprios verificados. Não alegue certificação de Git Bash, WSL ou emuladores.

## Atividade guiada

Crie tabela de contrato com dois casos antes de executar. Compare argumento fixo entre aspas e ausente somente no shell confiável disponível. Registre ambiente, saída lógica e status sem caminhos privados; marque outros ambientes não verificados. Explique como tarefa muda sintaxe mas compartilha intenção. Consulte plano M05 aprovado para cobertura futura.

## Resumo

Compartilhe contrato, adapte implementação e verifique premissas por ambiente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Conceitos de agendamento](../scheduling/README.pt-BR.md)
