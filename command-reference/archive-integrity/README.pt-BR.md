# Arquivamento e integridade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de arquivamento, compressão e verificação de integridade

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Utilitário de backup e restauração](../../projects/backup-restore-utility/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Criar arquivo TAR ou ZIP (m08.archive-integrity.create-archive)

Crie arquivo TAR ou ZIP da árvore demo pequena comum sem links em caminho ausente; empacotar não implica compressão, e TAR e ZIP são formatos distintos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Escreve arquivo de pacote ou restaurado limitado.

Segurança: Só arquivo pequeno próprio e allowlist exata de membros. Rejeite travessia, caminhos absolutos, links, junctions e destinos ocupados antes de extrair. Limite tamanho e compare bytes independentemente.

- **ubuntu-bash** · `m08.archive-integrity.create-archive.ubuntu-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A1 resolved=tar version=1.35`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-bash** · `m08.archive-integrity.create-archive.macos-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A1 resolved=bsdtar version=3.5.3`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-zsh** · `m08.archive-integrity.create-archive.macos-zsh` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A1 resolved=bsdtar version=3.5.3`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-cmd** · `m08.archive-integrity.create-archive.windows-cmd` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar.exe -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar.exe -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A1 resolved=tar.exe version=3.8.9`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-5.1** · `m08.archive-integrity.create-archive.windows-powershell-5.1` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Operandos fixos: `-Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Dependências: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - phase: `create, missing-source`
  - runtime: `Windows; label=Windows PowerShell version=5.1.26100.33822 executable=trusted-resolved; label=Windows PowerShell group=A1 resolved=Microsoft.PowerShell.Archive version=1.0.1.0`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-7** · `m08.archive-integrity.create-archive.windows-powershell-7` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Operandos fixos: `-Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Dependências: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - phase: `create, missing-source`
  - runtime: `Windows; label=PowerShell 7 version=7.6.10 executable=trusted-resolved; label=PowerShell 7 group=A1 resolved=Microsoft.PowerShell.Archive version=1.2.7`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`

### Listar membros do arquivo (m08.archive-integrity.list-archive)

Consulte nomes dos membros de arquivo próprio conhecido sem extrair; listagem não valida extração segura.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.archive-integrity.list-archive.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tar -tf demo.tar`
  - Operandos fixos: `-tf demo.tar`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.list-archive.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tar -tf demo.tar`
  - Operandos fixos: `-tf demo.tar`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.list-archive.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tar -tf demo.tar`
  - Operandos fixos: `-tf demo.tar`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.list-archive.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tar.exe -tf demo.tar`
  - Operandos fixos: `-tf demo.tar`
  - Dependências: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.list-archive.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.list-archive.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

### Extrair arquivo confiável (m08.archive-integrity.extract-archive)

Extraia apenas arquivo próprio verificado em fresh novo vazio confinado após checar todos membros contra travessia, links e allowlist exata.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Escreve arquivo de pacote ou restaurado limitado.

Segurança: Só arquivo pequeno próprio e allowlist exata de membros. Rejeite travessia, caminhos absolutos, links, junctions e destinos ocupados antes de extrair. Limite tamanho e compare bytes independentemente.

- **ubuntu-bash** · `m08.archive-integrity.extract-archive.ubuntu-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A1 resolved=tar version=1.35`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-bash** · `m08.archive-integrity.extract-archive.macos-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A1 resolved=bsdtar version=3.5.3`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-zsh** · `m08.archive-integrity.extract-archive.macos-zsh` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A1 resolved=bsdtar version=3.5.3`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-cmd** · `m08.archive-integrity.extract-archive.windows-cmd` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `tar.exe -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar.exe -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A1 resolved=tar.exe version=3.8.9`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-5.1** · `m08.archive-integrity.extract-archive.windows-powershell-5.1` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Operandos fixos: `-LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Dependências: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - phase: `extract, occupied`
  - runtime: `Windows; label=Windows PowerShell version=5.1.26100.33822 executable=trusted-resolved; label=Windows PowerShell group=A1 resolved=Microsoft.PowerShell.Archive version=1.0.1.0`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-7** · `m08.archive-integrity.extract-archive.windows-powershell-7` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Operandos fixos: `-LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Dependências: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - phase: `extract, occupied`
  - runtime: `Windows; label=PowerShell 7 version=7.6.10 executable=trusted-resolved; label=PowerShell 7 group=A1 resolved=Microsoft.PowerShell.Archive version=1.2.7`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`

### Compactar arquivo individual (m08.archive-integrity.compress-file)

Comprima um arquivo regular próprio sem remover a origem; formato gzip, não arquivo de diretório.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Escreve arquivo de pacote ou restaurado limitado.

Segurança: Só arquivo pequeno próprio e allowlist exata de membros. Rejeite travessia, caminhos absolutos, links, junctions e destinos ocupados antes de extrair. Limite tamanho e compare bytes independentemente.

- **ubuntu-bash** · `m08.archive-integrity.compress-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `gzip -c note.txt > fresh.gz`
  - Operandos fixos: `-c note.txt > fresh.gz`
  - Dependências: `gzip` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compress-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `gzip -c note.txt > fresh.gz`
  - Operandos fixos: `-c note.txt > fresh.gz`
  - Dependências: `gzip` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compress-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `gzip -c note.txt > fresh.gz`
  - Operandos fixos: `-c note.txt > fresh.gz`
  - Dependências: `gzip` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compress-file.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compress-file.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compress-file.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

### Descompactar arquivo individual (m08.archive-integrity.decompress-file)

Decodifique apenas gzip pequeno próprio conhecido em arquivo próprio novo; confira bytes exatos e tamanho limitado.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Escreve arquivo de pacote ou restaurado limitado.

Segurança: Só arquivo pequeno próprio e allowlist exata de membros. Rejeite travessia, caminhos absolutos, links, junctions e destinos ocupados antes de extrair. Limite tamanho e compare bytes independentemente.

- **ubuntu-bash** · `m08.archive-integrity.decompress-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `gzip -dc fresh.gz > restored.txt`
  - Operandos fixos: `-dc fresh.gz > restored.txt`
  - Dependências: `gzip` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.decompress-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `gzip -dc fresh.gz > restored.txt`
  - Operandos fixos: `-dc fresh.gz > restored.txt`
  - Dependências: `gzip` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.decompress-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `gzip -dc fresh.gz > restored.txt`
  - Operandos fixos: `-dc fresh.gz > restored.txt`
  - Dependências: `gzip` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.decompress-file.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.decompress-file.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.decompress-file.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

### Calcular SHA-256 (m08.archive-integrity.compute-sha256)

Calcule SHA-256 de note.txt com bytes exatos abc sem newline; interprete digest, não texto localizado ao redor.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.archive-integrity.compute-sha256.ubuntu-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `sha256sum note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `sha256sum note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A2 resolved=sha256sum version=0.10.0`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-bash** · `m08.archive-integrity.compute-sha256.macos-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `shasum -a 256 note.txt`
  - Operandos fixos: `-a 256 note.txt`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A2 resolved=shasum version=6.02`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-zsh** · `m08.archive-integrity.compute-sha256.macos-zsh` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `shasum -a 256 note.txt`
  - Operandos fixos: `-a 256 note.txt`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A2 resolved=shasum version=6.02`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **windows-cmd** · `m08.archive-integrity.compute-sha256.windows-cmd` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `certutil -hashfile note.txt SHA256`
  - Operandos fixos: `-hashfile note.txt SHA256`
  - Dependências: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `certutil -hashfile note.txt SHA256`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A2 resolved=certutil.exe version=10.0.26100.33822 host-build=10.0.26100.33828 binary-sha256=473ffcad03b90d5bde3efeff81e362a2c28c7214fdebb3b6a43a52307a59f496`
  - observed: `digest-good=0, digest-changed=0, missing=2147942402; observed-sha256,known-bytes,same-size-change,missing-rejected,independent-comparison,source-sentinel-unchanged,cleanup`
  - oracle: `certutil native digest only; independent Python hashlib and fixed expected digest comparison; changed status 0 with digest-rejected; missing status 2147942402; exact state/sentinel/cleanup.`
- **windows-powershell-5.1** · `m08.archive-integrity.compute-sha256.windows-powershell-5.1` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo`
  - observed: `abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 639); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`
- **windows-powershell-7** · `m08.archive-integrity.compute-sha256.windows-powershell-7` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo`
  - observed: `abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 641); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`

