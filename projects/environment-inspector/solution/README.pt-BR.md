# Environment Inspector: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro a sua versão. Esta é uma resposta completa, não a única: compare o que ela confere e o que ela deixa intacto, não as palavras. O script só lê; os comandos abaixo criam o processo filho descartável.

## A solução

| Shell | Arquivo | Comando, a partir da raiz |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Salve o script uma pasta acima da raiz privada, para que ele nunca apareça no inventário. Se copiar o texto do CMD à mão, salve com fim de linha CRLF. Não mude a política de execução: se ela bloquear o script, apenas leia o exemplo.

Os testes unitários executam exatamente estes arquivos. A CI cobre Bash no Linux, e CMD, PowerShell 5.1 e PowerShell 7 no Windows. O Zsh foi testado só no Linux, fora da CI. O macOS não é verificado.

## Resultados esperados

Inicie o filho com os valores fictícios. No Bash (no Zsh, use zsh):

```bash
(
    export M07_MODE=demo M07_PRIVATE=DO-NOT-REPORT
    unset M07_REGION
    bash ../solution.sh
)
```

No CMD, salve estas linhas como run.cmd, ao lado de solution.cmd, e execute a partir da raiz com cmd /d /c ..\run.cmd:

```bat
@echo off
setlocal
set "M07_MODE=demo"
set "M07_REGION="
set "M07_PRIVATE=DO-NOT-REPORT"
call "%~dp0solution.cmd"
```

No PowerShell, salve estas linhas como run.ps1, ao lado de solution.ps1, e execute a partir da raiz com pwsh -NoProfile -File ..\run.ps1 (ou powershell):

```powershell
$env:M07_MODE = 'demo'
$env:M07_PRIVATE = 'DO-NOT-REPORT'
if (Test-Path -LiteralPath Env:M07_REGION) { Remove-Item -LiteralPath Env:M07_REGION }
& (Join-Path $PSScriptRoot 'solution.ps1')
exit $LASTEXITCODE
```

Toda execução retorna status 0 e este relatório:

```text
M07_MODE=demo
M07_REGION=ABSENT
```

Sem M07_MODE, ou com outro valor nele, o status é 2, não há relatório e o stderr tem só `error=mode-missing-or-invalid`. Se M07_REGION existir, a segunda linha é M07_REGION=PRESENT.

## Por que funciona

- É uma lista de permitidos: o script pede dois nomes. Uma lista de tudo com as partes privadas removidas vazaria o primeiro nome em que ninguém pensou.
- Nenhum valor inesperado aparece. O único modo que pode ser impresso é demo, e a região só está presente ou ausente. Se alguém puser o valor privado no nome errado, ele continua sem aparecer.
- Bash e Zsh distinguem ausente de vazio com ${NAME+x}. O CMD não guarda um valor vazio, então não há o que distinguir.
- No CMD, %NAME% é colado na linha antes de ela ser interpretada, então aspas e um & no valor poderiam executar um comando. !NAME! é lido depois, como texto simples.
- Os valores existem só no filho, então o pai não precisa ser restaurado.

## Evidências para entregar

- Shell e versão, comando exato, status, stdout e stderr de cada execução.
- Uma busca por M07_PRIVATE e por DO-NOT-REPORT no stdout e no stderr salvos, sem resultado. Depois a mesma busca em um relatório falso que contém o valor, para provar que ela encontra um vazamento.
- Para o pai, só a resposta presente ou ausente para os três nomes, igual antes e depois.
- O relatório de um segundo filho, idêntico ao primeiro.

## Outras respostas boas

- Definir a fixture dentro do próprio script, se ele rodar em um filho próprio.
- Não basta: env, set sem argumentos ou Get-ChildItem Env: com um filtro no fim. O despejo completo já saiu do ambiente.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
