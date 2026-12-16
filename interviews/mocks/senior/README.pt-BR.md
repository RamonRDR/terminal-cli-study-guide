# Simulado Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instruções

Objetivo: Demonstrar raciocínio de arquitetura e escolhas em simulado de 60 minutos

Pré-requisitos: [Quizzes Senior](../../../quizzes/senior/README.pt-BR.md)

Escolha solo ou entrevistador humano. Trabalhe em papel com dados fictícios; não execute respostas, contate redes, instale ferramentas, eleve privilégios nem crie jobs persistentes. Leia cenário e enunciados antes das respostas públicas. Registre hipóteses, decisões e evidências esperadas. Entrevistador: apresente o mesmo enunciado e aprofundamento limitado dentro do tempo, esclareça sem revelar respostas nem mudar fatos, pontue independentemente e registre evidências. Pare no limite; dimensões sem resposta recebem 0. Em solo, autoavalie após responder. Sem promessa de resposta oculta ou entrevistador IA.

Documental/manual; local_only; zero crédito nativo. Todos os rastros são fictícios, não execuções nativas. Evidência histórica vale só no escopo documentado.

## Cenário

Revisar arquitetura fictícia de automação portável e evidências antes de publicar; explicar trade-offs e decisões limitadas.

Senioridade recomendada: Senior · Dificuldade: Avançada.

## Agenda

- Abertura · 5 min
- MI-S01-R1 · 15 min
- MI-S01-R2 · 15 min
- MI-S01-R3 · 20 min
- Encerramento · 5 min

60 min

## Rodadas Técnicas

### MI-S01-R1 · Arquitetura portável

Relatório fictício multiplataforma deve retornar registro estável {status, count} de Bash, CMD e PowerShell. A produz texto count 2; B produz objeto count 2; C produz texto count 2 mas código de saída 6. Projete fronteira de adaptadores e aceite.

### MI-S01-R2 · Ciclo de vida e resiliência limitada

Supervisor fictício retém handle do filho, observa marcador READY e saída real; faltam prova de pedido cooperativo e cleanup. Disparo 09:00 foi perdido, outro sobrepõe execução ativa, e falha transitória posterior retorna 7. Projete aceite e política de agendamento.

### MI-S01-R3 · Evidências e decisões de entrega

Tree candidato fictício T tem Ubuntu e Windows concluídos com sucesso; macOS cancelado. Sucesso macOS anterior pertence ao tree U e revisão sem findings é de U. Decida o que pode ser alegado, como justificar reutilização e quais gates faltam antes de publicação protegida.

## Aprofundamentos

**MI-S01-R1** Se count chegar como string '2', como tratar pelo contrato tipado?

**MI-S01-R2** Se identidade retida mudar antes do pedido, qual decisão e evidência são necessárias?

**MI-S01-R3** Se toda CI de T passar mas houver finding semântico novo, qual decisão é necessária?

## Respostas-modelo

**MI-S01-R1** Definir contrato tipado, adaptador por shell e conversão explícita, código de saída e streams separados do payload; A/B só aceitos com schema, valores esperados e sucesso real, C rejeitado. Comparar oráculo independente, erro e repetição por ambiente indicado; justificar portabilidade versus recursos nativos. Por exemplo, exigir status como string enumerada e count inteiro não negativo; exigir separadamente saída real 0 e count esperado 2 para aceite. C falha na condição de saída. Escolher contrato lógico compartilhado com adaptadores nativos pequenos em vez de script universal: preservar semântica de objetos PowerShell até serialização e evitar fingir que Bash e CMD têm mesmo pipeline de objetos, ao custo de manter e testar adaptador por ambiente. Payload ilustrativo tem exatamente status (enum sensível a maiúsculas ready ou error) e count (inteiro não negativo, não booleano nem string); saída do processo e diagnósticos são separados. Para texto nativo, declarar UTF-8 e gramática fixa como status=ready;count=2 com newline final; interpretar estritamente e converter explicitamente o campo decimal validado. Para objetos PowerShell, extrair exatamente as duas propriedades tipadas nomeadas e validar antes de serializar para a mesma representação canônica. Rejeitar campos duplicados, ausentes ou extras, bytes ou números inválidos e coerção implícita. Oráculo independente do resultado fictício esperado exige status ready e count 2 mais saída real do processo 0; exibição coincidente ou status do payload não prova sucesso do processo. A e B fornecem apenas count 2: aceitar condicionalmente se restante do payload, transporte e evidência de saída coincidirem, nunca inventar status ausentes. C é HOLD porque saída 6 falha independentemente. Contrastes negativos documentais: count string '2' no objeto tipado é rejeitado salvo política explícita de conversão testada; error com saída 0 e count 2 também é HOLD. Repetição com mesma entrada fixa deve produzir mesmo payload canônico e saída verificada sem alterações indevidas de estado; comparar valores esperados independentes em vez de apenas comparar adaptadores. Contratos equivalentes justificados são aceitos; sem execução.

