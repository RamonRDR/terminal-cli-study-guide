# Fluxo de diagnóstico

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar sequência reproduzível de hipótese, evidência e verificação

## Pré-requisitos

[Diagnóstico de erros](../error-diagnostics/README.pt-BR.md)

## Conceitos

Diagnóstico é sequência controlada: identificar sintoma, propor hipótese, reproduzir em laboratório limitado, coletar evidência, aplicar correção mínima, verificar resultado e registrar limites. Mude um fator por vez. Contorno sem resultado verificado não prova correção.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

Cenário: leitor fictício espera note.txt contendo ready, mas arquivo ausente. Em diretório novo vazio verificado, confira sintoma sem abrir caminho desconhecido.

Linux Bash/macOS Bash ou Zsh: `test -f note.txt` depois imediatamente `printf '%s\n' "$?"`. CMD: `if exist note.txt (echo present) else (echo missing)`. PowerShell 5.1/7: `Test-Path -LiteralPath 'note.txt' -PathType Leaf`. Hipótese: fixture ausente, não acesso negado. Confirme independentemente caminho ausente e pais seguros. Se arquivo ou link existir inesperadamente, pare e inicie outro laboratório novo; não sobrescreva.

Correção mínima: com editor crie só note.txt ausente com texto fictício ready seguido de newline normal único. Confira arquivo regular link único, identidade, localização e conteúdo esperado. Repita mesmo teste presença, depois leia só fixture: POSIX `cat note.txt`, CMD `type note.txt`, PowerShell `Get-Content -LiteralPath 'note.txt'`. Confira status imediatamente conforme aula anterior e texto exato ready (terminadores dependem plataforma; não normalize conteúdo arbitrário).

Contraste fictício independente: hypothesis=permission-denied; evidence=command-not-found; action=revise-hypothesis; correction=verify-known-tool-path; result=not-yet-verified. Segundo caso exige nova evidência, não elevação. Sem mudanças PATH no primeiro exercício.

## Resultados esperados

Ausência inicial conhecida produz POSIX não zero, CMD missing, PowerShell False. Após correção mesmos testes produzem POSIX zero, CMD present, PowerShell True; fixture conhecida lê ready. Isso estabelece diagnóstico controlado de arquivo ausente, não diagnóstico universal de todo erro. Contraste fictício segue não resolvido até verificar.

## Erros comuns

Não mude várias variáveis, sobrescreva arquivos, altere PATH ou permissões globais ou interprete comando bem-sucedido como prova de hipótese original sem contraste pré/pós. Não esconda falhas inesperadas.

## Segurança

Use só raiz descartável nova verificada e fixture ausente conhecida. Não toque arquivos pessoais, mude sistema, eleve, acesse rede externa ou colete logs com segredos. Se guardas falham, não corrija. Deixe laboratório intacto se limpeza segura não confirmável; nunca delete amplamente.

## Atividade guiada

Escreva relatório cinco campos: hypothesis=missing fixture; evidence=absence; cause=controlled missing file; correction=create only verified absent fixture; verification=presence plus ready. Acrescente shell/plataforma observados, status e limite sem caminhos privados. Para contraste fictício, escreva hipótese revisada e próxima checagem somente leitura, não falso sucesso.

## Resumo

Prove causa por contraste mínimo controlado, então verifique correção exata e informe incerteza restante.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Diagnóstico de erros](../error-diagnostics/README.pt-BR.md)