### Verificar SHA-256 esperado (m08.archive-integrity.verify-sha256)

Compare digest calculado com SHA-256 esperado independente dos bytes abc exatos; o esperado não vem do próprio alvo.

Detalhes: CMD emite digest para comparação independente, não status de diferença; PowerShell retorna booleano, não exit status.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.archive-integrity.verify-sha256.ubuntu-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `sha256sum -c expected.sha256`
  - Operandos fixos: `-c expected.sha256`
  - Dependências: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `sha256sum -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A2 resolved=sha256sum version=0.10.0`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-bash** · `m08.archive-integrity.verify-sha256.macos-bash` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `shasum -a 256 -c expected.sha256`
  - Operandos fixos: `-a 256 -c expected.sha256`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A2 resolved=shasum version=6.02`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-zsh** · `m08.archive-integrity.verify-sha256.macos-zsh` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `shasum -a 256 -c expected.sha256`
  - Operandos fixos: `-a 256 -c expected.sha256`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A2 resolved=shasum version=6.02`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **windows-cmd** · `m08.archive-integrity.verify-sha256.windows-cmd` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `certutil -hashfile note.txt SHA256`
  - Operandos fixos: `-hashfile note.txt SHA256`
  - Dependências: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `certutil -hashfile note.txt SHA256`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A2 resolved=certutil.exe version=10.0.26100.33822 host-build=10.0.26100.33828 binary-sha256=473ffcad03b90d5bde3efeff81e362a2c28c7214fdebb3b6a43a52307a59f496`
  - observed: `digest-good=0, digest-changed=0, missing=2147942402; observed-sha256,known-bytes,same-size-change,missing-rejected,independent-comparison,source-sentinel-unchanged,cleanup; independent comparison, shared digest calls`
  - oracle: `certutil native digest only; independent Python hashlib and fixed expected digest comparison; changed status 0 with digest-rejected; missing status 2147942402; exact state/sentinel/cleanup.`
- **windows-powershell-5.1** · `m08.archive-integrity.verify-sha256.windows-powershell-5.1` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:Boolean`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo`
  - observed: `abc=True (System.Boolean, status 0, log line 639); abd=False (System.Boolean, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`
- **windows-powershell-7** · `m08.archive-integrity.verify-sha256.windows-powershell-7` · `native-verified`. Exige evidência nativa real exata.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:Boolean`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo`
  - observed: `abc=True (System.Boolean, status 0, log line 641); abd=False (System.Boolean, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`

### Comparar bytes de arquivos (m08.archive-integrity.compare-bytes)

Compare duas fixtures regulares pequenas byte a byte; diferença e falha de leitura são resultados distintos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.archive-integrity.compare-bytes.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cmp note.txt copy.txt`
  - Operandos fixos: `note.txt copy.txt`
  - Dependências: `cmp` · `tool`
  - Entrada: `fixture-path` · Saída: `status`
  - Resultado / erro: Diferencie igualdade, diferença e falha de leitura; confira status específico, não só ausência de texto.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compare-bytes.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cmp note.txt copy.txt`
  - Operandos fixos: `note.txt copy.txt`
  - Dependências: `cmp` · `tool`
  - Entrada: `fixture-path` · Saída: `status`
  - Resultado / erro: Diferencie igualdade, diferença e falha de leitura; confira status específico, não só ausência de texto.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compare-bytes.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cmp note.txt copy.txt`
  - Operandos fixos: `note.txt copy.txt`
  - Dependências: `cmp` · `tool`
  - Entrada: `fixture-path` · Saída: `status`
  - Resultado / erro: Diferencie igualdade, diferença e falha de leitura; confira status específico, não só ausência de texto.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compare-bytes.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `fc /b note.txt copy.txt`
  - Operandos fixos: `/b note.txt copy.txt`
  - Dependências: `fc.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Diferencie igualdade, diferença e falha de leitura; confira status específico, não só ausência de texto.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compare-bytes.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compare-bytes.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../network/README.pt-BR.md) · [Próximo](../scripting-control/README.pt-BR.md)