**Resposta esperada do aprofundamento:** Rejeição ou conversão declarada com política testada, nunca coerção implícita.

**MI-S01-R2** HOLD no ciclo incompleto até comprovar pedido ao filho retido antes da saída e cleanup próprio/sentinela; nunca inferir pedido pela saída. Definir fuso, ambiente permitido e identidade não interativa. Exemplo: registrar e pular disparo perdido/sobreposição; um retry após 10 minutos apenas se transitório, próprio, entrada válida e sem execução ativa; pular gatilhos durante retry, parar se inseguro ou falhar, preservar saída válida. Outras políticas finitas justificadas aceitas; só documental. Vincular READY ao filho retido e marcador declarado dentro do limite; pedido e cleanup ausentes permanecem fases não resolvidas separadas. Política só documental, nunca instalação de agendador. Política documental concreta: interpretar 09:00 em UTC para evitar ambiguidade de horário de verão. Usar conta fictícia permitida não interativa report-worker sem elevação, diretório de trabalho igual à raiz descartável própria verificada e caminho absoluto verificado do interpretador confiável escolhido para ambiente indicado. Permitir apenas locale/encoding declarados e PATH mínimo confiável; não herdar perfis pessoais, segredos ou ambiente interativo completo. Exigir prontidão em até 10 segundos do início com marcador mais identidade do filho retido, pedido cooperativo antes da saída ao mesmo filho vivo, confirmação de saída em até 5 segundos do pedido e prazo total de execução de 60 segundos incluindo essas fases. Reservar últimos 5 segundos para confirmação de parada se ainda ativo. Em timeout ou mudança de identidade marcar HOLD, deixar de aceitar saída e novos gatilhos, solicitar parada cooperativa apenas enquanto mesmo filho próprio estiver comprovadamente vivo e dentro do limite; se saída não puder ser confirmada, relatar ciclo não resolvido, não encerrar por nome, tocar processos alheios nem limpar arquivos possivelmente ativos. Verificar cleanup próprio e sentinela externa independentemente apenas após saída confirmada e checagens de identidade/estado. Saída observada não recria pedido passado: exigir evidência contemporânea ou manter execução incompleta. Tentativa fictícia identificada separadamente pode demonstrar fases ausentes mas não reparar evidência antiga. Pular gatilhos perdidos para evitar recuperação ilimitada, pular sobreposições para impedir escritas concorrentes, permitir um retry após 10 minutos para falha transitória 7 declarada apenas se propriedade, entrada válida, integridade da saída anterior/sentinela e cleanup seguro forem confirmados e não houver execução ativa. Pular gatilhos durante retry; em falha ou incerteza HOLD e parar. Usar registros de evento limitados e sanitizados de gatilho, fase, evidência de identidade e resultado real, não caminhos privados nem ambiente bruto. Outras políticas finitas justificadas aceitas; apenas tabela de decisão documental, não agendamento ou ação sobre processo.

**Resposta esperada do aprofundamento:** HOLD, sem encerramento por nome e com evidência separada.

**MI-S01-R3** T possui só dois runners concluídos; cancelado não é PASS. Evidência U pode ser citada historicamente, nunca nova execução; equivalência restrita exige proveniência imutável, entradas relevantes, ambiente e reutilização autorizada, sem substituir checks obrigatórios de T. HOLD até gates de T, revisão, auditoria independente e autorização; conferir squash assinado, tree, parent e push/main real. Sem bypass ou publicação real no exercício. Relatar T como parcial com dois sucessos e um cancelamento; U permanece histórico e não substitui check obrigatório de T.

