# PATH e resolução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar descoberta de executáveis e precedência do PATH

## Pré-requisitos

[Variáveis de ambiente](../environment/README.pt-BR.md)

## Conceitos

PATH lista diretórios de busca, não identidades de executáveis. POSIX usa dois-pontos e Windows ponto e vírgula; internos, funções, aliases, diretório atual, extensões e caches podem afetar resolução. Caminho completo seleciona arquivo específico.

## Exemplos

Prepare laboratório novo, vazio e conferido do M00 com diretórios comuns work, first, second e home pelo gerenciador de arquivos. Sem symlinks, junções ou aliases de outros arquivos; escolha caminho absoluto simples sem metacaracteres do shell ou separadores PATH (exceto dois-pontos da unidade no Windows). Confira cada diretório e ancestral antes de gravar. Use somente a preparação descartável da [aula de ambiente](../environment/README.pt-BR.md). Não altere PATH do pai confiável. Pare se falhar qualquer pré-condição.

Com editor de texto, crie exatamente first/m03-probe e second/m03-probe no POSIX (ASCII simples, LF, sem extensão). Primeiro arquivo tem duas linhas: `#!/bin/sh` e `echo first`. Segundo: `#!/bin/sh` e `echo second`. Confira conteúdo e interpretador confiável /bin/sh. Ainda na raiz e antes de restringir PATH, execute `chmod u+x first/m03-probe second/m03-probe`; confira com `ls -l first/m03-probe second/m03-probe`. No Windows crie exatamente `first\m03-probe.cmd` e `second\m03-probe.cmd` (ASCII simples, CRLF, sem extensão .txt extra). Primeiro: `@echo off` e `echo first`; segundo: `@echo off` e `echo second`. Confira nomes, tipos de arquivo regular e conteúdo; não use executáveis existentes.

Inicie filho descartável correspondente a partir da raiz conferida. Guarde a raiz real e entre em work. Confira work vazio (inclusive ocultos), depois restrinja PATH. Execute separadamente os passos do seu shell; pare em falha ou saída inesperada.

POSIX: `M03_LAB=$(pwd -P)`; `cd "$M03_LAB/work"`; `pwd -P`; `ls -a`; `export PATH="$M03_LAB/first:$M03_LAB/second"`. Confira seleção com `command -v m03-probe` e `test "$(command -v m03-probe)" = "$M03_LAB/first/m03-probe"` (status 0 obrigatório). Só então execute `m03-probe`. Alias/função, cache antigo ou caminho inesperado: pare. Comparação direta: `"$M03_LAB/second/m03-probe"` imprime second.

CMD: `set "M03_LAB=%CD%"`; `cd /d "%M03_LAB%\work"`; `cd`; `dir /a`; `set "PATH=%M03_LAB%\first;%M03_LAB%\second"`. Confira caminho absoluto do where.exe do sistema antes de usar: `"%SystemRoot%\System32\where.exe" m03-probe.cmd`. Pode listar vários arquivos: exija exatamente caminhos das fixtures first e second nessa ordem, sem candidato do diretório atual ou outro. Caso contrário pare. Execute por nome via CMD não interativo conferido para evitar expansão DOSKEY interativa: `"%SystemRoot%\System32\cmd.exe" /d /v:off /c m03-probe.cmd`. Comparação direta: `"%SystemRoot%\System32\cmd.exe" /d /v:off /s /c ""%M03_LAB%\second\m03-probe.cmd""` imprime second; use somente console descartável confiável sem macros inesperadas.

PowerShell: `$M03_LAB = (Get-Location).ProviderPath`; `Set-Location -LiteralPath "$M03_LAB\work"`; `Get-Location`; `Get-ChildItem -Force`; `$env:Path = "$M03_LAB\first;$M03_LAB\second;$env:SystemRoot\System32"`. Confira resolução real sem filtrar ocultação: `$c = Get-Command m03-probe.cmd -ErrorAction Stop`; `$c.CommandType -eq 'Application' -and $c.Path -eq "$M03_LAB\first\m03-probe.cmd"` (True obrigatório). Inspecione candidatos de aplicativo com `Get-Command m03-probe.cmd -CommandType Application`; não invoque se primeira conferência for False. Só então execute `& 'm03-probe.cmd'`. Comparação direta: `& "$M03_LAB\second\m03-probe.cmd"` imprime second.

Feche o filho. A partir da sessão confiável original na raiz, inicie outro filho separado e repita conferências de raiz/work, depois use atribuição invertida. POSIX: `export PATH="$M03_LAB/second:$M03_LAB/first"`; CMD: `set "PATH=%M03_LAB%\second;%M03_LAB%\first"`; PowerShell: `$env:Path = "$M03_LAB\second;$M03_LAB\first;$env:SystemRoot\System32"`. Confira seleção invertida: POSIX `test "$(command -v m03-probe)" = "$M03_LAB/second/m03-probe"` (status 0); CMD repita where.exe absoluto e exija second depois first, exatamente; PowerShell repita atribuição Get-Command e exija `$c.CommandType -eq 'Application' -and $c.Path -eq "$M03_LAB\second\m03-probe.cmd"` (True). Pare em divergência antes de invocar. Saída por nome deve ser second. Feche o filho para descartar alterações PATH. CI fixo verifica execução efetiva das fixtures e duas ordens nativas de consulta por ambiente testado; etapas manuais de editor e caminhos exibidos em outros ambientes permanecem didáticos.

[Escopo fixo de evidências](../../../docs/specs/environment-configuration/README.pt-BR.md).

## Resultados esperados

O executável fictício imprime first, depois second na ordem invertida. A busca depende do caminho do laboratório; CI fixo testa execução efetiva e seleção exata de suas próprias fixtures, não caminho absoluto universal.

## Erros comuns

Nunca adicione diretório não confiável ao PATH persistente nem suponha que busca bem-sucedida escolheu o executável pretendido.

## Segurança

Use somente ambiente filho descartável novo e conferido; nunca inspecione segredos reais, arquivos pessoais de perfil/histórico nem persista configurações. Feche o filho para descartar mudanças do processo. Sem elevação. Casos fixos de CI são separados dos exemplos didáticos; sem certificação Git Bash, WSL, emuladores ou histórico interativo.

## Atividade guiada

Preveja ambas as resoluções, inspecione caminho selecionado e compare execução por caminho completo e por nome.

## Resumo

Precedência importa; confira executável efetivamente selecionado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Variáveis de ambiente](../environment/README.pt-BR.md) · [Variáveis e escopo](../variable-scope/README.pt-BR.md)
