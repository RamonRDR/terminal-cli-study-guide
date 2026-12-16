# Quizzes Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Avaliar portabilidade, resiliência e escolhas técnicas

## Pré-requisitos

[Automação portável](../../modules/m05/portable-automation/README.pt-BR.md) · [Práticas profissionais de CLI](../../modules/m06/professional-practice/README.pt-BR.md)

## Instruções

Responda antes de consultar o gabarito público. Cada acerto vale um ponto, senão zero; informe x/12. Escolhas são IDs estáveis de opção, respostas Boolean são valores true/false reais e textos correspondem exatamente a uma string aceita. Não implica execução shell, correção por IA ou certificação profissional.

## Questões

### QS01 · Escolher evidência de identidade do filho próprio e saída confirmada

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Encerramento de processos descartáveis](../../modules/m04/stop-process/README.pt-BR.md)

Filho Windows próprio finito é supervisionado por handle retido. Qual evidência justifica término confirmado?

- A. Nome de processo correspondente na listagem.
- B. Pedido de parada retornou sucesso.
- C. Identidade retida, espera limitada, saída real e cleanup verificado do filho próprio.
- D. PID obsoleto e espera fixa.

### QS02 · Interpretar evidência fictícia de loopback sem alegar acesso externo

Dificuldade: Intermediária · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Diagnóstico básico de rede](../../modules/m04/network-diagnostics/README.pt-BR.md)

Endpoint fictício próprio vinculado a `127.0.0.1` recebe payload exato de teste. O que se justifica?

- A. Troca loopback local registrada teve sucesso nas condições declaradas.
- B. Internet está acessível.
- C. Todas regras de firewall estão corretas.
- D. Serviço escuta em toda interface.

### QS03 · Separar intenção comum, transporte do shell e limites de versão

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Automação portável](../../modules/m05/portable-automation/README.pt-BR.md)

Fluxo deve produzir resultados equivalentes em Bash, Zsh, CMD e PowerShell. Qual desenho é sólido?

- A. Reusar aspas e flags POSIX literalmente em tudo.
- B. Presumir aliases PowerShell implementam flags GNU.
- C. Usar resultado de um SO como prova de todas versões.
- D. Especificar intenção e oráculos comuns, adaptadores por shell e testar versões e transportes exatos.

### QS04 · Escolher repetição sem escrita, conflito e dry-run

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Idempotência e simulação](../../modules/m05/idempotency/README.pt-BR.md)

Saída privada já está exatamente correta, outro caso tem saída conflitante. Qual desenho dry-run/apply é seguro e idempotente?

- A. Sempre reescrever saída existente.
- B. Dry-run não escreve; apply verifica saída anterior exata sem reescrever e rejeita conflitos.
- C. Dry-run cria saída final primeiro.
- D. Tratar todo destino ocupado como sucesso.

### QS05 · Escolher validação JSON/CSV sensível a tipos sem atalhos de delimitador

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Dados estruturados na CLI](../../modules/m06/structured-data/README.pt-BR.md)

JSON contém count numérico 2; CSV contém vírgula entre aspas em nome. Qual validação é defensável?

- A. Usar parsing por formato onde disponível, regras explícitas de tipos e campos, rejeitar registros inválidos; senão revisar fixtures documentais manualmente.
- B. Tratar JSON `"2"` e `2` como sempre idênticos.
- C. Dividir toda vírgula CSV e comparar telas formatadas.
- D. Usar substring como parser JSON geral.

### QS06 · Distinguir existência, prontidão, parada e saída confirmada

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Ciclo de aplicação local](../../modules/m06/local-app/README.pt-BR.md)

Aplicação própria sob supervisão emite marcador start e depois stop. O que estabelece o resultado do ciclo de vida supervisionado completo, e não apenas uma saída natural finita?

- A. Mensagem stop sempre prova término.
- B. Marcador start sozinho prova prontidão e saída.
- C. Verificar prontidão pelo check definido, reter identidade do filho, enviar o pedido cooperativo de parada a esse mesmo filho, esperar sua saída real e verificar cleanup separadamente.
- D. Encerrar todo processo com mesmo nome.

### QS07 · Rejeitar corrupção de mesmo tamanho por digest e inventário independentes

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Arquivos compactados e integridade](../../command-reference/archive-integrity/README.pt-BR.md)

Backup privado tem mesmo tamanho em bytes da origem mas digest diferente. Qual decisão correta de integridade?

- A. Aceitar pois tamanho coincide.
- B. Confiar no exit 0 da ferramenta hash como igualdade.
- C. Reescrever origem para igualar backup.
- D. Rejeitar backup; comparar digest real e inventário com expectativas independentes antes de restaurar.

### QS08 · Escolher staging fail-closed e preservação do resultado anterior

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Pipeline de automação resiliente](../../projects/resilient-automation-pipeline/README.pt-BR.md)

Resultado válido existente deve sobreviver a falha injetada após staging. Qual política o preserva?

