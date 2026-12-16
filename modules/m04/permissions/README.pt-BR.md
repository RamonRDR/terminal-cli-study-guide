# Permissões e acesso

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar permissões Unix e conceitos de acesso Windows

## Pré-requisitos

[Encerramento de processos descartáveis](../stop-process/README.pt-BR.md)

## Conceitos

Modos POSIX descrevem bits leitura/escrita/execução do dono, grupo e outros; execução em diretório significa travessia. umask limita permissões iniciais, não modos existentes. Atributos Windows como ReadOnly são separados de entradas ACL e acesso efetivo; ACL lista regras, token real e herança influenciam acesso. Modo ou atributo sozinho não prova negação.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

Crie note.txt fictício ausente com editor no novo workspace verificado. Confira regular, link único, próprio da conta treinamento, todos pais diretórios comuns, sem symlink/junction/reparse point, registre privadamente metadados e bytes iniciais. Se identidade, link count ou confinamento não verificáveis, não mude; use exemplo fictício.

Linux Bash usa `stat -c '%a %h %d %i' note.txt`; macOS Bash/Zsh usa `stat -f '%Lp %l %d %i' note.txt`; ambos podem usar `ls -ld note.txt`. Campos são modo, link count, dispositivo, inode nessa ordem. Confirme modo exato 600, link count 1 e mesmo dispositivo/inode em cada checagem; se modo inicial diferente, não mude para exercício. Só nessas condições, `chmod u-w note.txt`, inspecione 400 esperado, verifique bytes intactos, depois `chmod u+w note.txt` e confirme 600 original e identidade. Se divergência ou substituição, pare; não restaure outro arquivo cegamente.

CMD: `attrib note.txt` e `icacls note.txt` são inspeção somente leitura (icacls sem opções de modificação). PowerShell 5.1/7: `Get-Item -LiteralPath 'note.txt' -Force` e `Get-Acl -LiteralPath 'note.txt'` na mesma fixture, ACL somente leitura. `fsutil hardlink list note.txt` pode auxiliar inspeção de link count só se disponível sem elevação; um nome listado não prova confinamento de pais ou identidade estável. LinkType vazio insuficiente. Demonstração reversível atributo Windows, só com identidade regular link único verificada independentemente, ReadOnly=false inicial e ACL intacta: `attrib +r note.txt`, confira ReadOnly=true e mesma identidade, depois `attrib -r note.txt` e confirme ReadOnly=false e bytes/ACL intactos. Mesma ferramenta atributo pode ser invocada de ambos PowerShell com caminho sistema verificado. Se checagens inviáveis, não mude nada. Restaure só enquanto identidade comprovada; nunca eleve ou altere ACL para resgatar limpeza.

Trace POSIX fictício: mesmo inode, link count 1, 600 para 400 para 600. Windows fictício: mesmo arquivo, ReadOnly false para true para false, ACL intacta.

## Resultados esperados

Modos POSIX esperados 600, 400, 600; só bit escrita do dono muda. Atributo Windows esperado false, true, false; ACL intacta. São observações de metadados, não garantia de negação de escrita. Bytes da fixture e metadados originais devem ser restaurados.

## Erros comuns

Não iguale chmod a icacls ou atributo a ACL; não infira negação efetiva a partir de administrador, root ou bit do dono sozinho. Não mude umask esperando mudar arquivos existentes. Comando de metadado bem-sucedido não prova alvo correto.

## Segurança

Sem mudanças recursivas de permissão, propriedade, edição ACL, elevação ou arquivos de sistema. Rejeite hard links, reparse points e identidade incerta antes da mutação; prefira operações vinculadas a handle/descritor quando disponíveis. Checagens manuais não são atômicas contra trocas hostis concorrentes. Se guarda falha, deixe laboratório descartável verificado intacto e use registros fictícios; sem limpeza wildcard ou restauração cega. Mantenha ACL e identidade reais privadas.

## Atividade guiada

Explique três dígitos octais em 600 e 400 e por que transição ReadOnly Windows não equivale. Compare trace fictício com inseguro onde link count vira 2; identifique condição de parada. Se todas precondições reais, confira metadado reversível e registre só restored=true.

## Resumo

Inspecione e restaure somente metadados descartáveis verificados; permissões, atributos, ACLs e acesso efetivo são distintos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Encerramento de processos descartáveis](../stop-process/README.pt-BR.md) · [Próxima: Identidade e privilégio mínimo](../identity/README.pt-BR.md)
