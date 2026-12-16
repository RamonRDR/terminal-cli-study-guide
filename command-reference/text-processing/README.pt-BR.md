# Processamento de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de seleção, contagem e transformação de texto

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Leitura de texto](../../modules/m02/read-text/README.pt-BR.md) · [Filtragem de texto](../../modules/m02/filter-text/README.pt-BR.md) · [Ordenação e transformação](../../modules/m02/transform-text/README.pt-BR.md) · [Codificação e finais de linha](../../modules/m02/encoding/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Ler texto (m08.text-processing.read-text)

Leia note.txt fictício ASCII; interpretação textual não é comparação exata de bytes.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.read-text.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cat note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `cat` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.read-text.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cat note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `cat` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.read-text.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cat note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `cat` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.read-text.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.read-text.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt`
  - Operandos fixos: `-LiteralPath note.txt`
  - Dependências: `Get-Content` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.read-text.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt`
  - Operandos fixos: `-LiteralPath note.txt`
  - Dependências: `Get-Content` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Ler primeiras linhas (m08.text-processing.first-lines)

Leia no máximo as duas primeiras linhas da fixture textual, preservando a ordem.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.first-lines.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `head -n 2 note.txt`
  - Operandos fixos: `-n 2 note.txt`
  - Dependências: `head` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.first-lines.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `head -n 2 note.txt`
  - Operandos fixos: `-n 2 note.txt`
  - Dependências: `head` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.first-lines.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `head -n 2 note.txt`
  - Operandos fixos: `-n 2 note.txt`
  - Dependências: `head` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.first-lines.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.first-lines.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt -TotalCount 2`
  - Operandos fixos: `-LiteralPath note.txt -TotalCount 2`
  - Dependências: `Get-Content` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.first-lines.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt -TotalCount 2`
  - Operandos fixos: `-LiteralPath note.txt -TotalCount 2`
  - Dependências: `Get-Content` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Ler últimas linhas (m08.text-processing.last-lines)

Leia no máximo as duas últimas linhas da fixture regular, não um log ao vivo.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.last-lines.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tail -n 2 note.txt`
  - Operandos fixos: `-n 2 note.txt`
  - Dependências: `tail` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.last-lines.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tail -n 2 note.txt`
  - Operandos fixos: `-n 2 note.txt`
  - Dependências: `tail` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.last-lines.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tail -n 2 note.txt`
  - Operandos fixos: `-n 2 note.txt`
  - Dependências: `tail` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.last-lines.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.last-lines.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt -Tail 2`
  - Operandos fixos: `-LiteralPath note.txt -Tail 2`
  - Dependências: `Get-Content` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.last-lines.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt -Tail 2`
  - Operandos fixos: `-LiteralPath note.txt -Tail 2`
  - Dependências: `Get-Content` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Buscar texto literal (m08.text-processing.match-literal)

Selecione linhas contendo o literal demo; diferencie ausência de match de erro de leitura.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.match-literal.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `grep -F demo note.txt`
  - Operandos fixos: `-F demo note.txt`
  - Dependências: `grep` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.match-literal.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `grep -F demo note.txt`
  - Operandos fixos: `-F demo note.txt`
  - Dependências: `grep` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.match-literal.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `grep -F demo note.txt`
  - Operandos fixos: `-F demo note.txt`
  - Dependências: `grep` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.match-literal.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `findstr /L /C:"demo" note.txt`
  - Operandos fixos: `/L /C:"demo" note.txt`
  - Dependências: `findstr.exe` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.match-literal.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Select-String -LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Operandos fixos: `-LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Dependências: `Select-String` · `tool`
  - Entrada: `text-file` · Saída: `object:MatchInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.match-literal.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Select-String -LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Operandos fixos: `-LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Dependências: `Select-String` · `tool`
  - Entrada: `text-file` · Saída: `object:MatchInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Buscar padrão (m08.text-processing.match-pattern)

Busque linhas iniciadas por demo; dialetos regex diferem, esta âncora não implica equivalência geral.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.match-pattern.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `grep '^demo' note.txt`
  - Operandos fixos: `'^demo' note.txt`
  - Dependências: `grep` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.match-pattern.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `grep '^demo' note.txt`
  - Operandos fixos: `'^demo' note.txt`
  - Dependências: `grep` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.match-pattern.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `grep '^demo' note.txt`
  - Operandos fixos: `'^demo' note.txt`
  - Dependências: `grep` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.match-pattern.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `findstr /R /B /C:"demo" note.txt`
  - Operandos fixos: `/R /B /C:"demo" note.txt`
  - Dependências: `findstr.exe` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.match-pattern.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Select-String -LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Operandos fixos: `-LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Dependências: `Select-String` · `tool`
  - Entrada: `text-file` · Saída: `object:MatchInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.match-pattern.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Select-String -LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Operandos fixos: `-LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Dependências: `Select-String` · `tool`
  - Entrada: `text-file` · Saída: `object:MatchInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Contar linhas (m08.text-processing.count-lines)

Conte registros em fixture ASCII com newline final; wc conta quebras, PowerShell conta registros.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.count-lines.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wc -l < note.txt`
  - Operandos fixos: `-l < note.txt`
  - Dependências: `wc` · `tool`
  - Entrada: `text-file` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.count-lines.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wc -l < note.txt`
  - Operandos fixos: `-l < note.txt`
  - Dependências: `wc` · `tool`
  - Entrada: `text-file` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.count-lines.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wc -l < note.txt`
  - Operandos fixos: `-l < note.txt`
  - Dependências: `wc` · `tool`
  - Entrada: `text-file` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.count-lines.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find /v /c "" < note.txt`
  - Operandos fixos: `/v /c "" < note.txt`
  - Dependências: `find.exe` · `tool`
  - Entrada: `text-file` · Saída: `text:number`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.count-lines.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Content -LiteralPath note.txt | Measure-Object).Count`
  - Operandos fixos: `-LiteralPath note.txt | Measure-Object).Count`
  - Dependências: `Get-Content`, `Measure-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:Int32`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.count-lines.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Content -LiteralPath note.txt | Measure-Object).Count`
  - Operandos fixos: `-LiteralPath note.txt | Measure-Object).Count`
  - Dependências: `Get-Content`, `Measure-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:Int32`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Ordenar linhas (m08.text-processing.sort-lines)

Ordene linhas ASCII fictícias; locale e caixa diferem, não presuma mesma colação.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.sort-lines.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `LC_ALL=C sort note.txt`
  - Operandos fixos: `sort note.txt`
  - Dependências: `sort` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.sort-lines.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `LC_ALL=C sort note.txt`
  - Operandos fixos: `sort note.txt`
  - Dependências: `sort` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.sort-lines.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `LC_ALL=C sort note.txt`
  - Operandos fixos: `sort note.txt`
  - Dependências: `sort` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.sort-lines.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sort < note.txt`
  - Operandos fixos: `< note.txt`
  - Dependências: `sort.exe` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.sort-lines.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Operandos fixos: `-LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Dependências: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.sort-lines.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Operandos fixos: `-LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Dependências: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Selecionar linhas únicas (m08.text-processing.unique-lines)

