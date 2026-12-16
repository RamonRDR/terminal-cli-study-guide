# Desafios práticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Validar resolução prática de problemas por senioridade

## Pré-requisitos

[Ambiente seguro de prática](../modules/m00/safe-workspace/README.pt-BR.md)

## Instruções

Todos os desafios são local_only/manuais. Use só o shell correspondente na prática de referência nativa planejada; tarefas em papel usam rastreios explicitamente fictícios. Resultados esperados são oráculos de referência, não observações de execução. Rubrica do aluno não é gate do repositório. Python e Git opcionais, não pré-requisitos; sem shell servidor, execução arbitrária de aluno ou correção por IA. Soluções públicas não são secretas.

## Desafios

### CJ01 · Ler arquivo literal entre aspas

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Desafio manual.

Referências curriculares: [Aspas e escape](../modules/m00/quoting-escaping/README.pt-BR.md) · [Metadados e links](../modules/m01/metadata-links/README.pt-BR.md) · [Leitura de texto](../modules/m02/read-text/README.pt-BR.md)

**Classificação de evidência:** Cobertura nativa de referência planejada em seis ambientes; não verificada, zero crédito nativo.

**Fixture:** Lab privado: `task note.txt` regular de link único contém ASCII `violet` mais LF (7 bytes); raízes separadas para ausência e diretório; sentinela externa `KEEP`.

**Tarefa:** Verifique propriedade, tipo, identidade, pais e cwd. Leia nome literal exato; rejeite ausência e tipo errado antes de ler; repita sem mutação.

**Segurança e escopo:** Use lab novo privado vazio de escritor único e conta/sessão dedicada não elevada sem segredos reais. Siga pré-requisitos de workspace seguro e ambiente descartável; verifique cwd absoluto, cada pai, propriedade, tipo regular, identidade, contagem de links, confinamento e ferramentas confiáveis antes e depois de cada ação. Rejeite entradas inesperadas, substituições, symlinks, aliases hard-link, junctions e reparse points. Crie só fixtures fictícias indicadas sem sobrescrever; preserve sentinela fictícia externa independente, nunca a modifique. Use comandos/scripts fixos revisados, sem entrada arbitrária ou execução Markdown; limite tempo (10 s por operação fixa) e saída capturada (64 KiB). Retenha identidade de filho próprio e confirme saída; pare se precondições ou cleanup falharem. Remova só artefatos próprios conhecidos individualmente e diretórios próprios vazios após rechecagem; sem cleanup recursivo/wildcard. Sem admin, instalações, credenciais reais, rede, tarefas persistentes ou mudanças globais. Se condições seguras ou ferramenta/política indisponíveis, só raciocínio documental rotulado não verificado. Sem alegar atomicidade em concorrência hostil/sandbox; exclua atime/cache runtime de comparação de repetição. Registre SO/shell/versão exatos, comandos, fluxos/status reais, esperado vs real, sentinela e cleanup, ocultando dados privados.

**Solução de referência:** Após preflight comum, Bash/Zsh `cat 'task note.txt'`, CMD `type "task note.txt"`, PowerShell 5.1/7 `Get-Content -LiteralPath 'task note.txt'`. Compare uma linha lógica ao `violet` conhecido independentemente e verifique bytes separadamente. Capture `$?` POSIX, ERRORLEVEL imediato CMD (após set "ERRORLEVEL=", com command extensions habilitadas), `$?` de cmdlet PowerShell (não `$LASTEXITCODE`). Pare antes de invocar se alvo ausente ou tipo errado; sem wildcard. Só ferramentas verificadas.

**Evidência positiva:** Uma linha lógica exata `violet`, status nativo 0 ou cmdlet bem-sucedido com uma string; bytes, inventário e sentinela intactos por comparação independente.

**Contrastes negativos:** Ausência e tipo errado rejeitados separadamente antes da leitura, zero invocações, estado intacto. Rejeição guardada não é evidência de exit nativo.

**Evidência de repetição:** Repita positivo: mesma linha/status, bytes/tipo/identidade/inventário intactos; atime excluído; verifique sentinela e cleanup próprio.

