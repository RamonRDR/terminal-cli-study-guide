# Informações de sistema e recursos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspecionar SO, disco e recursos em modo somente leitura

## Pré-requisitos

[Identidade e privilégio mínimo](../identity/README.pt-BR.md)

## Conceitos

Família SO, arquitetura CPU, capacidade disco, espaço livre e tamanho alocado descrevem propriedades distintas. Bytes aparentes podem diferir de blocos alocados. Valores mudam; resultado válido tem unidades e relações significativas, não número universal.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

Crie note.txt ausente regular link único com bytes ASCII fictícios exatos abc (sem newline) no workspace verificado por editor que salve sem BOM ou newline; senão registre contagem real de bytes incluindo newline. Não escreva em sistema.

Linux Bash/macOS Bash ou Zsh: `uname -s` e `uname -m` inspecionam família kernel e arquitetura; `df -k .` mostra capacidade filesystem na localização atual e `du -k note.txt` blocos alocados fixture; `wc -c < note.txt` mede bytes. Formatos GNU/BSD e contabilidade blocos podem diferir.

CMD: `ver` informa versão Windows; `dir /-c note.txt` informa tamanho fixture nomeada e volume. `systeminfo` pode revelar host e instalação; só ilustrativo, não execute como parte exercício. PowerShell 5.1/7: `[System.Environment]::OSVersion.Platform` para plataforma; `Get-Item -LiteralPath 'note.txt' | Select-Object Length` para comprimento em bytes; `Get-PSDrive -PSProvider FileSystem` ilustra capacidade drives filesystem, mas evite dump de todos em relatório e inspecione só drive do workspace atual verificado privadamente. Sem dump inventário SO.

Registros fictícios: capacidade 1000 KiB, disponível 400 KiB, comprimento note 3 bytes, alocado 4 KiB.

## Resultados esperados

Comprimento 3 só se bytes exatamente abc. Blocos alocados podem diferir. Capacidade e disponível devem ter unidades coerentes não negativas; disponível não maior que capacidade. Nomes kernel e arquitetura variam. Registre relação esperada, não totais exatos da máquina.

## Erros comuns

Não compare KiB com bytes, espaço livre com memória, tamanho alocado com comprimento conteúdo. Não suponha formatos GNU/BSD ou strings versão SO iguais. VM pode informar recursos virtuais.

## Segurança

Leia somente indicadores necessários e arquivo fictício. Não compartilhe nome máquina, números série, software instalado, lista completa drives ou caminhos. Sem mudanças sistema ou limpeza externa. Se saída contém dados sensíveis, mantenha local e relate só checagens semânticas.

## Atividade guiada

Calcule fração disponível fictícia 400/1000 e diferencie 3 bytes de 4 KiB alocado. Confira tamanho da fixture fictícia se seguro e informe só matches-expected e unidades, não capacidade real.

## Resumo

Use fatos somente leitura restritos com unidades corretas e compare relações semânticas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Identidade e privilégio mínimo](../identity/README.pt-BR.md) · [Próxima: Diagnóstico básico de rede](../network-diagnostics/README.pt-BR.md)