Selecione linhas distintas após ordenar fixture comum; uniq sozinho só une duplicatas adjacentes.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.unique-lines.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `LC_ALL=C sort -u note.txt`
  - Operandos fixos: `sort -u note.txt`
  - Dependências: `sort` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.unique-lines.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `LC_ALL=C sort -u note.txt`
  - Operandos fixos: `sort -u note.txt`
  - Dependências: `sort` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.unique-lines.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `LC_ALL=C sort -u note.txt`
  - Operandos fixos: `sort -u note.txt`
  - Dependências: `sort` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.unique-lines.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.unique-lines.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Operandos fixos: `-LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Dependências: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.unique-lines.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Operandos fixos: `-LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Dependências: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Substituir texto (m08.text-processing.replace-text)

Exiba cópia transformada trocando demo por sample; não edite origem in-place.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.replace-text.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sed 's/demo/sample/g' note.txt`
  - Operandos fixos: `'s/demo/sample/g' note.txt`
  - Dependências: `sed` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.replace-text.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sed 's/demo/sample/g' note.txt`
  - Operandos fixos: `'s/demo/sample/g' note.txt`
  - Dependências: `sed` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.replace-text.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sed 's/demo/sample/g' note.txt`
  - Operandos fixos: `'s/demo/sample/g' note.txt`
  - Dependências: `sed` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.replace-text.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.replace-text.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Operandos fixos: `-LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Dependências: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.replace-text.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Operandos fixos: `-LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Dependências: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

### Selecionar campos (m08.text-processing.select-fields)

Extraia o primeiro campo de registros fictícios delimitados por pipe; isso não é parser CSV.

Detalhes: CMD FOR /F ignora linhas vazias e agrupa delimitadores; fixture sem campos vazios.

Fixture: note.txt ASCII linhas demo, beta, demo, todas com newline; records.txt linhas A|2 e B|3, sem campos vazios. Use LF/CRLF conforme ambiente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.text-processing.select-fields.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cut -d '|' -f 1 records.txt`
  - Operandos fixos: `-d '|' -f 1 records.txt`
  - Dependências: `cut` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.select-fields.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cut -d '|' -f 1 records.txt`
  - Operandos fixos: `-d '|' -f 1 records.txt`
  - Dependências: `cut` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.select-fields.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cut -d '|' -f 1 records.txt`
  - Operandos fixos: `-d '|' -f 1 records.txt`
  - Dependências: `cut` · `tool`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.select-fields.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for /f "tokens=1 delims=|" %I in (records.txt) do @echo %I`
  - Operandos fixos: `/f "tokens=1 delims=|" %I in (records.txt) do @echo %I`
  - Dependências: `builtin` · `shell`
  - Entrada: `text-file` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.select-fields.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Operandos fixos: `-LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Dependências: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.select-fields.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Content -LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Operandos fixos: `-LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Dependências: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.read-text` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../file-search/README.pt-BR.md) · [Próximo](../streams-pipelines/README.pt-BR.md)
