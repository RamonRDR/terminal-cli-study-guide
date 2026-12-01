# Contratos preliminares da fundação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.2.0 aceito na Sprint 02; inalterado no candidato Sprint 03. 0.1.0 aceito na Sprint 01. Sem integração ativa.

Snapshot histórico 0.1.0: as sete seções e o parágrafo de verificação seguintes preservam o desenho da Sprint 01D aceito no encerramento. As afirmações em linguagem de planejamento referem-se apenas àquela etapa. As alterações normativas atuais de publicação curricular estão em Evolução do contrato 0.2.0 abaixo; disposições não alteradas continuam aplicáveis.

## 1. Manifesto curricular
Inventário planejado canônico: [manifesto](../../../../curriculum/manifest.json) e [schema](../../../../schemas/curriculum-manifest.schema.json). IDs de módulo M00–M09, IDs estáveis de entrada mNN.slug-semântico, ordens explícitas iniciando em um. IDs independentes dos títulos traduzidos; mudança exige migração revisada. Ordem de entrada é navegação, não afirmação de que toda entrada anterior é obrigatória. Pré-requisitos de módulo são dependências mínimas; os das entradas são IDs anteriores explícitos, podem cruzar módulos e não podem formar ciclos. Títulos e listas de objetivos exigem en, pt-BR e es. Dificuldade e senioridade recomendada são campos independentes. Caminhos planejados são reservados, não documentos existentes; sem placeholders ou aulas na 01D. Schema 0.1.0 aceita apenas status planejado; evolução revisada é necessária antes de materializar aulas.

## 2. Localização
Uma entrada semântica, três caminhos reservados; sem contagem extra por idioma ou shell. Inglês é canônico para IDs estruturais, não substituto do conteúdo traduzido. Preservar sentido e ordem, usar títulos e objetivos localizados e depois conferir arquivos reais antes de marcá-los disponíveis. Caminhos POSIX relativos canônicos. Exigir títulos de módulos não vazios e listas de objetivos com a mesma quantidade nos três idiomas; equivalência semântica e de ordem ainda exige revisão humana. Rejeitar colisões de arquivos planejados e rastreados sem distinguir maiúsculas, conflitos de prefixo entre arquivos e diretórios e componentes com nomes de dispositivos reservados do Windows. Diretórios compartilhados sem conflito permanecem válidos. Sem links privados do Drive públicos.

## 3. Referência de comandos
14 categorias e meta total de 120 operações lógicas; distribuição por categoria é orçamento provisório, não 120 comandos implementados. Registros futuros terão IDs estáveis por intenção e variantes explícitas por shell, sintaxe, parâmetros, efeitos, tipos de saída, erros, segurança e evidência de compatibilidade; sem equivalência por aliases apenas. Catálogo e IDs de operações concretas ficam na Sprint 10.

## 4. Avaliação
Inventário Standard: quizzes 12/12/12, desafios 4/4/4, perguntas técnicas 8/8/8, projetos 3/3/2, simulados 1/1/1 de 30/45/60 minutos. Níveis Junior/Mid-level/Senior. 75 registros de avaliação e oito projetos, distintos das oito entradas de navegação de avaliação. Objetivos de projetos exigem dados descartáveis e depois instruções, validação e rubricas; Local Application Runner inclui alternativa independente de Python e evidência para a trilha Junior Python Backend. Bancos, tarefas e rubricas são entregas futuras.

## 5. Compatibilidade
Registrar SO, executável resolvido, versão do shell, comando fixo exato e resultado nos smoke tests. CMD usa build do Windows. Nome do runner ou prova de versão não certifica toda sintaxe, Git Bash, WSL ou emuladores. Variantes não testadas permanecem não verificadas. Exemplos reais exigem evidência específica; preservar diferenças GNU/BSD e texto/objetos.

## 6. Limites de execução
Prática local em ambientes descartáveis com dados fictícios, sem elevação obrigatória, credenciais reais, serviço pago, execução arbitrária no servidor, simulador web, correção ou entrevista por IA. Python/Git não são dependências obrigatórias do aluno. Validadores de bootstrap usam biblioteca padrão Python para mantenedores. Apenas comandos fixos nos smoke tests. Avaliador do schema curricular implementa somente o subconjunto de palavras-chave documentado, não um motor JSON Schema completo. Preflight pressupõe checkout confiável e isolado; sem varredura exaustiva de segredos ou certificação de segurança.

