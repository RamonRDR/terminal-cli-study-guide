# Arquivos compactados e integridade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de compactação e verificação de integridade

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Utilitário de backup e restauração](../../projects/backup-restore-utility/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Criar arquivo compactado (m08.archive-integrity.create-archive)

Crie arquivo compactado da árvore demo pequena comum sem links em caminho ausente; TAR e ZIP são formatos distintos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Escreve arquivo compactado ou restaurado limitado.

Segurança: Só arquivo pequeno próprio e allowlist exata de membros. Rejeite travessia, caminhos absolutos, links, junctions e destinos ocupados antes de extrair. Limite tamanho e compare bytes independentemente.

- **ubuntu-bash** · `m08.archive-integrity.create-archive.ubuntu-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.create-archive.macos-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.create-archive.macos-zsh` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.create-archive.windows-cmd` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar.exe -cf demo.tar demo`
  - Operandos fixos: `-cf demo.tar demo`
  - Dependências: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.create-archive.windows-powershell-5.1` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `Compress-Archive -Path demo -DestinationPath demo.zip`
  - Operandos fixos: `-Path demo -DestinationPath demo.zip`
  - Dependências: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.create-archive.windows-powershell-7` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `Compress-Archive -Path demo -DestinationPath demo.zip`
  - Operandos fixos: `-Path demo -DestinationPath demo.zip`
  - Dependências: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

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
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD.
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

Efeito: Escreve arquivo compactado ou restaurado limitado.

Segurança: Só arquivo pequeno próprio e allowlist exata de membros. Rejeite travessia, caminhos absolutos, links, junctions e destinos ocupados antes de extrair. Limite tamanho e compare bytes independentemente.

- **ubuntu-bash** · `m08.archive-integrity.extract-archive.ubuntu-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.extract-archive.macos-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.extract-archive.macos-zsh` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.extract-archive.windows-cmd` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `tar.exe -xf demo.tar -C fresh`
  - Operandos fixos: `-xf demo.tar -C fresh`
  - Dependências: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.extract-archive.windows-powershell-5.1` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh`
  - Operandos fixos: `-LiteralPath demo.zip -DestinationPath fresh`
  - Dependências: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.extract-archive.windows-powershell-7` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh`
  - Operandos fixos: `-LiteralPath demo.zip -DestinationPath fresh`
  - Dependências: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

### Compactar arquivo individual (m08.archive-integrity.compress-file)

Comprima um arquivo regular próprio sem remover a origem; formato gzip, não arquivo de diretório.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Escreve arquivo compactado ou restaurado limitado.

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

Efeito: Escreve arquivo compactado ou restaurado limitado.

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

- **ubuntu-bash** · `m08.archive-integrity.compute-sha256.ubuntu-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `sha256sum note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compute-sha256.macos-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `shasum -a 256 note.txt`
  - Operandos fixos: `-a 256 note.txt`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compute-sha256.macos-zsh` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `shasum -a 256 note.txt`
  - Operandos fixos: `-a 256 note.txt`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compute-sha256.windows-cmd` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `certutil -hashfile note.txt SHA256`
  - Operandos fixos: `-hashfile note.txt SHA256`
  - Dependências: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compute-sha256.windows-powershell-5.1` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compute-sha256.windows-powershell-7` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

### Verificar SHA-256 esperado (m08.archive-integrity.verify-sha256)

Compare digest calculado com SHA-256 esperado independente dos bytes abc exatos; o esperado não vem do próprio alvo.

Detalhes: CMD emite digest para comparação independente, não status de diferença; PowerShell retorna booleano, não exit status.

Fixture: note.txt bytes ASCII abc exatos (sem newline); copy.txt idêntico ou alterado independentemente; demo/ arquivos comuns visíveis. expected.sha256: digest fixo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dois espaços, note.txt e LF. Saídas ausentes; fresh de extração pré-criado vazio e verificado.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.archive-integrity.verify-sha256.ubuntu-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `sha256sum -c expected.sha256`
  - Operandos fixos: `-c expected.sha256`
  - Dependências: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.verify-sha256.macos-bash` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `shasum -a 256 -c expected.sha256`
  - Operandos fixos: `-a 256 -c expected.sha256`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.verify-sha256.macos-zsh` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `shasum -a 256 -c expected.sha256`
  - Operandos fixos: `-a 256 -c expected.sha256`
  - Dependências: `shasum` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.verify-sha256.windows-cmd` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `certutil -hashfile note.txt SHA256`
  - Operandos fixos: `-hashfile note.txt SHA256`
  - Dependências: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `text:digest`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.verify-sha256.windows-powershell-5.1` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:Boolean`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.verify-sha256.windows-powershell-7` · `planned-native`. Cobertura complementar obrigatória A1/A2 planejada; ainda sem crédito nativo.
  - Invocação fixa: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fixos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependências: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Saída: `object:Boolean`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m07.backup-restore-utility` · `lookup-only`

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
