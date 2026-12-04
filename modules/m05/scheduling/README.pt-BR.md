# Conceitos de agendamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar modelos de agendamento sem instalar tarefas persistentes

## Pré-requisitos

[Idempotência e simulação](../idempotency/README.pt-BR.md)

## Conceitos

Agendamento separa um gatilho da ação que inicia. Cron costuma usar expressões de calendário; launchd no macOS admite gatilhos de calendário ou intervalo; Agendador de Tarefas do Windows usa gatilhos e ações configurados. Tratamento de execuções perdidas, suspensão, fusos, ambiente e sobreposição varia. Agenda não prova que tarefa concluiu.

## Exemplos

Somente documentação: compare relatório fictício às 08:00 locais nos dias úteis. Cron usa representação comum de cinco campos de calendário, aqui `0 8 * * 1-5` somente como expressão de horário, não entrada instalada. launchd exigiria critérios de calendário para os dias úteis. Agendador de Tarefas do Windows usaria gatilho semanal com dias selecionados e ação configurada. São comparações conceituais, não instruções de instalação. Bash, Zsh, CMD e PowerShell podem fornecer ações de script adequadas aos seus ambientes; shell não é o agendador. Nos três modelos, descreva diretório de trabalho explícito, interpretador confiável, conta permitida, duração finita, logs sanitizados e política para execução perdida ou sobreposição. Nenhum agendador real é invocado.

[especificação M05](../../../docs/specs/shell-scripting-automation/README.pt-BR.md)

## Resultados esperados

Agenda escrita e tabela de decisão, não tarefa em execução. Se execução de segunda falhar, status não zero e evento fixo ficam na tabela fictícia; se houver sobreposição, política proposta evita escritas simultâneas. Sem alegar comportamento real de agendador ou homologação nativa.

## Erros comuns

Não suponha que tarefa agendada herda ambiente interativo, executa após todo gatilho perdido ou tem mesmos privilégios. Não suponha comportamento idêntico de fuso e horário de verão. Gatilho concluído não é script bem-sucedido.

## Segurança

Não instale nem altere entradas cron, agentes launchd, tarefas agendadas, serviços ou jobs persistentes. Não execute comandos de agendamento, use credenciais reais ou eleve. Mantenha atividade inteiramente no papel com horários e resultados fictícios; sem mutações de filesystem ou sistema.

## Atividade guiada

Desenhe calendário semanal e descreva três resultados hipotéticos: conclusão normal, gatilho perdido durante suspensão e execução anterior ainda ativa. Para cada um, indique política pretendida, evidência e se relatório deve ser repetido. Compare três modelos sem instalar nada.

## Resumo

Projete ação, gatilho e política de falhas separadamente; agendamento é somente documental no M05.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Idempotência e simulação](../idempotency/README.pt-BR.md) · [Próxima: Automação portável](../portable-automation/README.pt-BR.md)