- A. Truncar resultado existente antes de validar entrada.
- B. Validar entrada, criar stage privado, verificar independentemente, publicar só no sucesso; na falha preservar resultado anterior e limpar stage próprio.
- C. Tratar falha como sucesso se existir resultado anterior.
- D. Excluir todos diretórios de saída para tentar novamente.

### QS09 · Rejeitar transferência de crédito de rótulo de runner ou teste alheio verde

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Verdadeiro ou falso.

Referências curriculares: [Práticas profissionais de CLI](../../modules/m06/professional-practice/README.pt-BR.md)

Rótulo verde de runner e teste alheio aprovado estabelecem verificação nativa de nova variante sem executá-la.

Escolha um valor Boolean: true ou false.

### QS10 · Reconhecer limites da cobertura ilustrativa PS5.1

Dificuldade: Intermediária · Senioridade recomendada: Senior · Formato: Verdadeiro ou falso.

Referências curriculares: [Tarefas em primeiro e segundo plano](../../modules/m04/jobs/README.pt-BR.md)

Ilustração M04 de job em background Windows PowerShell 5.1 é só documental e não ganha crédito nativo de prática de job.

Escolha um valor Boolean: true ou false.

### QS11 · Informar token exato de classificação de digest a partir de evidência fornecida

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Texto exato.

Referências curriculares: [Arquivos compactados e integridade](../../command-reference/archive-integrity/README.pt-BR.md)

Ferramenta SHA-256 fictícia sai 0 mas digest observado difere do esperado independentemente. Tokens de classificação são MATCH, MISMATCH, MISSING. Informe só token maiúsculo exato aplicável.

Informe somente o texto exato solicitado (sensível a caixa, sem trim ou conversão de tipo implícitos).

### QS12 · Informar token exato da decisão fail-closed em rastreio fixo

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Texto exato.

Referências curriculares: [Fluxos CLI reproduzíveis](../../modules/m06/reproducibility/README.pt-BR.md)

Rastreio fictício: esperadas duas entradas exatas, observada entrada extra inesperada antes de mutação. Tokens de decisão são PROCEED, HOLD. Informe só token maiúsculo exato fail-closed.

Informe somente o texto exato solicitado (sensível a caixa, sem trim ou conversão de tipo implícitos).

## Gabarito

**QS01 · Resposta:** C.

C estabelece propriedade e saída real. A não prova propriedade; B prova só pedido; D arrisca reutilização de PID e não prova saída. Nunca encerre processos alheios.

**QS02 · Resposta:** A.

A limita conclusão à observação local fictícia. B exige evidência externa; C não decorre de uma conexão; D contradiz bind loopback explícito.

**QS03 · Resposta:** D.

D separa contrato semântico do transporte. A ignora sintaxe; B confunde alias e ferramentas externas; C transfere evidência sem execução. Mantenha diferenças GNU/BSD e 5.1/7.

**QS04 · Resposta:** B.

B preserva estado válido exato e rejeita ambiguidade. A quebra repetição sem escrita; C viola preview; D confunde existência com correção. Não implica garantia contra concorrência hostil.

**QS05 · Resposta:** A.

A distingue schema e transporte sem pressupor ferramentas opcionais. C quebra CSV com aspas; B coage tipos; D ignora estrutura JSON.

**QS06 · Resposta:** C.

C verifica cada fase no mesmo filho retido: prontidão, pedido cooperativo de parada, saída real e cleanup como evidência separada. Saída natural sem pedido de parada mostra apenas conclusão, não o ciclo de vida supervisionado completo. B confunde existência e prontidão; A substitui saída real por texto; D mira processos alheios.

**QS07 · Resposta:** D.

D falha fechado na divergência. A perde alteração de mesmo tamanho; B confunde cálculo bem-sucedido com igualdade (inclusive certutil); C destrói evidência da origem.

**QS08 · Resposta:** B.

B protege resultado anterior e preserva status de falha. A destrói estado cedo; C mascara falha; D amplia cleanup além da propriedade. Escritor único é pressuposto, não atomicidade hostil.

**QS09 · Resposta:** false.

Falso: evidência deve identificar variante exata executada, ambiente e resultado; rótulo ou sucesso alheio não transfere crédito. Verdadeiro exagera cobertura.

**QS10 · Resposta:** true.

Verdadeiro: exceção aprovada orienta leitura sem execução em 5.1; use PowerShell 7 nesse exemplo prático sob condições de segurança. Falso apaga exceção explícita.

**QS11 · Resposta:** `MISMATCH`.

Digest observado existe mas difere; cálculo bem-sucedido não é igualdade. MATCH exige valores iguais; MISSING exige alvo ausente guardado. São rótulos de exercício, não exits nativos.

**QS12 · Resposta:** `HOLD`.

Inventário inesperado invalida precondição; preserve estado e pare para revisão. PROCEED aceitaria alteração não verificada. Token é rótulo de decisão, não código de saída.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quizzes Mid-level](../mid/README.pt-BR.md) · [Próximo: Desafios práticos](../../challenges/README.pt-BR.md)
