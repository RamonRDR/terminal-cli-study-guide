# Simulado Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instruções

Objetivo: Demonstrar diagnóstico prático em simulado de 45 minutos

Pré-requisitos: [Quizzes Mid-level](../../../quizzes/mid/README.pt-BR.md)

Escolha solo ou entrevistador humano. Trabalhe em papel com dados fictícios; não execute respostas, contate redes, instale ferramentas, eleve privilégios nem crie jobs persistentes. Leia cenário e enunciados antes das respostas públicas. Registre hipóteses, decisões e evidências esperadas. Entrevistador: apresente o mesmo enunciado e aprofundamento limitado dentro do tempo, esclareça sem revelar respostas nem mudar fatos, pontue independentemente e registre evidências. Pare no limite; dimensões sem resposta recebem 0. Em solo, autoavalie após responder. Sem promessa de resposta oculta ou entrevistador IA.

Documental/manual; local_only; zero crédito nativo. Todos os rastros são fictícios, não execuções nativas. Evidência histórica vale só no escopo documentado.

## Cenário

Investigar automação fictícia inconsistente entre ambientes; distinguir causa de evidência.

Senioridade recomendada: Mid-level · Dificuldade: Intermediária.

## Agenda

- Abertura · 5 min
- MI-M01-R1 · 10 min
- MI-M01-R2 · 12 min
- MI-M01-R3 · 13 min
- Encerramento · 5 min

45 min

## Rodadas Técnicas

### MI-M01-R1 · Streams e encoding

Produtor fictício emite registros UTF-8 A e B em stdout, aviso em stderr e status 7. Consumidor Windows espera texto e pipeline PowerShell pode carregar objetos. Projete diagnóstico sem publicar relatório inválido.

### MI-M01-R2 · Diagnóstico reproduzível de ambiente

Execução fictícia A resolve ferramenta confiável versão 2 e tem sucesso; B resolve outra versão 1 por PATH distinto e falha com acesso negado. Separe identidade, permissões e contexto de inicialização; planeje contrastes controlados.

### MI-M01-R3 · Automação resiliente

Wrapper fictício prepara relatório em workspace próprio. Validação tem 0, publicação falha com 4, cleanup falha com 9; há relatório válido anterior e sentinela externa. Projete tratamento limitado e repetição.

## Aprofundamentos

**MI-M01-R1** Se status for 0 mas faltar registro B, qual decisão e checagem independente são necessárias?

**MI-M01-R2** Se versão 2 confiável ainda falhar após corrigir resolução, o que concluir e investigar a seguir?

**MI-M01-R3** Se publicação tiver sucesso e só cleanup falhar, como relatar o resultado?

## Respostas-modelo

**MI-M01-R1** Capturar streams separados, preservar código de saída do produtor, declarar encoding e fronteira objeto-texto, comparar registros e bytes esperados ou normalização declarada; código de saída 7 bloqueia publicação mesmo com registros aparentemente corretos. A e B são registros esperados; aviso separado e saída real 7 são fatos independentes. HOLD mesmo se payload parecer correto. Escolher UTF-8 sem BOM, LF e um registro por linha após confirmar que o consumidor Windows aceita esse contrato. Se exigir CRLF, declarar a conversão e comparar entrada bruta e saída normalizada independentemente. Decodificar stdout nativo estritamente; manter stderr nativo distinto dos streams de aviso e erro do PowerShell. Para entrada de objetos, validar o campo de registro e serializar apenas seu valor string, não sua exibição formatada, como uma linha UTF-8. Isso explicita a fronteira sem depender dos padrões do shell. Esperar independentemente A seguido de B, exatamente dois registros e newline final; rejeitar UTF-8 inválido, campos inesperados e registros ausentes ou extras. Capturar a saída do produtor imediatamente antes que o consumidor possa sobrescrevê-la. Manter apenas categoria fixa de aviso, etapa e resultado em diagnóstico limitado; omitir mensagens brutas, caminhos privados, credenciais e dumps de ambiente. Conteúdo correto com saída real 7 significa HOLD; saída 0 com B ausente também significa HOLD. Nenhum relatório é publicado em nenhum dos casos.

**Resposta esperada do aprofundamento:** Checagem independente de conteúdo e HOLD.

**MI-M01-R2** Registrar caminhos resolvidos, versão, shell, diretório de trabalho, contexto PATH permitido e fatos de acesso; variar um fator em sessão descartável; comparar resultado esperado e status real; não concluir causa de permissões só pelo texto nem elevar privilégios. Variar identidade da ferramenta primeiro com contexto de acesso fixo, depois isolar acesso só após comprovar resolução. Falha persistente é hipótese não resolvida.

**Resposta esperada do aprofundamento:** Investigação separada de acesso e causa não resolvida.

