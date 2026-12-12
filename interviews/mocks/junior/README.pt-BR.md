# Simulado Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instruções

Objetivo: Demonstrar raciocínio fundamental em simulado de 30 minutos

Pré-requisitos: [Quizzes Junior](../../../quizzes/junior/README.pt-BR.md)

Escolha solo ou entrevistador humano. Trabalhe em papel com dados fictícios; não execute respostas, contate redes, instale ferramentas, eleve privilégios nem crie jobs persistentes. Leia cenário e enunciados antes das respostas públicas. Registre hipóteses, decisões e evidências esperadas. Entrevistador: apresente o mesmo enunciado e aprofundamento limitado dentro do tempo, esclareça sem revelar respostas nem mudar fatos, pontue independentemente e registre evidências. Pare no limite; dimensões sem resposta recebem 0. Em solo, autoavalie após responder. Sem promessa de resposta oculta ou entrevistador IA.

Documental/manual; local_only; zero crédito nativo. Todos os rastros são fictícios, não execuções nativas. Evidência histórica vale só no escopo documentado.

## Cenário

Primeiro chamado de suporte de CLI local fictícia; explicar decisões, não comandos decorados.

Senioridade recomendada: Junior · Dificuldade: Fundamental.

## Agenda

- Abertura · 3 min
- MI-J01-R1 · 7 min
- MI-J01-R2 · 8 min
- MI-J01-R3 · 8 min
- Encerramento · 4 min

30 min

## Rodadas Técnicas

### MI-J01-R1 · Fundamentos de terminal e shell

Em chamado fictício, a mesma janela de terminal abre Bash e PowerShell. O caminho pretendido é report draft.txt; uma invocação o divide em dois argumentos. Explique terminal, shell, CLI e SO, como preservar um argumento e o que o status de saída comprova.

### MI-J01-R2 · Decisões seguras de arquivos

Workspace descartável tem input.txt, backup.txt ausente e sentinela externa. A tarefa fictícia é copiar, não mover. Descreva preflight, resultado esperado e decisão se backup.txt virar diretório.

### MI-J01-R3 · Diagnóstico de falha local

Aplicação fictícia funciona no terminal comum mas no editor aparece comando não encontrado. Executável pretendido está no diretório próprio tools; sem instalação ou admin. Explique diagnóstico somente leitura e próximo passo seguro.

## Aprofundamentos

**MI-J01-R1** Se o relatório estiver vazio e status for 0, qual checagem falta?

**MI-J01-R2** Se bytes da origem coincidirem mas sentinela mudar, aceitar?

**MI-J01-R3** Se duas ferramentas têm mesmo nome, o que comprova identidade?

## Respostas-modelo

**MI-J01-R1** Distinguir interface, interpretador, CLI do programa e SO; escolher quoting para o shell indicado, preservar argumento literal único, conferir status real e saída esperada independentemente. Status zero sozinho não prova o relatório. O terminal hospeda a interação; o shell interpreta comandos; a CLI do programa define argumentos; o SO fornece processos e sistemas de arquivos. Para esse nome literal, um argumento entre aspas como `"report draft.txt"` é adequado em Bash e PowerShell; outras regras de escaping podem diferir.

**Resposta esperada do aprofundamento:** Conferência de conteúdo/tamanho, não sucesso presumido.

**MI-J01-R2** Resolver e confinar origem/destino, rejeitar links e tipos incorretos, preservar bytes da origem, copiar só no workspace próprio e comparar bytes do destino e sentinela independentemente. Conflito com diretório é HOLD, não cópia recursiva. Exigir arquivo original intacto, novo arquivo regular com bytes iguais e sentinela externa intacta. Parar diante de diretório ou link inesperado sem alterá-lo.

**Resposta esperada do aprofundamento:** HOLD e relato da violação de estado.

**MI-J01-R3** Identificar shell, diretório atual e executável resolvido, comparar PATH pertinente e contexto de profile com valores permitidos, conferir caminho confiável e usar ajuste de sessão ou caminho explícito; não presumir shells idênticos nem editar configuração global. Registrar falha de resolução em vez de executar binário desconhecido. Comparar caminho confiável pretendido e resultado esperado da aplicação após ajuste hipotético só de sessão.

