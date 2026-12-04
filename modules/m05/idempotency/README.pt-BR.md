# Idempotência e simulação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Projetar operações repetíveis e prever efeitos

## Pré-requisitos

[Logs e observabilidade](../logging/README.pt-BR.md)

## Conceitos

Operação idempotente atinge estado pretendido; repeti-la nesse estado não acrescenta alteração indevida. Dry run prevê efeitos sem aplicá-los. Existência sozinha não estabelece conteúdo correto nem propriedade. Prefira criar se ausente para fixture fixa de treinamento, rejeite estado conflitante e verifique bytes pretendidos antes de declarar ausência de mudança.

## Exemplos

Use workspace de treinamento novo, vazio e privado e shell dedicado sem elevação. Verifique caminho absoluto, todos os pais e interpretador confiável. Salve somente o exemplo fixo como script novo regular de link único (ASCII, LF para POSIX, CRLF para CMD). Execute no interpretador correspondente verificado, em processo separado não interativo sem perfis pessoais nem AutoRun; espere e confira status imediatamente. Não altere política de execução; se precondições falharem, apenas leia. Exemplos didáticos, não evidência nativa M05. Consulte [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Os scripts abaixo modelam somente a decisão: estado é observação fictícia fixa, não inspeção do filesystem. Comece com absent e modo dry. Em cópias novas separadas mude modo para apply e depois estado para ready; isso simula transições sem gravar fixture. Conflito deve rejeitar mesmo em modo dry. O exercício real de criar se ausente abaixo usa editor e estado manual verificado, não estes scripts como guardas de filesystem.

Bash / Zsh:

```bash
state=absent
mode=dry
if [ "$state" = ready ]; then
  printf '%s\n' unchanged
elif [ "$state" != absent ]; then
  printf '%s\n' conflict >&2; exit 2
elif [ "$mode" = dry ]; then
  printf '%s\n' would-create
else
  printf '%s\n' plan-create
fi
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "state=absent"
set "mode=dry"
if "%state%"=="ready" goto unchanged
if not "%state%"=="absent" goto conflict
if "%mode%"=="dry" (echo would-create) else (echo plan-create)
exit /b 0
:unchanged
echo unchanged
exit /b 0
:conflict
>&2 echo conflict
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
$state = 'absent'
$mode = 'dry'
if ($state -ceq 'ready') { Write-Output 'unchanged' }
elseif ($state -cne 'absent') {
    [Console]::Error.WriteLine('conflict'); exit 2
} elseif ($mode -ceq 'dry') { Write-Output 'would-create' }
else { Write-Output 'plan-create' }
exit 0
```

## Resultados esperados

Absent/dry emite `would-create`; absent/apply emite `plan-create`; ready emite `unchanged`; os três saem zero. Conflito emite `conflict` em stderr e sai 2. Nenhuma invocação do modelo altera arquivos. Na atividade manual separada, primeira aplicação cria exatamente um arquivo e segunda não faz nada.

## Erros comuns

Prévia que cria arquivos não é dry run. Não sobrescreva conteúdo existente, acrescente a cada execução, confie em variável de modelo como evidência real ou trate todo caminho existente como sucesso. Não prometa segurança atômica de checagens manuais.

## Segurança

Para atividade separada use somente workspace novo privado verificado sem escritores concorrentes. Confira todos os pais, ausência do alvo fixo (inclusive links quebrados), propriedade regular de link único após criação e bytes exatos. Rejeite links, reparse points, caminhos/conteúdo inesperados e estado incerto; não sobrescreva, mova ou exclua. Se checagens não forem possíveis, faça só no papel. Limpe apenas fixture e script próprios verificados, nunca recursivamente.

## Atividade guiada

Em workspace separado vazio verificado, escolha `note.txt` fixo e bytes ASCII `ready` sem newline. Registre inventário e confira alvo ausente. Dry run: registre would-create sem abrir editor ou gravar; compare inventário. Aplique uma vez: crie apenas alvo ausente com editor capaz de salvar exatamente bytes, confira identidade regular de link único e bytes pelas aulas anteriores de filesystem. Registre inventário. Repita: reconfira mesma identidade e bytes; se corretos, registre unchanged sem gravar. Se divergentes, pare sem mutar. Compare três snapshots; limpe somente fixture conhecida verificada. Demonstração manual; S4 futuro testará efeitos nativos separadamente.

## Resumo

Simule sem mutar; aplique apenas ao estado esperado verificado e repita sem escritas desnecessárias.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Logs e observabilidade](../logging/README.pt-BR.md) · [Próxima: Conceitos de agendamento](../scheduling/README.pt-BR.md)
