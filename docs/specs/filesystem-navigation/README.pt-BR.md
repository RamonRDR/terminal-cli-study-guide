# Sprint 03 · Sistema de arquivos e navegação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Baseline: Sprint 02 encerrada, 24/24 aceitos. Main e tree exatas abaixo. Escopo: oito IDs M01 existentes, 24 novos arquivos trilíngues, 16 entradas publicadas / 72 planejadas, sem alteração de contrato/schema ou inventário Standard; os 24 blobs M00 permanecem idênticos. Preserve navegação dentro de cada módulo; primeiro pré-requisito M01 aponta ao laboratório seguro M00 e guias indexam ambos os módulos. Sem release ou integração.

Main: `0c65587cac83dfffc755c9b7772760420d4a097e` · Tree: `31f7140fb766b595685694fcaa4405ad3cadffb7` · [Sprint 02 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

03A especificação e baseline; 03B conteúdo educacional; 03C validação e regressões; 03D PR, logs reais dos três runners, Codex no HEAD exato e auditoria independente; 03E squash explícito, validação pós-merge e encerramento. Critérios permanecem desmarcados até evidência e aceite.

Casos fixos M01: caminhos, navegação, listagem, criação, cópia/movimentação, exclusão, busca, metadados, um caso por shell obrigatório (Linux Bash; Windows CMD, Windows PowerShell 5.1, PowerShell 7; macOS Bash/Zsh). Cada caso usa laboratório temporário novo e nomes fictícios literais fixos; confira arquivos/diretórios regulares e ausência de links/junções antes dos comandos; sem executar Markdown arbitrário, excluir com curingas, elevar ou acessar caminhos externos. Verifique efeitos reais incluindo original, cópia renomeada, sentinela de exclusão, pertencimento da busca e metadados; teste opcional de inspeção de link somente POSIX cria link relativo dentro do fixture temporário. Listagem de nome com ponto no Windows não testa atributo Oculto. Exemplos interativos de exclusão não são executados como testes interativos; exclusão fixa de arquivo exato fica confinada aos fixtures gerados. Registre SO, executável, versão/build, comando, código de retorno e resultados verificados. Outros exemplos, Git Bash, WSL, emuladores, criação de links Windows e paridade integral de opções GNU/BSD permanecem não verificados.

Escopo da correção FMA-08/FMA-09: evidências de metadados devem validar nome/caminho exato, tamanho em bytes e modo de arquivo regular ou atributos Windows (expansões FOR do CMD, propriedades PowerShell, formatos GNU/BSD stat). A evidência de link POSIX deve usar stat GNU/BSD sem seguir o link para conferir a entrada exata e o modo simbólico, e uma execução readlink -n separada para conferir os bytes exatos do alvo relativo sem delimitador; snapshot lstat/os.readlink confere o alvo literal de forma independente sem normalização de Path. Rejeite registros extras, sufixos enganosos e mudanças de espaços. Capture a saída de metadados em bytes. Para registros delimitados de stat/CMD/PowerShell, decodifique ASCII fixo sem tradução universal de quebras de linha e remova exatamente um LF POSIX ou CRLF/LF Windows para saídas não vazias. O alvo separado de readlink -n é comparado byte a byte, sem decodificar ou remover caracteres; o comportamento padrão de quebra de linha GNU/BSD difere. Rejeite terminadores ausentes, CR/LF remanescentes e registros não ASCII; saída vazia é permitida no comando fixo de criação de link. Modos BSD ficam limitados a 16 bits. As regressões incluem subprocessos reais que escrevem bytes nos três sistemas e alvos reais de links POSIX contendo CR/LF e sufixos enganosos. Metadados Windows aceitam somente os formatos normal/archive do arquivo novo fixo (atributos CMD de 11 posições, PowerShell 32 ou 128 isolados), não atributos arbitrários ou reservados. O fixture fixo de exclusão rejeita classificação inesperada de diretório, link simbólico, junção ou reparse point antes de qualquer comando; regressões preservam sentinelas fictícias internas/externas, usando links simbólicos temporários reais quando suportados e classificação simulada explícita caso contrário. Classificações de junction e reparse genérico Windows são simuladas, não criação real de links Windows. A aula de exclusão inclui verificações de leitura dos tipos de pais/alvo e risco de alvo diretório no CMD. Prévias e confirmações interativas são didáticas, não certificadas pelo CI; fixtures novos confiáveis não constituem sandbox contra concorrência adversarial.

## Critérios de aceite

- [ ] AC-03.01 · Encerramento oficial Sprint 02 e baseline exata
- [ ] AC-03.02 · Governança preservada
- [ ] AC-03.03 · Especificação trilíngue
- [ ] AC-03.04 · Exatamente oito aulas canônicas M01
- [ ] AC-03.05 · 24 novos documentos localizados
- [ ] AC-03.06 · 24 blobs de aulas M00 preservados
- [ ] AC-03.07 · Paridade estrutural e semântica
- [ ] AC-03.08 · Objetivos, IDs e dependências canônicos preservados
- [ ] AC-03.09 · 264 caminhos canônicos preservados
- [ ] AC-03.10 · Inventário Standard inalterado
- [ ] AC-03.11 · Contrato 0.2.0 inalterado
- [ ] AC-03.12 · 16 entradas publicadas e 72 planejadas
- [ ] AC-03.13 · Caminhos relativos e absolutos
- [ ] AC-03.14 · Navegação em diretórios
- [ ] AC-03.15 · Listagem e entradas ocultas
- [ ] AC-03.16 · Criação descartável de arquivos e diretórios
- [ ] AC-03.17 · Cópia, movimentação e renomeação com verificação
- [ ] AC-03.18 · Exclusão segura de alvo exato
- [ ] AC-03.19 · Busca de arquivos e diferenças de globbing
- [ ] AC-03.20 · Metadados e links
- [ ] AC-03.21 · Preservar regressões e CI real nos três sistemas
- [ ] AC-03.22 · Codex no HEAD exato e auditoria independente
- [ ] AC-03.23 · Somente squash explicitamente autorizado
- [ ] AC-03.24 · Validação pós-merge e encerramento oficial