## 7. Integração Learning Hub
Consumidor confiável independente, contrato versionado e pin/lock exato aprovado; usar staging e rejeitar IDs inválidos, chaves JSON duplicadas, caminhos inseguros, symlinks/submódulos, conteúdo ausente/extra/alterado, versões incompatíveis e referências quebradas. Não executar código do snapshot. Manter último pin aceito e testar rollback. Schema final, consumidor, lock de hashes e ativação ficam na Sprint 14 ou depois; sem alteração de registry, outro guia, site ou release aqui.

## Verificação
Executar os três jobs existentes com etapa de validação curricular e todos os testes. Fixtures negativas são mutações sintéticas, não currículo publicado. Review no HEAD exato, auditoria separada, autorização explícita de squash, verificação pós-merge. Sem encerramento automático antes das evidências.

## Evolução do contrato 0.2.0

Snapshot histórico de publicação Sprint 02; substituído apenas nas contagens de publicação pelo candidato Sprint 03 abaixo.

Contrato 0.2.0 (candidato Sprint 02): status do guia planned para zero entradas publicadas, in-progress para publicação parcial, published para todas; status das entradas planned ou published. Published exige arquivos UTF-8 exatos, rastreados, regulares e não vazios nos três idiomas; aulas exigem seções localizadas ordenadas, objetivos correspondentes e navegação. Caminhos planned permanecem ausentes, inclusive colisões sem distinção de maiúsculas. Pré-requisitos das entradas publicadas devem estar publicados. IDs, caminhos, dependências e inventário Standard preservados. Published significa disponibilidade no repositório, não release. Apenas M00 materializado aqui. Paridade semântica e correção de exemplos exigem revisão.

Markdown didático controlado: título seguido de linha vazia, linha independente de links simples de idioma na ordem en/pt-BR/es e linha vazia. Seguem dez títulos de seções localizadas isolados. Objetivos são linhas de texto simples visível que correspondem exatamente à ordem dos objetivos do manifesto. A seção final de navegação contém uma linha independente de links simples: guia, aula anterior publicada se houver, próxima aula publicada se houver. Rótulos com texto legível; caminhos relativos exatos, separador ` · `, sem invólucros HTML ou Markdown. Cada seção exige prosa visível significativa (rótulos dos links de pré-requisitos/navegação contam); código inline ou em bloco é complementar e não substitui prosa, objetivos, títulos ou navegação. Blocos de crases/til em nível superior com linha vazia antes da abertura são permitidos; HTML bruto/comentários, blocos indentados, citações, definições de referência e escapes com barra invertida fora de código estão fora do modelo. Não é um renderizador Markdown geral. Testes fixos de shell nunca executam Markdown.

Linhas físicas usam apenas LF ou CRLF; CR isolado, outros separadores de controle (incluindo NEL, U+2028/U+2029) e caracteres de controle C0/C1 diferentes de TAB e LF após a normalização de CRLF são rejeitados em toda a aula, inclusive nos blocos de código. UTF-8 é lido sem conversão automática de quebras de linha. Para verificar texto legível, referências HTML terminadas em ponto e vírgula são decodificadas uma vez como texto; espaços, caracteres de largura zero, preenchimentos Hangul invisíveis, marcadores vazios de lista/tarefa e destinos de imagens/links não satisfazem sozinhos a exigência de prosa. Letras ou números legíveis no texto visível ou nos rótulos de links contam; prosa multilíngue legítima, texto numérico, listas preenchidas e código complementar continuam permitidos. É uma verificação estrutural, não uma avaliação de qualidade semântica ou um parser Markdown completo.

Sprint 01 e 01D encerradas, 24/24 aceitos. Três runners aprovados, 22 testes e 16 fixtures cada, seis smoke tests fixos, zero erros. FMA-01–04 e CR-01 encerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

## Encerramento Sprint 02 / candidato Sprint 03

Sprint 02 encerrada, 24/24 aceitos. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprovada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Três runners pós-merge aprovados, 108 execuções de testes unitários, 54 fixtures negativas, 1440 mutações FMA-05, 468 subcasos negativos e 54 positivos FMA-07, seis smoke tests de shell e 17 casos fixos M00. Contagens de subcasos derivadas do código e métodos agregados aprovados. FMA-01–07 e CR-01–02 encerrados. [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Candidato Sprint 03: M00 e M01 materializados (16 entradas, 48 arquivos de aulas), 72 entradas planejadas. Contrato 0.2.0 aceito na Sprint 02 permanece normativo; sem mudar versão. Gates e encerramento Sprint 03 pendentes.
