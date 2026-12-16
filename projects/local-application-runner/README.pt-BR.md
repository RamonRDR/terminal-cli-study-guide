# Executor de aplicação local

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproduzir execução local com alternativa independente de Python

## Pré-requisitos

[Ciclo de aplicação local](../../modules/m06/local-app/README.pt-BR.md) · [Tratamento de erros](../../modules/m05/error-handling/README.pt-BR.md)

## Contexto do projeto

Reproduza execução finita de aplicação local, incluindo invocação que falha. Exercício de ponto de entrada CLI, não servidor nem API HTTP.

P06 · mid-level · intermediate.

## Requisitos

Implemente rota só shell com entrada fixa demo e contraste bad; emita result=DEMO em stdout com status 0, ou error=invalid-input em stderr com status 7 e sem saída de sucesso. Rota opcional Python stdlib fornece evidência equivalente Junior Python Backend, nunca dependência da rota shell.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Salve apenas script correspondente abaixo como arquivo regular novo na raiz privada (app.sh, app.cmd ou app.ps1); app.py opcional separado. Só argumentos ASCII fixos, sem entrada externa, rede ou portas. Resolva e confie no interpretador antes do uso; não mude política de execução da máquina.

```text
good input: demo
contrast input: bad
stdout good: result=DEMO
stderr contrast: error=invalid-input
```

## Etapas de implementação

1. Salve script correspondente, execute em filho separado em primeiro plano com cada argumento fixo; sem serviço em background. Para Bash/Zsh use executável shell verificado com app.sh demo, depois app.sh bad; registre $? imediatamente após cada um.

2. CMD inicie filho cmd /d /c app.cmd demo ou bad na raiz privada, registre ERRORLEVEL imediatamente. Variante CMD limitada a dois argumentos fixos; nunca passe texto arbitrário do usuário ao parser batch. PowerShell inicie powershell.exe ou pwsh verificado com -NoProfile -File app.ps1 demo ou bad; registre LASTEXITCODE imediatamente. Se política local bloquear arquivo, reporte limitação sem mudá-la. No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

3. Opcionalmente execute Python 3 verificado com app.py demo e app.py bad; compare stdout, stderr e status com rota shell. Registre versão do interpretador, comando exato, saída e duração, nunca alegue teste de serviço API/backend. O CI da Sprint 09 executou um grupo Python positivo/negativo suplementar e separado por SO, não esta execução exata do estudante.

```bash
# app.sh (also Zsh)
if [ "$#" -eq 1 ] && [ "$1" = demo ]; then
    printf '%s\n' 'result=DEMO'
    exit 0
fi
printf '%s\n' 'error=invalid-input' >&2
exit 7
```

```bat
@echo off
setlocal
if "%~1"=="demo" if "%~2"=="" (
    echo result=DEMO
    exit /b 0
)
>&2 echo error=invalid-input
exit /b 7
```

```powershell
param([string]$Mode)
if ($args.Count -eq 0 -and $Mode -ceq 'demo') {
    [Console]::Out.WriteLine('result=DEMO')
    exit 0
}
[Console]::Error.WriteLine('error=invalid-input')
exit 7
```

```python
import sys

if sys.argv[1:] == ["demo"]:
    print("result=DEMO")
    raise SystemExit(0)
print("error=invalid-input", file=sys.stderr)
raise SystemExit(7)
```

## Entregáveis

Entregue script shell e transcrição das duas invocações com stdout, stderr, status e término efetivo separados; opcionalmente variante Python e transcrição equivalente para Junior Python Backend.

## Validação e tratamento de falhas

- Evidência positiva: Filho termina efetivamente com 0, stdout exatamente uma linha lógica result=DEMO, stderr vazio; compare valores esperados independentes. Confira término dentro de limite local de 10 segundos.
- Evidência negativa: Argumento fixo bad termina com 7, stdout vazio, stderr exatamente error=invalid-input. Timeout, status inesperado ou stream divergente é falha, não PASS; encerre só filho próprio retido se necessário.
- Evidência de repetição: Repita demo e confira mesma saída lógica/status e bytes de script intactos; sem filho ou serviço residual. Resultados Python suplementares não somam crédito de slot shell.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): saída positiva real só shell.
- F2 (15): contraste só shell e término real.
- S1 (15): filho próprio limitado, sem rede.
- S2 (10): workspace/sentinela e sem processo persistente.
- V1 (10): verificação independente status/streams.
- V2 (10): falha intencional e tratamento timeout.
- R1 (10): evidência shell repetida intacta.
- R2 (5): registrar versão e comandos.
- D1 (5): documentar rota Python opcional e formato da evidência.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Utilitário de backup e restauração](../backup-restore-utility/README.pt-BR.md) · [Verificação de saúde multiplataforma](../cross-platform-health-check/README.pt-BR.md)
