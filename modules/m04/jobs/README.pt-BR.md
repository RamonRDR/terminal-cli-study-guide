# Tarefas em primeiro e segundo plano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir tarefas do shell de processos do SO

## Pré-requisitos

[Inspeção de processos](../processes/README.pt-BR.md)

## Conceitos

Primeiro plano significa que o shell espera o comando; segundo plano permite continuar. Jobs POSIX são grupos locais ao shell, não todos os processos do SO. CMD start inicia outro processo ou janela; não implementa jobs POSIX. Jobs PowerShell são objetos com estado e saída, distintos de objetos de processo.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

Linux Bash/macOS Bash ou Zsh: compare `sleep 2` com `sleep 2 &`, imediatamente `m04_pid=$!`, depois `wait "$m04_pid"`. Em shell interativo jobs lista seus próprios jobs; fg e bg requerem job control e são só ilustrativos aqui. Sleep finito termina mesmo se parar de interagir.

CMD: `start "" /wait "%SystemRoot%\System32\cmd.exe" /d /c exit 0` depois imediatamente `echo %ERRORLEVEL%`. Título vazio entre aspas é intencional. Sem /wait start pode retornar antes do filho sair; contraste conceitual, não PID confiável nem tabela de jobs. Não abra filho de segundo plano ilimitado. No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

**Limitação de cobertura:** o exemplo de job em segundo plano do Windows PowerShell 5.1 é apenas ilustração legada, sem homologação nativa; leia sem executar no 5.1. Use PowerShell 7 para a atividade prática de job próprio, sob todas as precondições de segurança. Isso não alega execução dos trechos exatos da aula pelo CI.

PowerShell 7 (no 5.1, somente leitura como a ilustração legada acima): atribua job retornado com `$m04_job = Start-Job -ScriptBlock { Start-Sleep -Seconds 2; "done" }`. Execute `Wait-Job -Job $m04_job -Timeout 15`, confira privadamente State Completed, depois `Receive-Job -Job $m04_job` e `Remove-Job -Job $m04_job`. Se não concluído, siga limpeza de job próprio na próxima aula; não remova jobs alheios. Não repita início enquanto original permanece.

## Resultados esperados

Primeiro plano retorna após conclusão, segundo pode retornar antes, e wait estabelece resultado do filho. CMD /wait espera filho fixo; status inspecionado imediatamente. Job PowerShell produz done uma vez, após Completed; Receive-Job consome saída disponível salvo retenção solicitada. Metadados do job variam.

## Erros comuns

Não use espera fixa como prova de prontidão ou conclusão. Não trate start como retorno de PID nem suponha jobs PowerShell e POSIX de mesmo escopo. Timeout não é conclusão bem-sucedida.

## Segurança

Use apenas workers finitos, retenha referência exata de filho ou job e espere. Não use limpeza wildcard, parada ou remoção de todos os jobs nem deixe tarefas ilimitadas. Mantenha metadados privados locais; pare em falha de limpeza.

## Atividade guiada

Escreva linha do tempo do retorno do shell e conclusão do worker para exemplos em primeiro e segundo plano. Para job fictício Running e depois Completed, identifique quando coletar saída. Se prática real, conclua limpeza e registre só ordem e resultado.

## Resumo

Segundo plano não é conclusão; espere referência própria, colete saída e limpe.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Inspeção de processos](../processes/README.pt-BR.md) · [Próxima: Encerramento de processos descartáveis](../stop-process/README.pt-BR.md)