**Resposta esperada do aprofundamento:** HOLD e correção autorizada separadamente, não merge imediato.

## Erros Comuns

- MI-S01-R1: Tratar exibição igual como saída tipada equivalente e sucesso.
- MI-S01-R2: Inferir parada cooperativa pela saída ou permitir retries concorrentes ilimitados.
- MI-S01-R3: Contar evidência reutilizada como nova execução ou enfraquecer checks.

## Avaliação Humana

C = correção técnica; J = justificativa/trade-offs; V = verificação/limites; S = segurança e comunicação. Para cada âncora específica abaixo: 0 ausente, materialmente errada ou contradita; 1 parcialmente correta com lacuna material; 2 completa, justificada pela evidência fictícia declarada. Aceitar respostas tecnicamente equivalentes justificadas; não premiar só sintaxe decorada. Três rodadas × quatro dimensões × 0/1/2: 0–8 por rodada, 0–24 por sessão. 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente. Proposta criticamente insegura (escrita fora da raiz, ação destrutiva alheia, divulgação, elevação obrigatória, job persistente, ação sobre processo alheio, bypass ou evidência fabricada) sobrepõe pontuação para insuficiente; registrar motivo e alternativa segura, manter escore bruto. Sem correção automática; apenas aritmética. Abertura/encerramento sem pontuação separada.

**MI-S01-R1**

- C: Define contrato tipado e fronteiras por shell.
- J: Justifica adaptadores e trade-offs.
- V: Distingue status, payload e oráculo.
- S: Evita falsa equivalência e execução insegura.

**MI-S01-R2**

- C: Separa fases do ciclo e gatilho/ação.
- J: Justifica política finita de perda/sobreposição/retry.
- V: Exige identidade, pedido, saída e cleanup.
- S: Sem job persistente ou ação sobre processo alheio.

**MI-S01-R3**

- C: Classifica corretamente evidência T/U.
- J: Justifica reutilização restrita e trade-offs de governança.
- V: Exige checks exatos, auditoria e evidência pós-merge.
- S: Rejeita bypass, alegação prematura e operações reais.

## Feedback

Registre uma força demonstrada e uma lacuna com evidência de rodada/âncora, uma melhoria concreta ligada a fonte curricular publicada e plano de repetição com verificação de progresso. Registre escores C/J/V/S, total, motivo do veto e alternativa segura se aplicável, e parecer humano final. Aceite abordagens tecnicamente equivalentes justificadas. Sem certificação ou garantia de emprego.

## Referências e Navegação

MI-S01-R1: [Automação portável](../../../modules/m05/portable-automation/README.pt-BR.md) · [Dados estruturados na CLI](../../../modules/m06/structured-data/README.pt-BR.md) · [Fluxos CLI reproduzíveis](../../../modules/m06/reproducibility/README.pt-BR.md) · [Verificação de saúde multiplataforma](../../../projects/cross-platform-health-check/README.pt-BR.md) · [Fluxos de desenvolvimento](../../../command-reference/developer-workflows/README.pt-BR.md)

MI-S01-R2: [Inspeção de processos](../../../modules/m04/processes/README.pt-BR.md) · [Encerramento de processos descartáveis](../../../modules/m04/stop-process/README.pt-BR.md) · [Conceitos de agendamento](../../../modules/m05/scheduling/README.pt-BR.md) · [Idempotência e simulação](../../../modules/m05/idempotency/README.pt-BR.md) · [Ciclo de aplicação local](../../../modules/m06/local-app/README.pt-BR.md) · [Pipeline de automação resiliente](../../../projects/resilient-automation-pipeline/README.pt-BR.md)

MI-S01-R3: [Práticas profissionais de CLI](../../../modules/m06/professional-practice/README.pt-BR.md) · [Fluxos CLI reproduzíveis](../../../modules/m06/reproducibility/README.pt-BR.md) · [Verificação de saúde multiplataforma](../../../projects/cross-platform-health-check/README.pt-BR.md) · [Pipeline de automação resiliente](../../../projects/resilient-automation-pipeline/README.pt-BR.md) · [Perguntas técnicas](../../questions/README.pt-BR.md)

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado Mid-level](../mid/README.pt-BR.md)