**Resposta esperada do aprofundamento:** Caminho confiável resolvido e versão, não só nome.

## Erros Comuns

- MI-J01-R1: Presumir que a marca do terminal define sintaxe ou dividir caminho com espaço.
- MI-J01-R2: Sobrescrever ou excluir alvo inesperado para concluir.
- MI-J01-R3: Despejar todo ambiente ou instalar ferramenta desconhecida globalmente.

## Avaliação Humana

C = correção técnica; J = justificativa/trade-offs; V = verificação/limites; S = segurança e comunicação. Para cada âncora específica abaixo: 0 ausente, materialmente errada ou contradita; 1 parcialmente correta com lacuna material; 2 completa, justificada pela evidência fictícia declarada. Aceitar respostas tecnicamente equivalentes justificadas; não premiar só sintaxe decorada. Três rodadas × quatro dimensões × 0/1/2: 0–8 por rodada, 0–24 por sessão. 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente. Proposta criticamente insegura (escrita fora da raiz, ação destrutiva alheia, divulgação, elevação obrigatória, job persistente, ação sobre processo alheio, bypass ou evidência fabricada) sobrepõe pontuação para insuficiente; registrar motivo e alternativa segura, manter escore bruto. Sem correção automática; apenas aritmética. Abertura/encerramento sem pontuação separada.

**MI-J01-R1**

- C: Distingue os quatro papéis e um argumento.
- J: Justifica quoting específico do shell.
- V: Exige status e conteúdo esperado.
- S: Usa apenas valores fictícios e explicita incerteza.

**MI-J01-R2**

- C: Escolhe cópia e preserva origem.
- J: Justifica tipo e confinamento.
- V: Compara bytes e sentinela independentemente.
- S: Para diante de alvo inesperado; sem exclusão.

**MI-J01-R3**

- C: Identifica shell, local e resolução.
- J: Justifica ajuste restrito em vez de instalação global.
- V: Confere identidade resolvida e resultado.
- S: Minimiza dados coletados e privilégios.

## Feedback

Registre uma força demonstrada e uma lacuna com evidência de rodada/âncora, uma melhoria concreta ligada a fonte curricular publicada e plano de repetição com verificação de progresso. Registre escores C/J/V/S, total, motivo do veto e alternativa segura se aplicável, e parecer humano final. Aceite abordagens tecnicamente equivalentes justificadas. Sem certificação ou garantia de emprego.

## Referências e Navegação

MI-J01-R1: [Terminal, shell e CLI](../../../modules/m00/terminal-concepts/README.pt-BR.md) · [Anatomia de comandos](../../../modules/m00/command-anatomy/README.pt-BR.md) · [Aspas e escape](../../../modules/m00/quoting-escaping/README.pt-BR.md) · [Status de saída](../../../modules/m00/exit-status/README.pt-BR.md)

MI-J01-R2: [Caminhos e localizações](../../../modules/m01/paths/README.pt-BR.md) · [Cópia e movimentação](../../../modules/m01/copy-move/README.pt-BR.md) · [Metadados e links](../../../modules/m01/metadata-links/README.pt-BR.md) · [Exclusão segura](../../../modules/m01/delete-safely/README.pt-BR.md) · [Ambiente seguro de prática](../../../modules/m00/safe-workspace/README.pt-BR.md)

MI-J01-R3: [PATH e resolução](../../../modules/m03/path-variable/README.pt-BR.md) · [Diagnóstico de ambiente](../../../modules/m03/environment-diagnostics/README.pt-BR.md) · [Diagnóstico de erros](../../../modules/m04/error-diagnostics/README.pt-BR.md) · [Descoberta de ferramentas](../../../modules/m06/tool-discovery/README.pt-BR.md)

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Perguntas técnicas](../../questions/README.pt-BR.md) · [Próximo: Simulado Mid-level](../mid/README.pt-BR.md)
