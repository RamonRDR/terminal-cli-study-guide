# Laços e iteração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iterar sobre registros descartáveis com comportamento previsível

## Pré-requisitos

[Condicionais](../conditions/README.pt-BR.md)

## Conceitos

Laços repetem um corpo sobre coleção finita ou enquanto uma condição vale. Lista fixa torna contagem e ordem previsíveis. POSIX e CMD iteram palavras aqui; foreach PowerShell itera objetos. Texto ou nomes arbitrários exigem regras explícitas de parsing, não divisão acidental por espaços.

## Exemplos

Use workspace de treinamento novo, vazio e privado e shell dedicado sem elevação. Verifique caminho absoluto, todos os pais e interpretador confiável. Salve somente o exemplo fixo como script novo regular de link único (ASCII, LF para POSIX, CRLF para CMD). Execute no interpretador correspondente verificado, em processo separado não interativo sem perfis pessoais nem AutoRun, espere e confira status imediatamente. Não altere política de execução; se precondição falhar, apenas leia. Exemplos didáticos, não evidência nativa M05. Consulte [especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md). [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

Itere somente sobre os três registros fictícios abaixo. Ignore o pendente e emita um evento por registro pronto; use literais, não listagem de arquivos ou entrada externa.

Bash / Zsh:

```bash
for state in ready pending ready; do
  if [ "$state" = ready ]; then
    printf '%s\n' 'process'
  fi
done
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
for %%S in (ready pending ready) do if "%%S"=="ready" echo process
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
foreach ($state in @('ready', 'pending', 'ready')) {
    if ($state -ceq 'ready') { Write-Output 'process' }
}
exit 0
```

## Resultados esperados

Três iterações, duas linhas `process`, sem saída para pending, status zero. Número de linhas de saída não é quantidade de entradas.

## Erros comuns

CMD usa percentual duplo em variável de laço batch, não sintaxe interativa. Não dependa de glob para lista fixa nem escreva while ilimitado. Não ignore falhas dentro do laço.

## Segurança

Nunca execute scripts não confiáveis, interpole dados como comandos, use segredos, eleve ou altere configurações do sistema. Pare diante de status ou caminhos inesperados; limpe apenas artefatos próprios verificados. Checagens manuais não são atômicas contra substituição hostil.

## Atividade guiada

Rastreie os três registros no papel. Preveja resultado se literal do meio virar ready em cópia nova separada. Compare quantidade percorrida com emitida.

## Resumo

Limite a iteração, defina o ramo e confira quantidade e ordem dos resultados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Condicionais](../conditions/README.pt-BR.md) · [Próxima: Funções e reutilização](../functions/README.pt-BR.md)
