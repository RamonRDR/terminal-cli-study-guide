# Contrato de integração

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md) · [Especificação](README.pt-BR.md) · [Handoff](handoff.pt-BR.md)

## Identidade e responsabilidades

O guia MIT independente é canônico. Manifesto Standard 0.2.0; catálogos de comandos, avaliações, entrevistas e simulados 1.0.0. Dez módulos, 88 entradas publicadas (58 aulas, oito projetos, 14 categorias de referência e oito entradas de navegação de avaliações), 264 caminhos localizados, zero planejadas. Os 75 registros de avaliações são 36 quizzes, 12 desafios, 24 questões técnicas e três simulados; oito projetos separados. Comandos: 120 intenções, 14 categorias, seis ambientes. Não contar traduções, variantes ou navegação em duplicidade.

Preservar IDs nativos, ordem base 1, pré-requisitos anteriores, mapas de locale (en, pt-BR, es), dificuldade e recommendedSeniority independentes. Namespace por guideId/tipo/ID estável. Derivar anterior/próximo da ordem do manifesto (null nos extremos); manter sourceIds, entryId, parentEntryId, IDs de rodada, categoryId, intentId e variantId; sem associações inferidas. Distribuições junior/mid-level/senior: quizzes 12/12/12, desafios 4/4/4, questões 8/8/8, projetos 3/3/2, simulados 1/1/1 (30/45/60 minutos).

Semântica de quiz: ID de opção, booleano ou string aceita de tipo exato; sem coerção, trim ou execução. Rubrica manual e veto crítico dos desafios preservados; entrevistas C/J/V/S 0–8 e simulados 0–24. Respostas públicas e feedback humano, sem certificação, promessa de respostas ocultas ou agregação de proficiência. Desafios local_only; entrevistas/simulados local_only/manual/documentary, verified=false/nativeCredit=false. Preservar status de comandos e classificações do evidence-map; CI fixo não é crédito do aluno.

## Fronteira de confiança offline

Lock 1.0.0 externo, JSON UTF-8 estrito, versões exatas e onze blobs integrais; revision/tree SHA-1 minúsculo integral. Usar lock e checkout de tooling aprovados independentemente, banco Git local confiável e binário Git resolvido. Autoconsistência não é aprovação; identidade de objeto não verifica assinatura. Consumidor lê objetos brutos, verifica hashes/tipos/tamanhos e bytes exatos dos schemas, inventário integral do staging, projeções exatas e referências locais sem executar código do snapshot ou Markdown. Sem checkout, replacement, rede, filtros, hooks ou imports do snapshot.

Limites: 1024 arquivos e 1024 diretórios, 2 MiB/blob, 16 MiB de conteúdo expandido, 16 MiB de metadados de trees, lock 32 KiB, 32 níveis, 240 caracteres ASCII no caminho, 60 segundos/operação Git, 240 segundos totais (checagens cooperativas entre operações limitadas; cleanup pode acrescentar tempo). Batch-check de tamanhos antes da leitura em lote limitada; lotes de trees por nível e blobs deduplicados evitam centenas de processos. Rejeitar aliases, symlinks, submódulos, outros modos, nomes reservados e colisões case/prefixo. Staging privado descartável de escritor único; inventário bruto antes/depois e staging exatos. Cleanup via TemporaryDirectory, falhas retornam não zero. Não é sandbox de concorrência hostil; atime e caches runtime excluídos.

Registry atualmente suporta apenas python/git; terminal-cli é proposta de adaptador futuro, não enum publicado. Preservar pins/ordem e mapear reference-category e challenge explicitamente. Registry/site futuros respondem por ativação, sanitização/renderização, fallback acessível e progresso por ID/revisão; sem chamadas GitHub por visitante ou shell servidor. Sem release, CTA, ativação de trilha, runtime, grader, simulador ou crédito nativo novo.

## Referências offline suportadas e diagnósticos

O consumidor verifica links/imagens Markdown inline (título opcional entre aspas ou parênteses), referências definidas completas/colapsadas/curtas, HTML estático a href e img src, âncoras HTML explícitas id/name e IDs de títulos ATX/Setext na gramática limitada do guia. Código cercado/indentado, código inline e comentários são inertes. Caminhos e fragmentos locais resolvem pelo inventário exato sensível a maiúsculas e âncoras de títulos/explícitas; referências externas http/https/mailto não são buscadas. Formas ativas não suportadas detectadas pela gramática falham fechadas. Não é parser CommonMark/GFM/HTML completo, sanitizador ou renderizador; sintaxe mais rica exige extensão revisada antes do uso. CLI HOLD emite apenas categorias fixas limitadas, nunca exceções arbitrárias, caminhos privados, argv ou streams de processos.