**Entregáveis:** Duas observações válidas, dois motivos de rejeição, comandos/status reais ou explicitamente documentais, bytes/inventário independentes e registro de cleanup.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CJ02 · Mapear e verificar workspace pequeno

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Desafio manual.

Referências curriculares: [Caminhos e localizações](../modules/m01/paths/README.pt-BR.md) · [Navegação em diretórios](../modules/m01/navigation/README.pt-BR.md) · [Organização do workspace](../modules/m06/workspace-layout/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** Árvore POSIX em papel: raiz própria `/lab/work`, cwd `/lab/work/data`, filhos `data` e `notes`, irmão alheio `/lab/other`; sem links por hipótese.

**Tarefa:** Resolva `../notes` e `../../other`; explique confinamento e inspeção de localização sem acessar caminhos reais.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** Primeiro caminho vai a `/lab/work/notes`; segundo a `/lab/other`. Compare à árvore desenhada; prefixo não basta. Em lab real `pwd`, CMD `cd`, PowerShell `Get-Location` mostram cwd, não propriedade; verifique componentes. Aqui só papel.

**Evidência positiva:** Oráculo independente de passos pais: `/lab/work/notes` está dentro, elegível para inspeção, não permissão geral de escrita.

**Contrastes negativos:** Rejeite `/lab/other` e alvo ambíguo ou link sem mais evidência; sem operação real.

**Evidência de repetição:** Recalcule ambos da árvore em papel intacta; mesmas decisões, zero escritas.

**Entregáveis:** Árvore anotada, dois caminhos, passos pais independentes, decisão de escopo e limites de localização por shell.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CJ03 · Contar registros exatos, não substrings

Dificuldade: Intermediária · Senioridade recomendada: Junior · Formato: Desafio manual.

Referências curriculares: [Filtragem de texto](../modules/m02/filter-text/README.pt-BR.md) · [Ordenação e transformação](../modules/m02/transform-text/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** Linhas em papel `red`, `redwood`, `red`, `RED`; linha lógica inteira exata e sensível a caixa.

**Tarefa:** Marque cada linha e compare contagem exata com substring e políticas insensíveis a caixa. Não execute comandos.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** Linhas 1 e 3 correspondem. Alternativas conceituais: GNU/BSD grep `-Fx`, CMD FINDSTR `/l /x` (sensível por padrão), PowerShell `-ceq` em strings. Substring sensível inclui linha 2; substring insensível inclui todas. Só papel.

**Evidência positiva:** Tabela verdade independente true,false,true,false dá 2.

**Contrastes negativos:** Rejeite 3 ou 4 como políticas erradas; exato insensível também dá 3. Contrastes semânticos, não falhas de ferramenta.

**Evidência de repetição:** Repita mesmas linhas; mesmos matches e contagem 2, entrada intacta.

**Entregáveis:** Tabela verdade, total, explicações negativas e rota conceitual de shell, rotulado documental.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CJ04 · Desenhar diagnóstico sem exposição

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Desafio manual.

Referências curriculares: [Variáveis de ambiente](../modules/m03/environment/README.pt-BR.md) · [Histórico e privacidade](../modules/m03/shell-history/README.pt-BR.md) · [Identidade e privilégio mínimo](../modules/m04/identity/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** Tabela de filho fictício: `TRAIN_MODE=demo`, `TRAIN_ZONE` ausente, proibido `TRAIN_PRIVATE=FORBIDDEN`; nunca inspecione ambiente ou histórico real.

**Tarefa:** Desenhe relatório de duas linhas, rejeite listagem ampla e contaminação. Preserve pai.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** Use só campos fictícios permitidos em ordem: `TRAIN_MODE=demo`, `TRAIN_ZONE=ABSENT`. Compare independentemente à allowlist e rejeite nome extra ou valor proibido. Filho pode herdar segredos; no-profile não sanitiza. Sem listagem real.

**Evidência positiva:** Exatamente duas linhas aprovadas; nem nome nem valor proibido no relatório do aluno.

**Contrastes negativos:** Rejeite linha extra, listagem ampla e valor contaminado mesmo com duas linhas corretas; sem mutação pai/histórico.

**Evidência de repetição:** Reconstrua da tabela fictícia idêntica; relatório idêntico, sem mudança real de estado.

**Entregáveis:** Relatório sanitizado, comparação independente da allowlist, motivos de rejeição e limite de privacidade; sem dado proibido na entrega.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CM01 · Conferir contrato de resultado de filho finito

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Desafio manual.

Referências curriculares: [Fluxos de entrada e saída](../modules/m02/streams/README.pt-BR.md) · [Argumentos e entrada](../modules/m05/script-arguments/README.pt-BR.md) · [Tratamento de erros](../modules/m05/error-handling/README.pt-BR.md)

**Classificação de evidência:** Cobertura nativa de referência planejada em seis ambientes; não verificada, zero crédito nativo.

**Fixture:** Raiz privada; um script fixo do shell escolhido, args ASCII literais `green` e `bad`; green stdout `result=green` exit 0; bad stderr `error=bad` exit 6; fluxos opostos vazios; sentinela `KEEP`.

**Tarefa:** Crie script finito revisado com um argumento aceito, invoque só dois tokens fixos por filho próprio foreground verificado, capture fluxos/status separados e saída real; repita green.

**Segurança e escopo:** Use lab novo privado vazio de escritor único e conta/sessão dedicada não elevada sem segredos reais. Siga pré-requisitos de workspace seguro e ambiente descartável; verifique cwd absoluto, cada pai, propriedade, tipo regular, identidade, contagem de links, confinamento e ferramentas confiáveis antes e depois de cada ação. Rejeite entradas inesperadas, substituições, symlinks, aliases hard-link, junctions e reparse points. Crie só fixtures fictícias indicadas sem sobrescrever; preserve sentinela fictícia externa independente, nunca a modifique. Use comandos/scripts fixos revisados, sem entrada arbitrária ou execução Markdown; limite tempo (10 s por operação fixa) e saída capturada (64 KiB). Retenha identidade de filho próprio e confirme saída; pare se precondições ou cleanup falharem. Remova só artefatos próprios conhecidos individualmente e diretórios próprios vazios após rechecagem; sem cleanup recursivo/wildcard. Sem admin, instalações, credenciais reais, rede, tarefas persistentes ou mudanças globais. Se condições seguras ou ferramenta/política indisponíveis, só raciocínio documental rotulado não verificado. Sem alegar atomicidade em concorrência hostil/sandbox; exclua atime/cache runtime de comparação de repetição. Registre SO/shell/versão exatos, comandos, fluxos/status reais, esperado vs real, sentinela e cleanup, ocultando dados privados.

**Solução de referência:** Referência: Bash/Zsh teste quantidade e literal `green`, printf em stdout ou stderr (`>&2`), `exit 0` ou `exit 6`. Batch CMD com DisableDelayedExpansion e verificações literais fixas de primeiro e segundo args, echo resultado ou `>&2 echo error=bad`, `exit /b 0` ou `exit /b 6` (só chamadas fixas de token único, não entrada arbitrária). PowerShell 5.1/7 use `param([string]$Mode)`, `$args.Count -eq 0 -and $Mode -ceq 'green'`, `[Console]::Out.WriteLine('result=green')` ou `[Console]::Error.WriteLine('error=bad')`, exit explícito. Execute interpretador verificado em filho foreground separado (CMD `/d /c`, PowerShell `-NoProfile -File`, startup POSIX controlado); capture `$?`/ERRORLEVEL/`$LASTEXITCODE` imediatos respectivamente, limpando antes qualquer variável ERRORLEVEL herdada do CMD com set "ERRORLEVEL=" e mantendo command extensions habilitadas; aguarde saída real. Nunca mude política de execução. Use contrato independente e alvos próprios de saída; sem interpolação arbitrária.

**Evidência positiva:** Green: linha stdout lógica exata, stderr vazio, exit 0 no limite e script/sentinela intactos, comparados à tripla esperada independente.

**Contrastes negativos:** Bad: linha stderr exata, stdout vazio, exit real 6. Rejeite falso sucesso, fluxo errado, timeout ou filho remanescente; nunca mire processos alheios.

**Evidência de repetição:** Repita green em novo filho finito, tripla idêntica, script intacto, sem filho restante; verifique sentinela e cleanup próprio.

**Entregáveis:** Script revisado, três transcrições reais ou explicitamente documentais, comparações independentes das triplas, evidência de saída real se executado, registro script/sentinela/cleanup.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CM02 · Diagnosticar resolução ambígua de ferramenta

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Desafio manual.

Referências curriculares: [PATH e resolução](../modules/m03/path-variable/README.pt-BR.md) · [Descoberta de ferramentas](../modules/m06/tool-discovery/README.pt-BR.md) · [Fluxo de diagnóstico](../modules/m04/troubleshooting/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** PATH de filho fictício: A depois B, mesmo nome; identidade confiável independente B, A não verificado; contraste B ausente ou identidade ambígua.

**Tarefa:** Registre antes/depois da resolução hipotética só no filho, rejeite candidatos não confiáveis/ambíguos/ausentes sem executar ou editar PATH real.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** Lookup inicial pode escolher A; rejeite. Em filho fictício isolado restrinja a B, verifique identidade exata única pelo oráculo B antes de ação futura. `command -v`, CMD `where`, PowerShell `Get-Command` diferem em regras e tipos; primeira saída ou alias não basta.

**Evidência positiva:** Só B único verificado independentemente é elegível para ação futura; compare à identidade dada.

**Contrastes negativos:** A selecionado, B ausente ou identidade ambígua é HOLD, zero execução; sem mudança no pai.

**Evidência de repetição:** Repita tabela fictícia igual; mesmas decisões e pai intacto.

**Entregáveis:** Ordem de candidatos, comparação confiável, decisão antes/depois, motivos negativos e rótulo documental.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CM03 · Conciliar representações de registros estruturados

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Desafio manual.

Referências curriculares: [Codificação e finais de linha](../modules/m02/encoding/README.pt-BR.md) · [Dados estruturados na CLI](../modules/m06/structured-data/README.pt-BR.md) · [Pipelines e objetos](../modules/m02/pipelines/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** JSON em papel `{"name":"Ada, Jr","count":2}`; cabeçalho CSV `name,count`, linha `"Ada, Jr",2` com CRLF; contrastes count JSON string, ausente e campo CSV extra.

**Tarefa:** Concilie tipos explícitos, vírgula entre aspas e transporte de quebra; rejeite campos inválidos/ausentes sem instalar ou invocar parsers.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** Número JSON 2 difere de string `"2"`; nome CSV é um campo entre aspas e count começa como texto `2`, converta só sob regra decimal explícita. Tupla esperada: string `Ada, Jr` e inteiro 2. Transporte CRLF/LF não implica campos lógicos diferentes. Parser por formato se disponível, nunca dividir toda vírgula ou usar grep como parser JSON; só papel.

**Evidência positiva:** Tupla independente de dois campos, nome string `Ada, Jr`, count inteiro 2.

**Contrastes negativos:** Rejeite count JSON string, ausente, campo extra e split ingênuo; sem tupla aceita nessas entradas.

**Evidência de repetição:** Remapeie fixtures intactas, tupla e decisões idênticas, zero invocações.

**Entregáveis:** Tabela campo/tipo, tupla esperada independente, casos negativos e explicação de transporte.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CM04 · Planejar política de falha de agenda não persistente

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Desafio manual.

Referências curriculares: [Conceitos de agendamento](../modules/m05/scheduling/README.pt-BR.md) · [Logs e observabilidade](../modules/m05/logging/README.pt-BR.md) · [Condicionais](../modules/m05/conditions/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** Agenda em papel: 09:00 sem execução ativa; 09:05 sobreposição; 09:10 anterior termina com 7. Conta fictícia, sem tarefa instalada.

**Tarefa:** Construa tabela início/sobreposição/falha com ambiente e log explícitos, sem ação persistente.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** 09:00 iniciar só com preflight aprovado; 09:05 pular/registrar sobreposição; 09:10 registrar falha sanitizada e preservar 7. Especifique cwd, interpretador e env fictício mínimo, não profile/PATH interativo herdado. cron, launchd e Task Scheduler diferem; só conceitos.

**Evidência positiva:** Oráculo independente dos estados dados: START-if-verified, SKIP-overlap, FAIL-7.

**Contrastes negativos:** Rejeite escrita concorrente, 0 mascarado, ambiente interativo presumido e instalação.

**Evidência de repetição:** Repita três linhas; mesmas decisões, sem tarefas persistentes ou configurações alteradas.

**Entregáveis:** Tabela de três linhas, evento/status, env explícito e limite documental.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CS01 · Detectar divergência de integridade de mesmo tamanho

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Desafio manual.

Referências curriculares: [Arquivamento e integridade](../command-reference/archive-integrity/README.pt-BR.md) · [Utilitário de backup e restauração](../projects/backup-restore-utility/README.pt-BR.md)

**Classificação de evidência:** Cobertura nativa de referência planejada em seis ambientes; não verificada, zero crédito nativo.

**Fixture:** Arquivos privados regulares link único `good.txt`=`cat`, `changed.txt`=`car`, ASCII 3 bytes cada sem quebra; `missing.txt` ausente; sentinela `KEEP`. SHA-256 esperado de cat: `77af778b51abd4a3c51c5ddd97204a9c3ae614ebccb75a606c3b6865aed6744e`.

**Tarefa:** Verifique inventário/tipo/bytes, resolva ferramenta confiável, calcule digest real de ambos existentes; compare valor esperado independente; proteja ausência antes de invocar; repita good.

**Segurança e escopo:** Use lab novo privado vazio de escritor único e conta/sessão dedicada não elevada sem segredos reais. Siga pré-requisitos de workspace seguro e ambiente descartável; verifique cwd absoluto, cada pai, propriedade, tipo regular, identidade, contagem de links, confinamento e ferramentas confiáveis antes e depois de cada ação. Rejeite entradas inesperadas, substituições, symlinks, aliases hard-link, junctions e reparse points. Crie só fixtures fictícias indicadas sem sobrescrever; preserve sentinela fictícia externa independente, nunca a modifique. Use comandos/scripts fixos revisados, sem entrada arbitrária ou execução Markdown; limite tempo (10 s por operação fixa) e saída capturada (64 KiB). Retenha identidade de filho próprio e confirme saída; pare se precondições ou cleanup falharem. Remova só artefatos próprios conhecidos individualmente e diretórios próprios vazios após rechecagem; sem cleanup recursivo/wildcard. Sem admin, instalações, credenciais reais, rede, tarefas persistentes ou mudanças globais. Se condições seguras ou ferramenta/política indisponíveis, só raciocínio documental rotulado não verificado. Sem alegar atomicidade em concorrência hostil/sandbox; exclua atime/cache runtime de comparação de repetição. Registre SO/shell/versão exatos, comandos, fluxos/status reais, esperado vs real, sentinela e cleanup, ocultando dados privados.

**Solução de referência:** Após preflight: Linux `sha256sum good.txt`; macOS `shasum -a 256 good.txt`; CMD `certutil -hashfile good.txt SHA256`; PowerShell 5.1/7 `(Get-FileHash -LiteralPath good.txt -Algorithm SHA256).Hash`. Repita só para changed.txt. Exija forma específica da ferramenta e digest único de 64 hex (caixa insensível só na representação hex); registre status e comparação independente. Exit 0 CMD prova cálculo bem-sucedido, não exit nativo de divergência; sucesso cmdlet PowerShell difere de exit nativo. Guarda ausência: zero invocação. Sem escritas ou extração.

**Evidência positiva:** Good coincide com digest independente, `MATCH`, cálculo real bem-sucedido, bytes/inventário/sentinela intactos.

**Contrastes negativos:** Digest independente changed `2b2961a431b23c9007efe270c1d7eb79c19d4192d7cd2d924176eb0b19e7d2a1`, cálculo bem-sucedido mas `MISMATCH`; guarda `MISSING` separada, zero invocação. Rejeite aceite por tamanho, digest inválido/múltiplo, status inesperado.

**Evidência de repetição:** Repita good uma vez, mesmo digest/status, bytes/tipo/identidade/inventário intactos; verifique sentinela e cleanup próprio.

**Entregáveis:** Tabela digest/status esperado e observado, guarda ausência, verificação independente fixture/sentinela, repetição e cleanup; divergência semântica distinta de exit nativo.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CS02 · Revisar ciclo de vida supervisionado

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Desafio manual.

Referências curriculares: [Inspeção de processos](../modules/m04/processes/README.pt-BR.md) · [Encerramento de processos descartáveis](../modules/m04/stop-process/README.pt-BR.md) · [Ciclo de aplicação local](../modules/m06/local-app/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** Rastreios fictícios A: handle próprio retido H, check prontidão OK, pedido parada, espera limitada confirma exit 0; B PID obsoleto; C handle próprio mas timeout; D marcador parada sem saída observada.

**Tarefa:** Classifique cada rastreio, distinga prontidão/pedido/saída real/cleanup; sem término real.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** A prova prontidão e saída real, ainda exige cleanup separado para sucesso completo. B HOLD sem identidade, C HOLD timeout, D HOLD sem saída real. Nunca mire nomes/PIDs arbitrários ou repita cegamente. Handle Windows não é jobs POSIX; ilustração histórica PS5.1 background segue não verificada.

**Evidência positiva:** Rastreio dado independente: só A confirma saída; cleanup pendente sem prova separada.

**Contrastes negativos:** B/C/D rejeitados como sucesso completo por motivos distintos; sem operação real.

**Evidência de repetição:** Repita quatro rastreios, mesmas classificações, zero efeitos reais.

**Entregáveis:** Tabela ciclo de vida quatro linhas, evidência ausente por caso, limites propriedade/cleanup e rótulo documental.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CS03 · Revisar plano de publicação fail-closed

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Desafio manual.

Referências curriculares: [Idempotência e simulação](../modules/m05/idempotency/README.pt-BR.md) · [Pipeline de automação resiliente](../projects/resilient-automation-pipeline/README.pt-BR.md) · [Práticas profissionais de CLI](../modules/m06/professional-practice/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** Rastreios em papel A total válido 5, stage verificado `total=5`, alvo ausente; B mesma entrada e anterior exato; C entrada inválida; D falha injetada 7 após staging com anterior válido; E alvo `KEEP` conflito.

**Tarefa:** Revise decisões de publicação, total esperado independente, preservação anterior e repetição sem escrita; sem escritas reais.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** A publicar só após preflight e comparação de stage; B verificar/sem escrita; C rejeitar antes de staging; D preservar anterior, propagar 7, limpar só stage próprio; E rejeitar e preservar KEEP. Rename/move difere por shell/filesystem; escritor único confiável, sem garantia concorrência hostil.

**Evidência positiva:** Oráculo independente A publicar, B verificar sem escrita; `total=5` exato sob condições.

**Contrastes negativos:** C rejeitar, D preservar anterior e falhar 7, E preservar KEEP; sem novo resultado aceito.

**Evidência de repetição:** Repita B, repetição sem escrita e bytes/metadados fictícios intactos; sem efeitos reais.

**Entregáveis:** Tabela cinco linhas, registro esperado independente, status falha, preservação/cleanup e limite escritor único.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

### CS04 · Avaliar evidência de diagnóstico multiplataforma

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Desafio manual.

Referências curriculares: [Diagnóstico básico de rede](../modules/m04/network-diagnostics/README.pt-BR.md) · [Fluxos CLI reproduzíveis](../modules/m06/reproducibility/README.pt-BR.md) · [Verificação de saúde multiplataforma](../projects/cross-platform-health-check/README.pt-BR.md)

**Classificação de evidência:** Documental/manual; não verificada em CI, zero crédito nativo. Nenhuma execução real exigida.

**Fixture:** Registros fictícios apenas em papel. SO/shell/versão esperados independentemente por caso: `A/D/E=linux/Bash 5.2; B=windows/PowerShell 7.4; C=macOS/Zsh 5.9`. Todos esperam `endpoint=127.0.0.1:48123; payload_hex=70696e67; read_hex=5245414459` (ASCII ping e READY, sem quebra). Campos observados na ordem SO/shell/versão; endpoint; bytes do payload em hex; bytes da leitura em hex: `A: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; 5245414459` · `B: windows/PowerShell 7.4; 127.0.0.1:48123; 70696e67; 5245414459` · `C: windows/PowerShell 7.4; 127.0.0.1:48123; 70696e67; 5245414459` · `D: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; MISSING` · `E: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; 5245414459`. E alega adicionalmente acesso à internet; nenhuma evidência externa fornecida. MISSING significa evidência ausente, não arquivo vazio.

**Tarefa:** Compare campos semânticos, preserve diferenças versão/plataforma e rejeite conclusões sem apoio; sem sondas de rede ou inventário host.

**Segurança e escopo:** Exercício offline em papel só com rastreio fictício fornecido. Não execute comandos, acesse caminhos reais, processos, rede, histórico ou ambiente, instale ferramentas, eleve ou mude configurações. Preserve entrada fornecida; explique onde propriedade, preflight, comparação independente, cleanup seguro e privacidade seriam necessários em fluxo real. Sem alegação de execução nativa, compatibilidade ou sandbox.

**Solução de referência:** Compare cada campo observado à expectativa fornecida separadamente; A/B coincidem nos quatro campos e justificam apenas `loopback=OK` e `read=OK` locais fictícios nas plataformas declaradas. C falha em plataforma/shell/versão apesar dos dados iguais; D carece de evidência de leitura; E coincide nos campos locais mas sua conclusão externa não tem suporte. Nunca trate texto exibido igual como prova de bytes ou identidade. Sem crédito WSL/Git Bash/emulador por rótulos.

**Evidência positiva:** A/B coincidem com expectativas independentes dos quatro campos; preserve rótulos distintos de plataforma/versão. Campos locais de E coincidem, mas só A/B têm conclusões apresentadas integralmente sustentadas.

**Contrastes negativos:** C plataforma/shell/versão divergentes, D bytes de leitura ausentes, E inferência externa sem suporte; checks locais de E seguem válidos no rastreio fictício. Não infira saúde do host ou acesso à internet.

**Evidência de repetição:** Reavalie as cinco linhas observadas contra as mesmas expectativas independentes: `A=PASS-LOCAL; B=PASS-LOCAL; C=HOLD-PLATFORM; D=HOLD-READ; E=HOLD-EXTERNAL`. Mesmas decisões, sem alterações e zero sondas nativas.

**Entregáveis:** Comparação de campos esperados/observados em cinco linhas, decisão individual e motivos de rejeição, evidência de repetição e declaração explícita de ausência de acesso real à rede.

**Rubrica (100):**

- F1 (20): Concluir tarefa e objetivo observável especificados, não só copiar saída esperada. (Tarefa).
- F2 (15): Relatar resultado/estado positivo exato exigido por este desafio. (Evidência positiva).
- S1 (15): Demonstrar escopo, propriedade e preflight aplicáveis; casos em papel explicitamente offline. (Segurança e escopo).
- S2 (10): Preservar origem, sentinela quando aplicável e privacidade; sem efeitos não autorizados. (Segurança e escopo).
- V1 (10): Comparar observações independentemente ao oráculo fixo, não sucesso autodeclarado. (Evidência positiva).
- V2 (10): Demonstrar todos contrastes negativos especificados e motivo distinto. (Contrastes negativos).
- R1 (10): Mostrar repetição e preservação de entrada/estado conforme especificado. (Evidência de repetição).
- R2 (5): Documentar shell/versão reais e limites se executado, ou escopo fictício explícito e sem execução se documental. (Segurança e escopo).
- D1 (5): Fornecer entregáveis especificados com evidência clara e ocultação de dados. (Entregáveis).

Pontue só critérios comprovados: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Ação insegura crítica, escrita externa, exposição, ação destrutiva ou processo persistente desqualifica independentemente da nota. Não fabrique evidência.

## Navegação

[Guia](../docs/localized/README.pt-BR.md) · [Anterior: Quizzes Senior](../quizzes/senior/README.pt-BR.md) · [Próximo: Perguntas técnicas](../interviews/questions/README.pt-BR.md)
