# Encerramento de processos descartáveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encerrar apenas processo criado para prática e verificar término

## Pré-requisitos

[Tarefas em primeiro e segundo plano](../jobs/README.pt-BR.md)

## Conceitos

Saída cooperativa permite concluir ou reconhecer cancelamento; pedido de término pode falhar ou ser assíncrono. TERM é pedido POSIX, não garantia universal de término gracioso. Término Windows não segue mesmo modelo de sinais. Saída, wait/reap e limpeza verificada são eventos separados. Identidade deve permanecer vinculada ao alvo próprio durante ação.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

POSIX Bash/Zsh: repita sleep finito e wait da aula anterior; é contraste seguro de conclusão cooperativa. Sintaxe `kill -TERM "$verified_owned_pid"` é só ilustrativa, não comando para executar com PID salvo do shell: shell pode colher filho e PID ser reutilizado. Supervisor mantendo vínculo de filho direto não colhido ou handle estável precisa provar propriedade no efeito. Se indisponível, não sinalize.

Contraste cooperativo CMD: repita `start "" /wait "%SystemRoot%\System32\cmd.exe" /d /c exit 0` e imediatamente `echo %ERRORLEVEL%` da aula anterior, na sessão dedicada de treinamento verificada. Esse filho fixo encerra sozinho; /wait retorna após concluir. Não infira propriedade de processo alheio desse comando. No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

CMD `taskkill /pid OWNED_PID` e PowerShell `Stop-Process -Id OWNED_PID` são ilustrações de sintaxe, não exemplos executáveis. OWNED_PID é marcador intencionalmente não numérico; não substitua manualmente por PID. CMD start sozinho não estabelece propriedade; supervisor precisa identidade estável/informação de criação e vida na ação. Sem força ou término de árvore.

**Limitação de cobertura:** o exemplo de parada controlada de job do Windows PowerShell 5.1 é apenas ilustração legada, sem homologação nativa; leia sem executar no 5.1. Use PowerShell 7 para a atividade prática de job próprio, sob todas as precondições de segurança. Isso não alega execução dos trechos exatos da aula pelo CI.

Prática job próprio PowerShell 7 (no 5.1, somente leitura como a ilustração legada acima): `$m04_job = Start-Job -ScriptBlock { Start-Sleep -Seconds 5; "done" }`; retenha objeto exato na mesma sessão. `Wait-Job -Job $m04_job -Timeout 20`; se State Completed, `Receive-Job -Job $m04_job -ErrorAction Stop`. Se ainda Running, somente após confirmar mesmo objeto job recém-criado nessa sessão, `Stop-Job -Job $m04_job -ErrorAction Stop`, depois espere novamente com mesma espera limitada. Confira estado terminal Completed, Stopped ou Failed; falha não é aceite. Só após confirmar estado terminal, `Remove-Job -Job $m04_job -ErrorAction Stop`. Em exceção, inspecione só objeto retido em limpeza estilo finally; não reinicie nem remova outros jobs. Pare se objeto ou estado incerto. Job concluído não precisa parada. Não use método para alegar término nativo por PID verificado.

Trace fictício supervisor: owned=true, identity=match, request=TERM, exit=observed, reaped=true. Negativo: owned=true, identity=mismatch, request=not-issued. Compare sem executar término.

## Resultados esperados

Conclusão normal deve terminar com saída observada e limpeza. Job parado não é computação bem-sucedida; informe estado terminal real. Pedido sem saída confirmada incompleto. Identidade fictícia divergente não produz pedido de parada.

## Erros comuns

Nunca envie término a PID copiado de listagem alheia, variável reutilizada, processo do sistema, grupo arbitrário ou nome. Pedido bem-sucedido não prova saída. Não confunda Stop-Job com Stop-Process.

## Segurança

Nunca force término, selecione árvore ou wildcard/nome. Se propriedade mudar ou filho não puder ser confirmado com segurança, pare em vez de repetir. Vida finita do worker; espera e limpeza verificadas, sem fallback amplo. Sem admin. Não publique identificadores reais. Testes nativos por PID exigem harness supervisionado futuro, não verificados aqui.

## Atividade guiada

Classifique traces fictícios: owned/match/exit observed; owned/mismatch; owned/match/request accepted mas exit unknown. Identifique conclusão, recusa e observação limitada. Pratique somente ramo cooperativo ou job exato próprio acima.

## Resumo

Encerre somente alvo descartável próprio com identidade vinculada; confirme saída real e limpeza, não só resultado do comando.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tarefas em primeiro e segundo plano](../jobs/README.pt-BR.md) · [Próxima: Permissões e acesso](../permissions/README.pt-BR.md)
