# Quizzes Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Avaliar raciocínio de fluxos e diagnóstico

## Pré-requisitos

[Fluxo de diagnóstico](../../modules/m04/troubleshooting/README.pt-BR.md) · [Estrutura de scripts](../../modules/m05/script-basics/README.pt-BR.md)

## Instruções

Responda antes de consultar o gabarito público. Cada acerto vale um ponto, senão zero; informe x/12. Escolhas são IDs estáveis de opção, respostas Boolean são valores true/false reais e textos correspondem exatamente a uma string aceita. Não implica execução shell, correção por IA ou certificação profissional.

## Questões

### QM01 · Separar stdout, stderr e status de saída

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Fluxos de entrada e saída](../../modules/m02/streams/README.pt-BR.md)

Filho fictício emite `ready` em stdout, `warning` em stderr e sai 0. O que concluir?

- A. A linha stderr prova falha.
- B. As três observações são distintas; exit 0 sozinho não prova contrato.
- C. Stdout contém código de saída.
- D. Descarte stderr sempre.

### QM02 · Escolher pipeline de texto ou objetos sem presumir equivalência

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Pipelines e objetos](../../modules/m02/pipelines/README.pt-BR.md)

Cmdlet PowerShell emite objetos de arquivo. É preciso filtrar tamanho numérico antes de formatar. Qual abordagem preserva tipos?

- A. Analisar tabela exibida com filtro textual.
- B. Tratar todo pipeline como bytes stdin.
- C. Filtrar propriedades antes da formatação; usar adaptador textual separado para ferramentas nativas.
- D. Ordenar cabeçalhos formatados em vez de valores.

### QM03 · Distinguir correspondências literais, ancoradas e sensíveis a caixa

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Filtragem de texto](../../modules/m02/filter-text/README.pt-BR.md)

Em arquivo fictício com linhas `red`, `redwood`, `RED`, escolha invocação Bash/GNU grep que corresponde só à linha minúscula exata `red`.

- A. `grep -Fx 'red' records.txt`
- B. `grep -F 'red' records.txt`
- C. `grep -Fix 'red' records.txt`
- D. `grep -E '^red' records.txt`

### QM04 · Diagnosticar diferenças de BOM, LF/CRLF e codificação

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Codificação e finais de linha](../../modules/m02/encoding/README.pt-BR.md)

Dois arquivos exibem `café` igualmente, mas um tem BOM UTF-8 e CRLF, outro sem BOM e LF. Qual diagnóstico é justificado?

- A. Tela idêntica prova bytes idênticos.
- B. CRLF significa que arquivo não pode conter UTF-8.
- C. BOM é parte da palavra visível em todo decoder.
- D. Inspecionar bytes separadamente do texto lógico decodificado; BOM e quebras podem mudar digest.

### QM05 · Diagnosticar precedência de PATH com evidência controlada

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [PATH e resolução](../../modules/m03/path-variable/README.pt-BR.md)

Em filho descartável, duas fixtures PATH fictícias confiáveis têm mesmo nome de comando. Qual experimento demonstra precedência?

- A. Ler PATH uma vez e inferir execução.
- B. Modificar PATH permanente do usuário.
- C. Inverter só ordem das fixtures em dois filhos controlados; verificar resolução exata e saída real distinta.
- D. Executar primeiro programa desconhecido encontrado.

### QM06 · Prever herança do filho e preservação do pai

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Variáveis e escopo](../../modules/m03/variable-scope/README.pt-BR.md)

No Bash, pai exportou `TRAIN_MODE=alpha`; filho separado muda para `beta` e sai. O que o pai mantém?

- A. `beta`, pois filho grava de volta automaticamente.
- B. `alpha`; filho herdou cópia do ambiente.
- C. Variável desaparece do pai.
- D. Ambos valores em uma variável.

### QM07 · Distinguir comando ausente, caminho ausente e acesso negado

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Diagnóstico de erros](../../modules/m04/error-diagnostics/README.pt-BR.md)

Três rastreios fictícios mostram lookup de comando falho, caminho de arquivo ausente e acesso negado verificado. Como diagnosticar?

- A. Classificar separadamente por evidências de lookup, caminho/tipo e acesso.
- B. Todos significam acesso negado.
- C. Todos significam comando ausente.
- D. Só o último status estabelece a causa.

### QM08 · Selecionar contrato de validação de argumentos e falha explícita

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Argumentos e entrada](../../modules/m05/script-arguments/README.pt-BR.md)

