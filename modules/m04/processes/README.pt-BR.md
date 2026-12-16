# Inspeção de processos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar processos e seus identificadores

## Pré-requisitos

[Metadados e links](../../m01/metadata-links/README.pt-BR.md) · [Diagnóstico de ambiente](../../m03/environment-diagnostics/README.pt-BR.md)

## Conceitos

Um processo do SO é um programa em execução com PID, tempo de vida, pai e estado. Um job do shell não é necessariamente um processo. Um PID pode ser reutilizado após a saída; nome, PID ou usuário coincidente isoladamente não provam propriedade. Inspeção não autoriza encerramento.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

No Bash Linux ou Bash/Zsh macOS, na sessão filha dedicada execute `sleep 10 &`, imediatamente `m04_pid=$!`, depois `ps -p "$m04_pid" -o pid=,ppid=` e `wait "$m04_pid"`. Execute em ordem, antes do worker finito terminar; se já terminou, registre isso e não tente novamente com PID antigo. Convenções GNU e BSD ps diferem; compare PID numérico e pai, não espaços. Worker expira sozinho; espere apenas esse filho.

Windows PowerShell 5.1/7: `Get-Process -Id $PID` inspeciona o processo da sessão dedicada atual, não alvo a encerrar. Objeto de processo e identidade de criação são evidências mais fortes que nome. CMD tasklist filtra PID, mas CMD start não retorna handle confiável de processo próprio. Apenas ilustração, não execute: `tasklist /fi "PID eq OWNED_PID" /fo csv /nh`; OWNED_PID é marcador não numérico, nunca alvo real. Para inspeção real de filho use supervisor verificado que o possui; senão interprete registro fictício abaixo.

Registros fictícios: PID pai 4100, PID worker 4101, PPID 4100, estado em execução; depois o worker termina. Números são dados, nunca argumentos de comandos.

## Resultados esperados

wait POSIX deve retornar status real do filho (normalmente zero para sleep); PID pode desaparecer antes da inspeção. PowerShell informa identidade da sessão dedicada. Relação pai-filho fictícia é demonstrável; processo ausente ou PID repetido não estabelece identidade.

## Erros comuns

Não confunda PID do shell com filho, filho terminado com processo vivo, nem nome com prova de propriedade. Evite listar todos os argumentos de processos ou tratar snapshot como identidade durável.

## Segurança

Inspecione só seu shell de treinamento ou filho finito próprio; nunca inspecione argumentos de processos pessoais nem publique PIDs, usuários, linhas de comando ou caminhos brutos. Não envie sinal. Registre apenas correspondência sanitizada e resultado de saída. Se propriedade ou vida incertas, use registros fictícios.

## Atividade guiada

Desenhe relação pai-filho 4100 e 4101. Compare registro fictício antes e depois da saída; explique por que reutilização de PID torna número coincidente posterior insuficiente. Se prática real segura, compare PID capturado privadamente, aguarde conclusão e informe só correspondência e concluído.

## Resumo

Identifique processo pelo ciclo de vida e vínculo, não só PID; separe inspeção de encerramento.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Tarefas em primeiro e segundo plano](../jobs/README.pt-BR.md)
