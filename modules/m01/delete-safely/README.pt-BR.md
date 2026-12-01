# Exclusão segura

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar efeitos destrutivos e conferir a seleção de alvos

## Pré-requisitos

[Cópia e movimentação](../copy-move/README.pt-BR.md)

## Conceitos

A exclusão pelo terminal costuma ignorar a lixeira. Confira um único arquivo regular exato antes de decidir removê-lo. WhatIf no PowerShell descreve a ação proposta sem executá-la; del /p no CMD e rm -i no Unix solicitam confirmação, mas não são simulações. Excluir link não é excluir seu alvo.

## Exemplos

Crie laboratório novo com workspace regular, disposable.txt e keep.txt, todos fictícios. Confira caminhos completos e tipos; inspecione disposable.txt primeiro. Somente se escolher remover exatamente esse arquivo, execute a confirmação e aprove apenas o alvo esperado. Uma prévia de leitura basta para praticar sem excluir.

Antes de qualquer comando de exclusão, confirme o caminho absoluto registrado do laboratório e inspecione cada componente pai pelo gerenciador: diretório local comum, não link simbólico, junção ou outro reparse point. Se não puder confirmar isso positivamente, pare após a inspeção de leitura. Execute as verificações abaixo uma por vez, a partir da raiz conferida do laboratório, não como um bloco colado.

Verificação de leitura no CMD: `cd`; `dir /a .`; `dir /a:l /b .`; `dir /a workspace`; `dir /a:l /b workspace`. Nas listagens dos pais, confirme workspace como diretório comum e disposable.txt como arquivo regular exato com tamanho em bytes, não diretório nem entrada reparse. Rejeite workspace ou disposable.txt na respectiva listagem reparse; a ausência de correspondências pode ser informada como arquivo não encontrado. Se alguma saída for ambígua ou uma inspeção falhar inesperadamente, pare. Listagem de nomes simples não comprova tipo. CMD del aceita um diretório como alvo e pode excluir arquivos dentro dele mesmo sem recursão ou curingas; consulte a [documentação Microsoft del](https://learn.microsoft.com/pt-br/windows-server/administration/windows-commands/del).

Verificação de leitura no Windows PowerShell 5.1 / PowerShell 7: `Get-Location`; `Get-Item -LiteralPath '.', 'workspace', 'workspace/disposable.txt' | Select-Object FullName,PSIsContainer,Attributes,LinkType`. Exija caminhos completos exatos, containers para os dois diretórios, não container para disposable.txt, sem atributo ReparsePoint nem tipo de link em qualquer entrada. Pare se alguma conferência for incerta.

Verificação de leitura no Bash / Zsh: `pwd -P`; `ls -ld . workspace workspace/disposable.txt`. Exija o caminho físico registrado do laboratório, tipo d nos dois diretórios, tipo - no arquivo exato e nenhum link simbólico. Confira os componentes pais conforme acima.

Somente após todas as verificações aplicáveis passarem, execute opcionalmente o comando de confirmação correspondente abaixo. Não aprove outro alvo; pare se listagem ou alvo mudar. Estes comandos não garantem proteção contra mudanças concorrentes.

CMD: `dir /b workspace\disposable.txt`; `del /p workspace\disposable.txt`; `dir /b workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Item -LiteralPath workspace/disposable.txt`; `Remove-Item -LiteralPath workspace/disposable.txt -WhatIf`; `Remove-Item -LiteralPath workspace/disposable.txt -Confirm`; `Get-ChildItem -LiteralPath workspace`.

Bash / Zsh: `ls -l workspace/disposable.txt`; `rm -i workspace/disposable.txt`; `ls workspace`.

Use apenas laboratório M00 novo, conferido e descartável com arquivos fictícios. Confira a localização absoluta antes de cada alteração; sem elevação. Os exemplos são didáticos; somente casos fixos no [escopo de evidências M01](../../../docs/specs/filesystem-navigation/README.pt-BR.md) são testados pelo CI. Git Bash, WSL e emuladores de terminal não são certificados.

## Resultados esperados

Resultados esperados: cada verificação de leitura mantém os dois arquivos intactos. Após exclusão confirmada resta apenas keep.txt; se recusada ou apenas prévia, ambos permanecem. Confira com a listagem final. Não é obrigatório excluir.

## Erros comuns

Curingas podem atingir mais itens que o desejado e cd malsucedido pode manter diretório antigo. WhatIf não é backup. Ausência de confirmação não comprova segurança.

## Segurança

Nunca use remoção recursiva, forçada ou com curingas, raízes, dados pessoais, diretórios, links ou acesso administrador. Se algo for inesperado, pare; deixe o laboratório para inspeção posterior.

## Atividade guiada

Faça apenas a prévia primeiro e identifique qual arquivo deve permanecer. Opcionalmente confirme exclusão do arquivo descartável exato e compare listagens antes e depois.

## Resumo

Inspecione, decida, confirme um único alvo descartável exato e confira o que restou.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Cópia e movimentação](../copy-move/README.pt-BR.md) · [Próxima: Busca de arquivos](../search-files/README.pt-BR.md)