Script finito aceita exatamente um token fixo `demo`. Qual contrato é apropriado?

- A. Usar o primeiro argumento sem verificar seu valor literal ou a presença de argumentos extras.
- B. Aceitar qualquer quantidade e sempre sair 0.
- C. Imprimir sucesso mesmo com validação falha.
- D. Validar quantidade e valor literal primeiro; retornar não zero explícito e diagnóstico na rejeição.

### QM09 · Rejeitar equivalência entre modo Unix, atributo Windows e ACL

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [Permissões e acesso](../../modules/m04/permissions/README.pt-BR.md)

Bit de modo Unix, atributo read-only Windows e ACL Windows são evidências intercambiáveis de acesso efetivo.

Escolha um valor Boolean: true ou false.

### QM10 · Reconhecer que agenda documental não é tarefa instalada

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [Conceitos de agendamento](../../modules/m05/scheduling/README.pt-BR.md)

Tabela de decisão em papel para tarefa recorrente fictícia é evidência documental, não prova de instalação de tarefa.

Escolha um valor Boolean: true ou false.

### QM11 · Informar contagem exata de conjunto fictício fixo

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto exato.

Referências curriculares: [Ordenação e transformação](../../modules/m02/transform-text/README.pt-BR.md)

Registros fictícios são `beta`, `alpha`, `beta`, `gamma`. Informe contagem decimal exata de registros completos `beta` sensíveis a caixa, sem espaços.

Informe somente o texto exato solicitado (sensível a caixa, sem trim ou conversão de tipo implícitos).

### QM12 · Informar status exato de rastreio de falha fixo

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto exato.

Referências curriculares: [Tratamento de erros](../../modules/m05/error-handling/README.pt-BR.md)

Função Bash fictícia retorna 7; chamador salva imediatamente `rc=$?`, registra mensagem com sucesso e executa `exit "$rc"`. Informe status decimal final, sem espaços.

Informe somente o texto exato solicitado (sensível a caixa, sem trim ou conversão de tipo implícitos).

## Gabarito

**QM01 · Resposta:** B.

B preserva fluxos e status; compare todos com valores esperados. A trata diagnóstico como status; C confunde conteúdo com metadado; D oculta evidência.

**QM02 · Resposta:** C.

C preserva propriedades e distingue transporte textual nativo. A perde estrutura confiável; B ignora pipelines de objetos; D compara apresentação, não valores numéricos.

**QM03 · Resposta:** A.

A usa string fixa e linha inteira, sensível a caixa por padrão. B inclui redwood; C inclui RED; D ancora só início, incluindo redwood. Use grep confiável e fixture verificada.

**QM04 · Resposta:** D.

D distingue encoding, transporte e conteúdo. A ignora bytes distintos; B confunde quebras com encoding; C presume decodificadores iguais.

**QM05 · Resposta:** C.

C controla uma variável e verifica seleção real. A não tem evidência de invocação; B muda configuração persistente; D confia em código desconhecido. Use só fixtures conhecidas.

**QM06 · Resposta:** B.

B reflete isolamento de processo. A presume propagação filho→pai; C presume remoção; D inventa valor combinado. setlocal CMD e escopo PowerShell não são sintaxe idêntica.

**QM07 · Resposta:** A.

A distingue causas com evidência imediata. B e C fundem condições distintas; D pode usar status obsoleto ou código sem significado causal.

**QM08 · Resposta:** D.

D separa entrada aceita e rejeição antes de efeitos. A aceita literal inválido ou argumentos extras; B oculta entrada inválida; C cria falso sucesso. Transporte difere, especifique interpretador.

**QM09 · Resposta:** false.

Falso: cada um representa metadado ou política distintos; acesso efetivo exige identidade e contexto. Verdadeiro os equipara indevidamente.

**QM10 · Resposta:** true.

Verdadeiro: agendamento M05 é só documental; não se instala tarefa persistente. Falso confunde planejamento com execução.

**QM11 · Resposta:** `2`.

Dois registros igualam beta. Quatro é total de linhas e um é valor distinto beta, não ocorrências.

**QM12 · Resposta:** `7`.

rc salvo preserva falha; log bem-sucedido não muda valor salvo. Zero mascararia falha original.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quizzes Junior](../junior/README.pt-BR.md) · [Próximo: Quizzes Senior](../senior/README.pt-BR.md)
