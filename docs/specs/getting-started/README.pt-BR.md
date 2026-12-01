# Sprint 02 · Getting Started & Fundamentals

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: oito aulas M00, 24 documentos Markdown, contrato 0.2.0, sem alterar IDs estáveis, pré-requisitos, inventário Standard ou os 264 caminhos reservados. Inglês é canônico; PT-BR e ES têm os mesmos objetivos e sequência. Cada aula contém objetivo, pré-requisitos, conceitos, exemplos, resultados esperados, erros comuns, segurança, atividade guiada, resumo e navegação. O guia fica in-progress enquanto parte das entradas está publicada; entradas são planned ou published. Published exige arquivos localizados exatos, rastreados, regulares, não vazios, títulos e navegação; caminhos planned permanecem ausentes. Não executar conteúdo Markdown. Somente testes fixos isolados, com evidência real de shell e SO; Git Bash, WSL e emuladores não verificados sem teste específico. Sem Python/Git obrigatório ou infraestrutura paga. Sem release, catálogo, bancos de avaliação ou integração.

Sequência: especificação → testes de regressão → evolução do contrato → conteúdo → verificações fixas de compatibilidade → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate aceito sem evidência.

Markdown didático controlado: título seguido de linha vazia, linha independente de links simples de idioma na ordem en/pt-BR/es e linha vazia. Seguem dez títulos de seções localizadas isolados. Objetivos são linhas de texto simples visível que correspondem exatamente à ordem dos objetivos do manifesto. A seção final de navegação contém uma linha independente de links simples: guia, aula anterior publicada se houver, próxima aula publicada se houver. Rótulos com texto legível; caminhos relativos exatos, separador ` · `, sem invólucros HTML ou Markdown. Cada seção exige prosa visível significativa (rótulos dos links de pré-requisitos/navegação contam); código inline ou em bloco é complementar e não substitui prosa, objetivos, títulos ou navegação. Blocos de crases/til em nível superior com linha vazia antes da abertura são permitidos; HTML bruto/comentários, blocos indentados, citações, definições de referência e escapes com barra invertida fora de código estão fora do modelo. Não é um renderizador Markdown geral. Testes fixos de shell nunca executam Markdown.

Linhas físicas usam apenas LF ou CRLF; CR isolado, outros separadores de controle (incluindo NEL, U+2028/U+2029) e caracteres de controle C0/C1 diferentes de TAB e LF após a normalização de CRLF são rejeitados em toda a aula, inclusive nos blocos de código. UTF-8 é lido sem conversão automática de quebras de linha. Para verificar texto legível, referências HTML terminadas em ponto e vírgula são decodificadas uma vez como texto; espaços, caracteres de largura zero, preenchimentos Hangul invisíveis, marcadores vazios de lista/tarefa e destinos de imagens/links não satisfazem sozinhos a exigência de prosa. Letras ou números legíveis no texto visível ou nos rótulos de links contam; prosa multilíngue legítima, texto numérico, listas preenchidas e código complementar continuam permitidos. É uma verificação estrutural, não uma avaliação de qualidade semântica ou um parser Markdown completo.

## Critérios de aceite

- [ ] AC-02.01 · Baseline e evidência de encerramento
- [ ] AC-02.02 · Governança preservada
- [ ] AC-02.03 · Reconciliar registros da Sprint 01
- [ ] AC-02.04 · Especificação trilíngue
- [ ] AC-02.05 · Estrutura reutilizável de aulas
- [ ] AC-02.06 · Exatamente oito aulas M00
- [ ] AC-02.07 · 24 arquivos localizados
- [ ] AC-02.08 · Paridade estrutural e semântica
- [ ] AC-02.09 · 88 IDs, caminhos e dependências preservados
- [ ] AC-02.10 · Contrato 0.2.0
- [ ] AC-02.11 · Arquivos publicados validados
- [ ] AC-02.12 · 80 entradas permanecem planejadas
- [ ] AC-02.13 · Diferenciar SO, CLI, shell, console e emulador
- [ ] AC-02.14 · Diferenças entre shells
- [ ] AC-02.15 · Prática descartável e privilégio mínimo
- [ ] AC-02.16 · Evidências reais de compatibilidade e limites
- [ ] AC-02.17 · Navegação sequencial e de idiomas
- [ ] AC-02.18 · Preservação das regressões da fundação
- [ ] AC-02.19 · Testes negativos de publicação e contrato
- [ ] AC-02.20 · Três runners e logs reais
- [ ] AC-02.21 · Codex no HEAD exato
- [ ] AC-02.22 · Auditoria independente registrada
- [ ] AC-02.23 · Somente squash autorizado
- [ ] AC-02.24 · Encerramento pós-merge

## Encerramento oficial

Sprint 02 encerrada, 24/24 aceitos. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprovada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Três runners pós-merge aprovados, 108 execuções de testes unitários, 54 fixtures negativas, 1440 mutações FMA-05, 468 subcasos negativos e 54 positivos FMA-07, seis smoke tests de shell e 17 casos fixos M00. Contagens de subcasos derivadas do código e métodos agregados aprovados. FMA-01–07 e CR-01–02 encerrados. [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).
