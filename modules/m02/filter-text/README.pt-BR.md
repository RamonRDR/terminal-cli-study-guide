# Filtragem de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Selecionar linhas ou objetos usando padrões adequados

## Pré-requisitos

[Leitura de texto](../read-text/README.pt-BR.md)

## Conceitos

Correspondência literal e regex diferem; linha inteira exclui registros maiores. Caixa e dialetos variam. Select-String emite MatchInfo; Where-Object filtra por predicado.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

POSIX: `grep -Fx beta records.txt`; `grep -Fx absent records.txt`. CMD: `findstr /x /l /c:"beta" records.txt`; repita com absent. PowerShell: `Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' }`; repita com absent. Opcional `Select-String -LiteralPath records.txt -SimpleMatch -Pattern 'beta' | ForEach-Object { $_.Line }`.

Crie contrast.txt separado com as 13 linhas abaixo, na ordem (mesma codificação e finais de linha):

```text
beta
alpha
beta
gamma
Beta
betamax
prebeta
a.*
aZ
za
betabeta
Alpha
a.*
```

POSIX: `grep -Fx beta contrast.txt`; `grep -F beta contrast.txt`; `grep -Fix beta contrast.txt`; `grep -Fx 'a.*' contrast.txt`; `grep -Ex 'a.*' contrast.txt`; `grep -Fx bet contrast.txt`; `grep -E 'a.*' contrast.txt`; `grep -F bet contrast.txt`.

CMD: `findstr /x /l /c:"beta" contrast.txt`; `findstr /l /c:"beta" contrast.txt`; `findstr /i /x /l /c:"beta" contrast.txt`; `findstr /x /l /c:"a.*" contrast.txt`; `findstr /x /r /c:"a.*" contrast.txt`; `findstr /x /l /c:"bet" contrast.txt`; `findstr /r /c:"a.*" contrast.txt`; `findstr /l /c:"bet" contrast.txt`.

PowerShell: `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'beta' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -clike '*beta*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ieq 'beta' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'a.*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -cmatch '^a.*$' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'bet' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -cmatch 'a.*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -clike '*bet*' }`.

## Resultados esperados

Duas linhas beta; absent não emite nada. grep/findstr retornam 1 nesses casos sem correspondência; predicado PowerShell tem sucesso sem objetos.

Resultados na ordem dos comandos: beta exato → beta, beta; substring → beta, beta, betamax, prebeta, betabeta; ignorando caixa → beta, beta, Beta; a.* literal → a.*, a.*; regex de linha inteira → alpha, a.*, aZ, a.*; bet exato → nenhum registro; regex sem âncoras → todas as 13 linhas; substring bet → os mesmos cinco registros de substring. Preserve ordem e duplicatas. Imediatamente após cada filtro (antes de outro comando), consulte `echo $?` em Bash/Zsh, `echo %ERRORLEVEL%` no CMD (comando separado, fora de bloco composto) ou `$?` no pipeline de cmdlets PowerShell. grep/findstr retornam 0 com correspondência e 1 nestes exemplos sem correspondência; PowerShell retorna True no pipeline vazio bem-sucedido. `$LASTEXITCODE` de comando nativo não é o status do pipeline de cmdlets. No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

## Erros comuns

Substring não é linha inteira; Select-String ignora caixa por padrão.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Preveja cada resultado ordenado antes de executar; compare exato e substring, caixa, literal e regex, ancorado e sem âncoras, bet exato e substring bet. Explique por que mudar uma opção altera a saída sem modificar o arquivo.

## Resumo

Escolha semântica intencionalmente; preserve duplicatas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Leitura de texto](../read-text/README.pt-BR.md) · [Próxima: Ordenação e transformação](../transform-text/README.pt-BR.md)
