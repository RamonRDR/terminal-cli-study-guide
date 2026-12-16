# Busca e metadados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de busca e inspeção de metadados

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Busca de arquivos](../../modules/m01/search-files/README.pt-BR.md) · [Metadados e links](../../modules/m01/metadata-links/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Buscar por nome (m08.file-search.find-by-name)

Busque na árvore demo delimitada o nome literal note.txt; sem links na fixture.

Detalhes: Limite a fixture a entradas comuns, visíveis e não de sistema com membros exatos conhecidos; curingas e regras de caixa do CMD podem casar nomes curtos ou com outra caixa, então compare com a lista conhecida.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.find-by-name.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -name note.txt`
  - Operandos fixos: `demo -type f -name note.txt`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-name.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -name note.txt`
  - Operandos fixos: `demo -type f -name note.txt`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-name.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -name note.txt`
  - Operandos fixos: `demo -type f -name note.txt`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-name.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir /s /b /a-d demo\note.txt`
  - Operandos fixos: `/s /b /a-d demo\note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-name.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Operandos fixos: `-LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Dependências: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-name.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Operandos fixos: `-LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Dependências: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

### Buscar por extensão (m08.file-search.find-by-extension)

Selecione arquivos regulares com extensão txt; regras de maiúsculas variam por shell e filesystem.

Detalhes: Limite a fixture a entradas comuns, visíveis e não de sistema com membros exatos conhecidos; curingas e regras de caixa do CMD podem casar nomes curtos ou com outra caixa, então compare com a lista conhecida.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.find-by-extension.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -name '*.txt'`
  - Operandos fixos: `demo -type f -name '*.txt'`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-extension.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -name '*.txt'`
  - Operandos fixos: `demo -type f -name '*.txt'`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-extension.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -name '*.txt'`
  - Operandos fixos: `demo -type f -name '*.txt'`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-extension.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir /s /b /a-d demo\*.txt`
  - Operandos fixos: `/s /b /a-d demo\*.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-extension.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Operandos fixos: `-LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-extension.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Operandos fixos: `-LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

### Buscar por tipo (m08.file-search.find-by-type)

Selecione arquivos regulares em vez de diretórios; fixture comum, links excluídos no preflight.

Detalhes: Limite a fixture a entradas comuns, visíveis e não de sistema com membros exatos conhecidos; curingas e regras de caixa do CMD podem casar nomes curtos ou com outra caixa, então compare com a lista conhecida.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.find-by-type.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f`
  - Operandos fixos: `demo -type f`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-type.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f`
  - Operandos fixos: `demo -type f`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-type.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f`
  - Operandos fixos: `demo -type f`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-type.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir /s /b /a-d demo`
  - Operandos fixos: `/s /b /a-d demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-type.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -File -Recurse`
  - Operandos fixos: `-LiteralPath demo -File -Recurse`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-type.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -File -Recurse`
  - Operandos fixos: `-LiteralPath demo -File -Recurse`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

### Buscar por tamanho (m08.file-search.find-by-size)

Encontre arquivos comuns maiores que três bytes; use bytes em vez de blocos arredondados.

Detalhes: Limite a fixture a entradas comuns, visíveis e não de sistema com membros exatos conhecidos; curingas e regras de caixa do CMD podem casar nomes curtos ou com outra caixa, então compare com a lista conhecida.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.find-by-size.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -size +3c`
  - Operandos fixos: `demo -type f -size +3c`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-size.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -size +3c`
  - Operandos fixos: `demo -type f -size +3c`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-size.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -size +3c`
  - Operandos fixos: `demo -type f -size +3c`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-size.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-size.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Operandos fixos: `-LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Dependências: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-size.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Operandos fixos: `-LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Dependências: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

### Buscar por modificação (m08.file-search.find-by-modification)

Encontre arquivos modificados na janela do último dia da ferramenta; arredondamento e relógio importam.

Detalhes: find -mtime -1 do BSD arredonda a idade para cima em períodos inteiros de 24 horas, então arquivo recente pode ser excluído; GNU e BSD não são equivalentes. Contraste com timestamps controlados e considere o limite do calendário local.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.find-by-modification.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -mtime -1`
  - Operandos fixos: `demo -type f -mtime -1`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-modification.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -mtime -1`
  - Operandos fixos: `demo -type f -mtime -1`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-modification.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -type f -mtime -1`
  - Operandos fixos: `demo -type f -mtime -1`
  - Dependências: `find` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-modification.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-modification.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Operandos fixos: `-LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Dependências: `Get-ChildItem`, `Where-Object`, `Get-Date` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-modification.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Operandos fixos: `-LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Dependências: `Get-ChildItem`, `Where-Object`, `Get-Date` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

### Consultar tamanho (m08.file-search.inspect-file-size)

Consulte tamanho lógico em bytes de note.txt, não blocos alocados.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.inspect-file-size.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -c '%s' note.txt`
  - Operandos fixos: `-c '%s' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `fixture-path` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-file-size.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%z' note.txt`
  - Operandos fixos: `-f '%z' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `fixture-path` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-file-size.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%z' note.txt`
  - Operandos fixos: `-f '%z' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `fixture-path` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-file-size.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for %I in (note.txt) do @echo %~zI`
  - Operandos fixos: `%I in (note.txt) do @echo %~zI`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `text:number`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-file-size.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath note.txt).Length`
  - Operandos fixos: `-LiteralPath note.txt).Length`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:Int64`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-file-size.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath note.txt).Length`
  - Operandos fixos: `-LiteralPath note.txt).Length`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:Int64`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

### Consultar datas e horários (m08.file-search.inspect-timestamps)

Consulte informação de modificação; campos GNU e BSD stat diferem e criação não é universal.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.inspect-timestamps.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -c '%y' note.txt`
  - Operandos fixos: `-c '%y' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-timestamps.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%Sm' note.txt`
  - Operandos fixos: `-f '%Sm' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-timestamps.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%Sm' note.txt`
  - Operandos fixos: `-f '%Sm' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-timestamps.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for %I in (note.txt) do @echo %~tI`
  - Operandos fixos: `%I in (note.txt) do @echo %~tI`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-timestamps.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath note.txt).LastWriteTime`
  - Operandos fixos: `-LiteralPath note.txt).LastWriteTime`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:DateTime`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-timestamps.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath note.txt).LastWriteTime`
  - Operandos fixos: `-LiteralPath note.txt).LastWriteTime`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:DateTime`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

### Consultar destino de link (m08.file-search.inspect-link-target)

Inspecione link simbólico descartável demo-link pré-criado sem abrir o destino; propriedades variam.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Árvore demo/ pequena comum com tamanhos e datas conhecidos. Só inspeção de link usa demo-link pré-criado, nunca siga alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.file-search.inspect-link-target.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `readlink demo-link`
  - Operandos fixos: `demo-link`
  - Dependências: `readlink` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-link-target.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `readlink demo-link`
  - Operandos fixos: `demo-link`
  - Dependências: `readlink` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-link-target.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `readlink demo-link`
  - Operandos fixos: `demo-link`
  - Dependências: `readlink` · `tool`
  - Entrada: `fixture-path` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-link-target.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-link-target.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath demo-link).Target`
  - Operandos fixos: `-LiteralPath demo-link).Target`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-link-target.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath demo-link).Target`
  - Operandos fixos: `-LiteralPath demo-link).Target`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.search-files` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../file-management/README.pt-BR.md) · [Próximo](../text-processing/README.pt-BR.md)