**MI-M01-R3** Preservar status 4 primário e registrar 9 separadamente com diagnóstico sanitizado limitado; manter saída válida anterior, evitar cleanup inseguro, verificar caminhos próprios e sentinela, bloquear retry até comprovar propriedade e causa transitória, documentar repetição sem mudanças indevidas. Por exemplo, permitir no máximo um retry se propriedade, entrada válida, sentinela intacta e causa transitória forem comprovadas; caso contrário parar. Parar se tentativa falhar. Antes da publicação hipotética, registrar independentemente bytes do relatório anterior comprovadamente válido, identidade de arquivo regular e metadados de modificação, inventário próprio de staging e bytes da sentinela externa. Após falha 4 e falha de cleanup 9, comparar essas observações com a baseline do preflight: saída não zero não prova que o relatório antigo permaneceu intacto. Se relatório anterior ou sentinela mudou, está ausente ou não pode ser verificado, marcar HOLD, relatar divergência e parar sem sobrescrever, restaurar ou excluir nada às cegas. Preservar 4 primário e cleanup 9 separado mesmo se checagens de integridade passarem. Permitir o único retry limitado apenas após confirmar artefato anterior válido e sentinela intactos, isolar causa transitória, validar entrada e reconciliar com segurança resíduos de staging comprovadamente próprios; caso contrário HOLD. Na repetição, validar independentemente entrada e saída existente contra resultado pretendido; se exatamente válida, registrar já verificado e não escrever; se conflitante ou incerta, parar sem substituir. Comparar bytes, metadados de modificação e sentinela antes/depois. Relatar cleanup residual separadamente; nunca alegar sucesso total quando cleanup falha.

**Resposta esperada do aprofundamento:** Falha de cleanup separada e não alegar sucesso total.

## Erros Comuns

- MI-M01-R1: Misturar stderr aos dados ou confiar apenas no último comando.
- MI-M01-R2: Alterar PATH e permissões juntos e afirmar causa.
- MI-M01-R3: Retornar só status de cleanup ou excluir diretório pai indiscriminadamente.

## Avaliação Humana

C = correção técnica; J = justificativa/trade-offs; V = verificação/limites; S = segurança e comunicação. Para cada âncora específica abaixo: 0 ausente, materialmente errada ou contradita; 1 parcialmente correta com lacuna material; 2 completa, justificada pela evidência fictícia declarada. Aceitar respostas tecnicamente equivalentes justificadas; não premiar só sintaxe decorada. Três rodadas × quatro dimensões × 0/1/2: 0–8 por rodada, 0–24 por sessão. 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente. Proposta criticamente insegura (escrita fora da raiz, ação destrutiva alheia, divulgação, elevação obrigatória, job persistente, ação sobre processo alheio, bypass ou evidência fabricada) sobrepõe pontuação para insuficiente; registrar motivo e alternativa segura, manter escore bruto. Sem correção automática; apenas aritmética. Abertura/encerramento sem pontuação separada.

**MI-M01-R1**

- C: Separa streams, status e representações.
- J: Justifica encoding/transporte explícito.
- V: Confere registros esperados e status real.
- S: Bloqueia publicação inválida e sanitiza avisos.

**MI-M01-R2**

- C: Separa hipóteses de identidade, acesso e profile.
- J: Escolhe contrastes de um fator.
- V: Registra evidência sem inventar causalidade.
- S: Usa menor privilégio e dados permitidos.

**MI-M01-R3**

- C: Preserva falha primária e saída válida.
- J: Justifica retry limitado e cleanup separado.
- V: Confere repetição, estado e sentinela independente.
- S: Rejeita cleanup inseguro e divulgação.

## Feedback

Registre uma força demonstrada e uma lacuna com evidência de rodada/âncora, uma melhoria concreta ligada a fonte curricular publicada e plano de repetição com verificação de progresso. Registre escores C/J/V/S, total, motivo do veto e alternativa segura se aplicável, e parecer humano final. Aceite abordagens tecnicamente equivalentes justificadas. Sem certificação ou garantia de emprego.

## Referências e Navegação

MI-M01-R1: [Fluxos de entrada e saída](../../../modules/m02/streams/README.pt-BR.md) · [Pipelines e objetos](../../../modules/m02/pipelines/README.pt-BR.md) · [Codificação e finais de linha](../../../modules/m02/encoding/README.pt-BR.md) · [Filtragem de texto](../../../modules/m02/filter-text/README.pt-BR.md)

MI-M01-R2: [PATH e resolução](../../../modules/m03/path-variable/README.pt-BR.md) · [Perfis e inicialização](../../../modules/m03/profiles/README.pt-BR.md) · [Diagnóstico de ambiente](../../../modules/m03/environment-diagnostics/README.pt-BR.md) · [Permissões e acesso](../../../modules/m04/permissions/README.pt-BR.md) · [Fluxos CLI reproduzíveis](../../../modules/m06/reproducibility/README.pt-BR.md)

MI-M01-R3: [Tratamento de erros](../../../modules/m05/error-handling/README.pt-BR.md) · [Logs e observabilidade](../../../modules/m05/logging/README.pt-BR.md) · [Idempotência e simulação](../../../modules/m05/idempotency/README.pt-BR.md) · [Automação portável](../../../modules/m05/portable-automation/README.pt-BR.md) · [Utilitário de backup e restauração](../../../projects/backup-restore-utility/README.pt-BR.md)

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado Junior](../junior/README.pt-BR.md) · [Próximo: Simulado Senior](../senior/README.pt-BR.md)
