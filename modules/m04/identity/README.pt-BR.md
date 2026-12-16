# Identidade e privilégio mínimo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspecionar identidade sem exigir elevação administrativa

## Pré-requisitos

[Permissões e acesso](../permissions/README.pt-BR.md)

## Conceitos

Autenticação estabelece identidade; autorização avalia ações permitidas. IDs efetivos de usuário/grupo POSIX podem diferir dos reais; tokens Windows e grupos não equivalem à elevação efetiva. Privilégio mínimo usa apenas permissões necessárias à tarefa.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

Linux Bash/macOS Bash ou Zsh: `id -u` e `id -g` inspecionam privadamente identidades numéricas efetivas; `id` pode incluir nomes de grupos, só ilustrativo. Confira UID diferente de zero antes de prosseguir; compare com conta treinamento, não UID fixo. CMD: `whoami` localmente na conta dedicada; `whoami /groups` ilustra grupos mas não prova elevação e saída bruta não faz parte da atividade.

PowerShell 5.1/7: `[System.Security.Principal.WindowsIdentity]::GetCurrent()` representa identidade atual; não imprima objeto. Use `([System.Security.Principal.WindowsPrincipal]::new([System.Security.Principal.WindowsIdentity]::GetCurrent())).IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)` para inspecionar associação à função administrador do principal atual como booleano, não enumerar SIDs. É checagem de função Windows, não avaliação completa de política. Se True ou estado não elevado não estabelecido, pare prática real. Aluno CMD precisa verificar separadamente sessão não elevada com controles confiáveis de conta/sessão; whoami sozinho não consegue.

Identidades fictícias: conta A UID efetivo 1001, não elevada; B UID efetivo 0; token Windows C administrador false, D true. Exemplos, não valores da máquina.

## Resultados esperados

Identidade pode ser inspecionada sem elevação. UID root 0 POSIX é condição de parada. Associação à função Windows é indicador; false não prova todas permissões restritas. Informe só correspondência conta treinamento e condição não elevada verificada ou desconhecida.

## Erros comuns

Não confunda login com autorização efetiva, associação conta com token elevado, nem inspecione todos tokens. Não suponha admin necessário para ler arquivo simples.

## Segurança

Sem sudo, runas, iniciar admin, impersonação, mudanças contas/grupos ou credenciais reais. Não copie nomes reais, SIDs ou grupos em relatórios. Pare se privilégio/conta não verificáveis; use atividade fictícia.

## Atividade guiada

Para fictícios A, B, C, D decida prosseguir, parar ou exigir mais evidência, explicando identidade versus autorização. Se sessão real verificada, registre só identity-match e resultado checagem privilégio.

## Resumo

Saiba qual identidade atua, confira apenas privilégios necessários, nunca eleve só para fazer exercício passar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Permissões e acesso](../permissions/README.pt-BR.md) · [Próxima: Informações de sistema e recursos](../system-info/README.pt-BR.md)
