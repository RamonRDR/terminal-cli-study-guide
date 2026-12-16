# Diagnóstico de erros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Classificar erros de comando ausente, acesso e caminho

## Pré-requisitos

[Diagnóstico básico de rede](../network-diagnostics/README.pt-BR.md)

## Conceitos

Executável ausente, caminho ausente e acesso negado são classes distintas. Código de saída, stderr e tipo estruturado se complementam; texto pode ser localizado. Lookup falho não prova programa falhou ao executar. PowerShell distingue erros não terminantes, terminantes e exit codes de processos nativos.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

No workspace novo verificado confirme missing.txt ausente e use só lookup, nunca execute comando fictício. Linux Bash/macOS Bash ou Zsh: `command -v m04-absent-command` e imediatamente `printf '%s\n' "$?"`; `test -e missing.txt` e imediatamente `printf '%s\n' "$?"`. Compare com `command -v printf` e arquivo fictício existente verificado. Se comando fictício encontrado, pare; não execute.

CMD: use where.exe absoluto de sistema verificado para lookup ilustrado `where.exe m04-absent-command`, depois imediatamente `echo %ERRORLEVEL%` em linha separada (não bloco batch entre parênteses com expansão prematura). `if exist missing.txt (echo present) else (echo missing)` é teste presença com texto explícito, não prova permissão ou status não zero conhecido. Compare com arquivo existente verificado independentemente; se lookup ausente encontrar comando, pare. No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

PowerShell 5.1/7: `Get-Command 'm04-absent-command' -ErrorAction Stop` em try/catch local, inspecione só tipo erro, nunca execute comando descoberto. `Test-Path -LiteralPath 'missing.txt'` deve retornar False para caminho ausente conhecido; compare com arquivo existente verificado. `$?` descreve sucesso última operação, `$LASTEXITCODE` código de saída processo nativo, que pode estar desatualizado após cmdlet. Inspecione status imediatamente, não infira exit code nativo de erro cmdlet.

Erro fictício acesso: category=access-denied, target=owned-fixture, status=nonzero, bytes=unchanged. Compare categorias missing-path e command-not-found. Não provoque negação alterando ACL, elevando ou usando caminho real protegido. Se negação nativa não reproduzível com segurança sem elevação, mantenha fictícia.

## Resultados esperados

Lookup ausente é insucesso no comando pertinente, caminho ausente false ou não zero conforme shell, e contraste positivo diferencia falha esperada. Registro fictício acesso negado ilustra classe diferente; não prova negação nativa observada. Strings localizadas de erro podem diferir.

## Erros comuns

Não trate todo não zero como permissão negada, inspecione status antigo, dependa de trechos em inglês ou suponha Test-Path False estabelece motivo. Não execute comando só porque lookup encontrou.

## Segurança

Use só nomes fictícios fixos e caminhos ausentes dentro laboratório verificado. Não execute programa desconhecido, mude permissões reais, exponha stderr com caminhos/segredos ou use admin. Erro inesperado é parada; registre categoria e status, não saída bruta.

## Atividade guiada

Diante de três relatórios fictícios (lookup falhou; arquivo ausente conhecido; acesso a fixture própria negado), classifique e proponha contraste positivo somente leitura. Explique evidência observada e fictícia. Se prática real segura, faça só lookup/testes presença fixos.

## Resumo

Classifique falhas por evidência discriminante e status imediato, não só texto traduzido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Diagnóstico básico de rede](../network-diagnostics/README.pt-BR.md) · [Próxima: Fluxo de diagnóstico](../troubleshooting/README.pt-BR.md)
