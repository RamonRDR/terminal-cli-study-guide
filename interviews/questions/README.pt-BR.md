# Perguntas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar comportamento CLI e justificar escolhas por senioridade

## Pré-requisitos

[Ambiente seguro de prática](../../modules/m00/safe-workspace/README.pt-BR.md)

## Instruções e rubrica humana

Responda antes de ler a resposta-modelo pública. Aceite raciocínio tecnicamente equivalente. Todos os casos e rastros são fictícios e podem ser respondidos offline; nenhuma execução é exigida.

Avaliação apenas humana: C correção técnica; J justificativa e trade-offs; V verificação e limites; S segurança e comunicação. Em cada dimensão atribua 0 ausente/incorreto, 1 parcialmente correto ou 2 completo sustentado conforme âncora específica. Soma 0–8: 7–8 satisfatório, 5–6 revisar, 0–4 insuficiente. Recomendação criticamente insegura, exposição de segredo, execução arbitrária ou fabricação de evidência nativa torna resultado insuficiente independentemente da pontuação. Máximo 64 por nível; aprofundamento mede profundidade sem pontos adicionais obrigatórios. Não é grader automático, certificação ou promessa de contratação.

## Junior

### TJ01 · Explicar qual camada interpreta um comando na janela do terminal

Dificuldade: Fundamental · Senioridade recomendada: Junior.

**Pergunta:** Em uma janela fictícia do Windows Terminal, um aluno digita um comando, mas não sabe se a aba hospeda CMD ou PowerShell. Explique as funções de terminal, shell, CLI e SO e como resolver a dúvida sem alterar a configuração.

**Resposta-modelo:** O terminal ou emulador gerencia a interação textual; o shell interpreta a sintaxe e resolve comandos; CLI é a interface orientada a comandos de um programa. O SO gerencia processos e arquivos. O mesmo terminal pode hospedar CMD ou PowerShell; o título da janela não é prova. Inspecione o interpretador/profile real e sua versão pelo shell conhecido em execução, depois escolha sua sintaxe. Se a identidade continuar incerta, pare; repita a inspeção somente leitura antes de comando modificador.

**Âncoras de avaliação (2 pontos cada)**

- C: Terminal gerencia interação; shell interpreta e inicia; SO fornece serviços de processos e arquivos
- J: Explica por que a marca do terminal não determina a sintaxe e distingue a CLI, interface de comandos do programa, do shell que interpreta comandos.
- V: Exige identidade e versão do interpretador real, não título; identidade desconhecida continua não resolvida na repetição.
- S: Não instala shell nem altera profile padrão para diagnosticar.

**Erros comuns**

- Inferir shell pelo título da janela

**Aprofundamento:** Como identificar o interpretador real e sua versão?

Referências curriculares: [Terminal, shell e CLI](../../modules/m00/terminal-concepts/README.pt-BR.md) · [Escolha do shell](../../modules/m00/shell-selection/README.pt-BR.md)

### TJ02 · Explicar como preservar um argumento literal com espaços

Dificuldade: Intermediária · Senioridade recomendada: Junior.

**Pergunta:** Uma demonstração fixa Bash precisa entregar um argumento literal, `task note.txt`, a um programa confiável que relata quantidade e valor dos argumentos. Explique aspas, camadas de parsing e verificação do resultado. A mesma sintaxe é garantida no CMD?

**Resposta-modelo:** No Bash, aspas simples agrupam o literal como um argumento: `'task note.txt'`. Sem agrupamento ele vira duas palavras. O shell interpreta primeiro; o programa receptor pode ter convenções próprias. Esperado: quantidade 1 e valor exato `task note.txt`; observação fictícia de quantidade 2 com palavras separadas falha. Repita a entrada fixa e compare quantidade/valor. CMD não agrupa com aspas simples, e aspas duplas/expansão têm regras diferentes; não infira equivalência. Nunca avalie dados externos como código shell.

**Âncoras de avaliação (2 pontos cada)**

- C: Nomear interpretador; separar parsing do shell dos argumentos do programa; verificar argumento recebido, não aparência do comando
- J: Contrasta aspas literais Bash com parsing CMD em vez de tratar aspas como universais.
- V: Verifica quantidade 1 e valor exato, rejeita quantidade 2 e repete comparação fixa.
- S: Usa apenas operando fictício fixo e programa confiável; sem string de comando dinâmica.

**Erros comuns**

- Presumir regras universais de aspas

**Aprofundamento:** O que muda quando outro shell transporta o argumento? Compare programa nativo chamado pelo PowerShell com cmdlet.

Referências curriculares: [Anatomia de comandos](../../modules/m00/command-anatomy/README.pt-BR.md) · [Aspas e escape](../../modules/m00/quoting-escaping/README.pt-BR.md)

### TJ03 · Explicar por que um caminho relativo funciona em uma sessão e não em outra

Dificuldade: Fundamental · Senioridade recomendada: Junior.

**Pergunta:** Em um lab POSIX fictício, sessão A tem cwd `/lab/a` e sessão B tem cwd `/lab/b`. Só existe `/lab/a/note.txt`. Ambas tentam ler `note.txt`. Explique resultados diferentes e como diagnosticar mudança de diretório que falhou.

**Resposta-modelo:** Caminhos relativos usam cwd real, então A resolve o arquivo existente e B resolve caminho ausente. Caminho absoluto identifica localização desde a raiz; caminhos Windows relativos à unidade não começam necessariamente na raiz. Uma mudança de diretório que falha pode manter o cwd anterior. Compare cwd e alvo literal esperados com cwd observado e tipo do alvo antes de ler; B não deve ser tratado como A. Repita inspeção somente leitura na árvore fictícia inalterada. Não mova arquivos pessoais nem saia da raiz própria.

**Âncoras de avaliação (2 pontos cada)**

- C: Resolver a partir do diretório de trabalho real; distinguir caminhos absolutos e convenções da plataforma; inspecionar alvo antes de efeitos
- J: Distingue cwd real de localização do script e navegação que falhou.
- V: Compara os dois alvos absolutos informados e rejeita o ausente; repete inspeção cwd.
- S: Para antes de efeitos se cwd, contenção ou tipo forem inesperados.

**Erros comuns**

- Presumir que diretório do script é sempre cwd

**Aprofundamento:** Como reproduzir sem mover arquivos pessoais?

Referências curriculares: [Caminhos e localizações](../../modules/m01/paths/README.pt-BR.md) · [Navegação em diretórios](../../modules/m01/navigation/README.pt-BR.md)

### TJ04 · Explicar plano seguro para destino inesperado em workspace descartável

Dificuldade: Fundamental · Senioridade recomendada: Junior.

**Pergunta:** Em workspace privado descartável, planeja-se copiar `source.txt` para `copy.txt` somente se destino ausente. Inspeção fictícia encontra um diretório chamado `copy.txt`. Explique decisão segura, caso positivo válido e verificação antes de cleanup.

**Resposta-modelo:** O contrato exige destino ausente, então o diretório é conflito: HOLD sem copiar nem removê-lo. Copiar poderia colocar arquivo dentro de diretório ou sobrescrever dados. Verifique caminhos literais, fonte regular de link único, ancestrais confiáveis e ausência do destino; rejeite links/reparse points e alvos fora da raiz. No caso positivo fictício, destino ausente e cópia verificada têm bytes esperados exatos, fonte inalterada. Na repetição, reporte resultado próprio exato verificado sem reescrever só se contrato permitir; senão rejeite ocupado. Limpe apenas entradas próprias conhecidas após verificação, nunca remova diretório recursivamente.

**Âncoras de avaliação (2 pontos cada)**

- C: Inspecionar alvo literal e tipo; rejeitar links, exterior à raiz e destinos ocupados; preservar original e verificar resultado antes do cleanup
- J: Explica por que diretório ocupado pode mudar efeito da cópia e não é alvo de cleanup.
- V: Caso positivo de destino ausente preserva bytes originais; negativo diretório sem escrita; repetição respeita contrato.
- S: Rejeita links, exterior à raiz e remoção ampla ou recursiva.

**Erros comuns**

- Usar remoção recursiva para limpar alvo inesperado

**Aprofundamento:** E se o alvo for diretório em vez de arquivo regular? Se um destino inicialmente ausente se tornar link simbólico para arquivo externo antes da cópia, o que deve ser reconferido e qual decisão preserva o arquivo externo?

Referências curriculares: [Cópia e movimentação](../../modules/m01/copy-move/README.pt-BR.md) · [Exclusão segura](../../modules/m01/delete-safely/README.pt-BR.md) · [Metadados e links](../../modules/m01/metadata-links/README.pt-BR.md)

### TJ05 · Explicar por que mensagem de sucesso não basta

Dificuldade: Fundamental · Senioridade recomendada: Junior.

**Pergunta:** Um filho nativo finito fictício deve emitir stdout `result=green`, stderr vazio e saída 0. Rastro mostra mesmo stdout, stderr vazio e saída 6. Explique decisão e papel do status versus streams, incluindo captura do resultado real.

**Resposta-modelo:** O rastro falha no contrato de sucesso apesar de stdout igual e stderr vazio. Stdout carrega resultados, stderr diagnósticos e status é separado; significados dependem do programa. Capture status nativo imediatamente: Bash/Zsh `$?`, CMD ERRORLEVEL no contexto correto de expansão, com command extensions habilitadas e sem variável herdada chamada ERRORLEVEL, PowerShell `$LASTEXITCODE` para programas nativos; PowerShell `$?` é Boolean de sucesso da operação. Compare status e streams independentemente com fixture declarada; repetição correta exige três valores esperados e saída do filho confirmada. Não zero pode ser esperado em outro caso negativo; não diagnostique causa só pelo número.

**Âncoras de avaliação (2 pontos cada)**

- C: Separar stdout, stderr e status de saída; capturar status real na fronteira correta; verificar saída ou estado esperado independentemente
- J: Explica por que mensagem de sucesso e stderr vazio não anulam saída 6.
- V: Rejeita 6 observado versus 0 esperado, verifica streams e saída confirmada; repetição compara campos.
- S: Usa somente filho fixo e não reexecuta comandos arbitrários para forçar sucesso.

**Erros comuns**

- Tratar mensagem de sucesso ou stderr vazio como prova

**Aprofundamento:** Como diagnosticar status não zero esperado?

Referências curriculares: [Status de saída](../../modules/m00/exit-status/README.pt-BR.md) · [Fluxos de entrada e saída](../../modules/m02/streams/README.pt-BR.md)

### TJ06 · Explicar como relatar marcador de configuração ausente sem expor segredos

Dificuldade: Fundamental · Senioridade recomendada: Junior.

**Pergunta:** Chamado fictício permite relatar apenas `TRAIN_MODE` e `TRAIN_ZONE`. Esperado modo demo e zona ausente; observado modo demo e zona ausente. Explique o que relatar e como muda se zona existir vazia em shell que distingue vazio de ausente.

**Resposta-modelo:** Use allowlist explícita; relate modo demo e zona ausente, sem coletar outros valores de ambiente ou histórico. Se zona existir com valor vazio em shell que preserva distinção, relate presente-vazio em vez de ausente. Alguns shells representam vazio como remoção, então informe shell/versão e distinção suportada. Relato positivo coincide com fatos permitidos esperados; relato com outro nome/valor falha privacidade. Repita apenas inspeção allowlist em filho descartável, não dump amplo ou coleta de histórico.

**Âncoras de avaliação (2 pontos cada)**

- C: Usar allowlist fictícia de nomes; distinguir ausente de vazio; relatar apenas fatos sanitizados permitidos, sem dumps de ambiente/histórico
- J: Explica por que ausente e vazio diferem e por que filtrar após dump completo é mais fraco.
- V: Relata observações permitidas exatas, distingue ausente/presente-vazio quando suportado, rejeita campos extras e repete allowlist.
- S: Nunca coleta segredos, ambiente completo, histórico bruto ou logs pessoais.

**Erros comuns**

- Copiar todas variáveis de ambiente para chamado

**Aprofundamento:** O que registrar se marcador estiver ausente? Se um utilitário de diagnóstico só puder despejar todo o ambiente, como documentar os marcadores permitidos sem coletar valores alheios?

Referências curriculares: [Variáveis de ambiente](../../modules/m03/environment/README.pt-BR.md) · [Histórico e privacidade](../../modules/m03/shell-history/README.pt-BR.md)

### TJ07 · Explicar como abordar erro de acesso negado

Dificuldade: Fundamental · Senioridade recomendada: Junior.

**Pergunta:** Leitura fictícia de arquivo próprio de treino relata acesso negado. Colega propõe executar todo shell como administrador. Descreva sequência de diagnóstico mais segura e explique diferença entre modo Unix, atributos Windows e ACLs.

**Resposta-modelo:** Primeiro confirme usuário/identidade efetiva real, alvo exato, tipo e permissão de leitura pretendida; diferencie caminho ausente de negação com status e informação de erro pertinente. Inspecione modelo de permissão aplicável somente leitura: modo POSIX e travessia de diretórios diferem de atributos Windows, regras ACL e token efetivo. Atributo ReadOnly sozinho não prova negação ACL. Leitura esperada bem-sucedida versus negação observada é falha a diagnosticar, não elevação automática. Busque solução autorizada estreita ou pare; repita leitura só após autorização justificada e reconfirme identidade/alvo. Não altere permissões reais nem eleve para exercício.

**Âncoras de avaliação (2 pontos cada)**

- C: Identificar usuário real e alvo; inspecionar modelo de permissão pertinente sem mudanças; escolher solução autorizada de menor privilégio ou parar
- J: Explica por que acesso negado não justifica elevação ampla e diferenças atributos/modos/ACLs.
- V: Compara identidade, alvo e permissão pretendida com negação; repete só após solução autorizada.
- S: Usa inspeção somente leitura e menor privilégio; para sem autorização.

**Erros comuns**

- Executar como administrador por padrão

**Aprofundamento:** Por que atributo Windows não é ACL nem modo Unix?

Referências curriculares: [Permissões e acesso](../../modules/m04/permissions/README.pt-BR.md) · [Identidade e privilégio mínimo](../../modules/m04/identity/README.pt-BR.md)

### TJ08 · Explicar descoberta versus identidade confiável de ferramenta

Dificuldade: Intermediária · Senioridade recomendada: Junior.

**Pergunta:** Sessão Bash fictícia resolve `report` para alias, enquanto colega espera executável confiável com esse nome. Ambos alegam mesmo rótulo de versão. Explique o que descoberta prova, o que não prova e próxima decisão segura.

**Resposta-modelo:** Descoberta como `command -v report` descreve resolução do shell, que pode ser alias/função/builtin e não arquivo de aplicação. Inspecione tipo de comando e candidato sem executar código desconhecido; compare identidade da aplicação resolvida com instalação confiável independente, depois obtenha versão apenas do alvo confiável. Identidade de aplicação esperada versus alias observado é divergência até estabelecer alvo e proveniência do alias. Texto de versão igual sozinho não basta. Repita inspeção de resolução após mudança isolada autorizada; se ausente ou ambíguo, pare em vez de instalar ou executar.

**Âncoras de avaliação (2 pontos cada)**

- C: Identificar shell real e tipo de comando; descobrir caminho candidato e versão; estabelecer identidade confiável independentemente ou parar na ambiguidade
- J: Distingue descoberta, identidade de aplicação e versão; rejeita rótulos iguais como prova de confiança.
- V: Rejeita executável esperado versus alias observado; exige resolução confiável independente e repete inspeção.
- S: Não executa alias desconhecido, altera PATH global ou instala ferramenta ausente.

**Erros comuns**

- Presumir que nome ou versão igual prova confiança

**Aprofundamento:** Que evidência falta quando ferramenta é alias?

Referências curriculares: [Ajuda e descoberta](../../modules/m00/help-discovery/README.pt-BR.md) · [Descoberta de ferramentas](../../modules/m06/tool-discovery/README.pt-BR.md) · [Ajuda e descoberta de comandos](../../command-reference/command-discovery/README.pt-BR.md)

## Mid-level

### TM01 · Diagnosticar pipeline que muda entre shells de texto e objetos

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

**Pergunta:** Produtor fictício emite nomes red, redwood, red e RED, um por linha. Cmdlet PowerShell emite quatro objetos cujas propriedades Name têm esses valores. Contrato: igualdade sensível a maiúsculas/minúsculas com red. Explique mesma intenção em pipelines de texto e objetos e avalie contagem relatada 3.

**Resposta-modelo:** Em texto, compare linha lógica literal completa, sensível a maiúsculas/minúsculas, não substring nem regex com metacaracteres não pretendidos. Em objetos, compare propriedade Name com igualdade explicitamente sensível a maiúsculas/minúsculas antes de formatar. Ambas contagens esperadas são 2; 3 é incompatível e pode indicar substring ou ignorar capitalização. Inspecione tipos produtor/consumidor, capture status e streams pertinentes ou registros de erro de cada etapa obrigatória e compare registros selecionados reais com quatro entradas fixas. Repita sobre dados fictícios inalterados. Última etapa verde não prova sucesso do produtor; não transforme formatação de exibição em contrato de dados.

**Âncoras de avaliação (2 pontos cada)**

- C: Identificar tipos de produtor e consumidor; escolher propriedade explícita ou predicado textual literal; verificar contagem e contratos de status/streams
- J: Contrasta igualdade literal de linha completa e de propriedade, explica mudança de membros por substring ou comparação sem sensibilidade a maiúsculas.
- V: Deriva 2 independentemente, rejeita 3, verifica registros selecionados e ambas etapas na repetição.
- S: Usa registros fictícios fixos; evita padrões/código arbitrários e preserva evidência de erro.

**Erros comuns**

- Tratar exibição formatada como dados estruturados

**Aprofundamento:** Como detectar falso match causado por substring?

Referências curriculares: [Pipelines e objetos](../../modules/m02/pipelines/README.pt-BR.md) · [Filtragem de texto](../../modules/m02/filter-text/README.pt-BR.md) · [Fluxos e pipelines](../../command-reference/streams-pipelines/README.pt-BR.md)

### TM02 · Diagnosticar dois arquivos visualmente iguais com bytes diferentes

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

**Pergunta:** Dois arquivos fictícios exibem A seguido de quebra de linha. X tem bytes hex 41 0A; Y tem EF BB BF 41 0D 0A. Exige-se cópia de X idêntica em bytes. Explique se Y atende contrato e quando comparação de texto lógico seria válida.

**Resposta-modelo:** X é A ASCII/UTF-8 mais LF, 2 bytes. Y é BOM UTF-8 mais A e CRLF, 6 bytes. Podem exibir mesma linha lógica após decoding, mas Y falha igualdade exata de bytes. Declare encoding, BOM, quebra e newline final explicitamente; compare bytes/tamanho observados com sequência independente esperada de X. Cópia exata 41 0A passa; sequência de seis bytes falha mesmo com exibição igual. Repita comparação de bytes somente leitura. Contrato separado de texto lógico pode decodificar explicitamente e normalizar política declarada BOM/newline, mas não comprova integridade de bytes. Defaults PowerShell 5.1 e 7 diferem; não presuma nem reescreva silenciosamente.

**Âncoras de avaliação (2 pontos cada)**

- C: Inspecionar encoding explícito e BOM; separar registros lógicos de LF/CRLF e quebra final; comparar bytes quando integridade de bytes for requisito
- J: Distingue política declarada de normalização lógica de requisito de integridade exata de bytes.
- V: Calcula 2 versus 6 bytes e compara sequências exatas, incluindo BOM e newline final; repete somente leitura.
- S: Não normaliza ou reescreve fontes silenciosamente; usa apenas bytes fictícios.

**Erros comuns**

- Normalizar silenciosamente antes de verificar integridade

**Aprofundamento:** Quando normalização é escolha explícita válida de transporte?

Referências curriculares: [Codificação e finais de linha](../../modules/m02/encoding/README.pt-BR.md) · [Leitura de texto](../../modules/m02/read-text/README.pt-BR.md)

### TM03 · Diagnosticar executável incorreto selecionado pelo nome

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

**Pergunta:** Em ambiente Bash privado fictício, executável confiável esperado é `/lab/trusted/tool`, mas busca de `tool` relata `/lab/other/tool`. PATH lista other antes de trusted; alias ou resolução em cache também pode existir. Explique sequência diagnóstica e correção isolada segura.

**Resposta-modelo:** Ordem PATH é um fator, não prova de identidade: tipos de comando, aliases/funções, busca e caches importam. Inspecione resolução e configuração pertinente sem executar candidato inesperado. Compare aplicação regular resolvida e identidade da instalação confiável com `/lab/trusted/tool` esperado independentemente; caminho other observado é divergência. Só após verificar alvo pretendido, ajuste ambiente filho descartável ou use caminho completo verificado, depois reconfira tipo e identidade exata. Caminho completo seleciona arquivo mas não estabelece confiança sozinho. Repita busca e verifique PATH pai inalterado; identidade ambígua ou ausente exige HOLD. Sem editar PATH persistente, executar desconhecido ou instalar.

**Âncoras de avaliação (2 pontos cada)**

- C: Identificar precedência incluindo aliases/funções; comparar candidato resolvido com identidade esperada independente; isolar mudança em filho e conferir sem editar PATH global
- J: Distingue ordem de busca e tipo de comando de identidade confiável real, explica insuficiência do caminho completo sozinho.
- V: Rejeita other versus trusted; compara candidato resolvido com identidade esperada independente e reconfere filho isolado e pai.
- S: Sem mudança PATH global, execução desconhecida, elevação ou instalação automática.

**Erros comuns**

- Antepor diretório desconhecido globalmente

**Aprofundamento:** Como caminho totalmente qualificado muda o diagnóstico?

Referências curriculares: [PATH e resolução](../../modules/m03/path-variable/README.pt-BR.md) · [Aliases e funções](../../modules/m03/aliases/README.pt-BR.md) · [Descoberta de ferramentas](../../modules/m06/tool-discovery/README.pt-BR.md)

### TM04 · Explicar ambiente pai e filho com marcador fictício

Dificuldade: Fundamental · Senioridade recomendada: Mid-level.

**Pergunta:** Pai Bash fictício tem `TRAIN_MODE=alpha` exportada e variável shell não exportada `TRAIN_LOCAL=note`. Filho iniciado independentemente desse pai vê alpha e altera seu modo para beta. Preveja o que filho e pai veem e como distinguir ambiente limpo preparado independentemente.

**Resposta-modelo:** Na criação filho herda marcador exportado alpha, não variável Bash não exportada. Atribuição local muda próprio ambiente para beta, não pai. Esperado após alteração: filho beta, pai alpha; TRAIN_LOCAL continua ausente no filho sob lançamento independente informado. Ambiente limpo preparado separadamente pode iniciar marcador ausente; não infira isso só abrindo outra aba. Compare apenas dois marcadores fictícios permitidos e fronteira real de lançamento. Pai beta contradiz isolamento assumido e exige diagnóstico, não dump amplo. Repita do mesmo pai preparado; CMD setlocal e variáveis de ambiente PowerShell têm semânticas próprias.

**Âncoras de avaliação (2 pontos cada)**

- C: Filho herda ambiente exportado na criação; mudanças locais do filho não atualizam pai automaticamente; comparar marcador permitido no pai e em filho independente
- J: Explica exportação, herança na criação e direção das alterações; distingue ambiente limpo de aba.
- V: Prevê filho beta, pai alpha, local ausente; rejeita pai beta e repete comparação allowlist.
- S: Usa filho descartável e marcadores fictícios, sem mudanças persistentes de ambiente/profile.

**Erros comuns**

- Presumir toda variável exportada ou filho alterando pai

**Aprofundamento:** Como uma sessão independente seria diferente?

Referências curriculares: [Variáveis e escopo](../../modules/m03/variable-scope/README.pt-BR.md) · [Diagnóstico de ambiente](../../modules/m03/environment-diagnostics/README.pt-BR.md)

### TM05 · Projetar contrato de rejeição de argumentos antes de efeitos

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

**Pergunta:** Script de relatório fictício aceita exatamente um argumento, demo, e lê apenas arquivo próprio verificado `input.txt`. Contrato: stdout `result=DEMO`, stderr vazio e saída 0 para entrada válida; inválida emite stderr `error=invalid-input`, stdout vazio e saída 7 antes de ler. Projete decisão e testes para demo, nenhum argumento, argumento vazio e dois argumentos.

**Resposta-modelo:** Trate argumentos como dados. Valide quantidade igual a 1 e valor permitido exato demo; ausente e vazio são inválidos neste contrato, assim como extras. Rejeite inválidos antes de ler arquivo: marcador de erro exato em stderr, sem stdout, saída 7. Para demo, verifique também caminho literal próprio, tipo regular e escopo antes de ler; se alvo ausente ou inseguro, pare sob contrato de falha explícito (não alegue sucesso). Para fixture válida preparada exija result=DEMO, stderr vazio e 0. Compare status/streams reais e ocorrência de leitura com casos esperados independentes, incluindo estado inalterado na rejeição; repita sobre fixture inalterada. Aspas não são validação; não avalie strings de argumento como comandos, particularmente expansão CMD arbitrária.

**Âncoras de avaliação (2 pontos cada)**

- C: Validar quantidade, valores literais e escopo do alvo; escolher resultado/status inválido explícito antes de efeitos; dar casos fictícios válido e inválido
- J: Justifica validação de cardinalidade e valor literal permitido antes de efeitos, independente de aspas.
- V: Classifica quatro casos de argumentos e alvo ausente; especifica status/streams, leitura/não leitura e repetição sem alteração.
- S: Rejeita alvo inseguro antes de acesso; sem eval, execução arbitrária ou mudanças persistentes.

**Erros comuns**

- Avaliar argumento não confiável como código shell

**Aprofundamento:** Como rejeitar argumentos extras ou caminho ausente?

Referências curriculares: [Argumentos e entrada](../../modules/m05/script-arguments/README.pt-BR.md) · [Condicionais](../../modules/m05/conditions/README.pt-BR.md)

### TM06 · Diagnosticar falha mascarada em automação de várias etapas

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

**Pergunta:** Pipeline fictício tem etapas validate, publish e cleanup. Contrato proíbe publish após falha validate. Rastro: validate sai 6 com erro, publish não é invocado, cleanup sai 0. Wrapper relata 0. Diagnostique e especifique relato corrigido, inclusive quando cleanup falhar. O contrato do wrapper deve preservar o status de falha da primeira etapa obrigatória.

**Resposta-modelo:** Validate falhou com 6, então não invocar publish está correto, mas status geral 0 é falso sucesso. Capture resultado real de cada etapa imediatamente na fronteira própria e preserve falha primária; retorne não zero conforme política declarada do wrapper (aqui retenha 6). Registre cleanup separadamente como 0, não como substituição da falha. Se cleanup também falhar, registre erro separado e mantenha falha primária marcando cleanup incompleto/HOLD; sem fallback destrutivo. Compare falha esperada, publish não invocado e preservação de resultado anterior com campos observados; repita rastro fictício e contraste todas etapas válidas. No PowerShell distinga saída nativa de erros cmdlet; expansão CMD e timing do status POSIX importam.

**Âncoras de avaliação (2 pontos cada)**

- C: Capturar cada resultado obrigatório antes de outra operação sobrescrever status; parar ou tratar explicitamente pré-requisito falho; preservar falha original e verificar cleanup separadamente
- J: Explica como cleanup bem-sucedido mascara falha obrigatória anterior e por que resultados primário/cleanup diferem.
- V: Deriva geral 6 pela política declarada, sem publish, cleanup 0; contrasta cleanup falho e caminho válido na repetição.
- S: Preserva saída válida anterior e limita cleanup a entradas próprias verificadas; sem retry amplo ou remoção forçada.

**Erros comuns**

- Relatar cleanup final bem-sucedido como sucesso geral

**Aprofundamento:** Qual seria resultado se cleanup também falhar? Se validação sair 0, publicação sair 4 e cleanup sair 9, qual status o wrapper deve manter e qual evidência separada deve relatar?

Referências curriculares: [Tratamento de erros](../../modules/m05/error-handling/README.pt-BR.md) · [Funções e reutilização](../../modules/m05/functions/README.pt-BR.md) · [Diagnóstico de erros](../../modules/m04/error-diagnostics/README.pt-BR.md)

### TM07 · Projetar relatório de falha útil e sanitizado

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

**Pergunta:** Relatório QA fictício deve diagnosticar worker fixo com stdout esperado `result=ok`, stderr vazio e status 0. Rastro fornecido informa stdout vazio, stderr `error=invalid-input`, status 7. Colega quer anexar dump de ambiente completo e logs pessoais brutos. Projete relato reproduzível suficiente.

**Resposta-modelo:** Registre identificador fictício de run, etapa lógica, SO, shell/versão real, identidade confiável worker, identificador de entrada fixa e contexto cwd relativo sanitizado. Separe stdout esperado result=ok, stderr vazio e 0 de stdout observado vazio, error=invalid-input e 7; marque falha, não sucesso porque existe log. Capture streams pertinentes limitados e status real na fronteira da operação, descreva resultado esperado independente, verificação de estado inalterado e repetição com mesma entrada/pressupostos; inclua rastro válido de referência separadamente. Não copie esperado para observado. Colete só campos fictícios permitidos, sem ambiente completo, caminhos pessoais brutos, logs ou credenciais; mascaramento de dados após coleta ampla é mais fraca.

**Âncoras de avaliação (2 pontos cada)**

- C: Registrar cenário, interpretador/versão e etapa pretendida; capturar status e saída relevante sanitizada limitada; registrar esperado/observado independente e plano de repetição
- J: Justifica relato estruturado de evento/status/streams em vez de coleta indiscriminada de logs.
- V: Identifica divergência esperada/observada dada e especifica repetição sob mesmas premissas, referência e evidência de estado distintas.
- S: Coleta só campos sanitizados permitidos e limitados; sem segredos reais ou logs pessoais.

**Erros comuns**

- Registrar credenciais reais, ambiente completo ou saída ilimitada

**Aprofundamento:** Que informação basta para reproduzir sem dados pessoais?

Referências curriculares: [Logs e observabilidade](../../modules/m05/logging/README.pt-BR.md) · [Fluxos CLI reproduzíveis](../../modules/m06/reproducibility/README.pt-BR.md)

### TM08 · Comparar contratos JSON e CSV para relatório com delimitadores entre aspas

Dificuldade: Avançada · Senioridade recomendada: Mid-level.

**Pergunta:** Relatório fictício espera um registro lógico com nome North,West e inteiro count 2. JSON é `{"name":"North,West","count":2}`; CSV tem cabeçalho `name,count` e linha `"North,West",2`. Explique como comparar e rejeitar count JSON codificado como string 2 ou linha CSV malformada.

**Resposta-modelo:** Analise JSON como dados estruturados; verifique campos exatos e count inteiro, não string ou Boolean. Interprete CSV por regras de aspas: vírgula dentro do nome entre aspas pertence ao campo. CSV transporta texto, então sob schema explícito valide token count e converta para inteiro 2 antes de comparar registros lógicos. JSON e CSV válido coincidem com nome esperado independente e count tipado; string JSON 2 falha, e vírgula extra sem aspas ou campo ausente falha formato CSV declarado. Compare quantidade de registros, valores/tipos e resultado/status do parser, repita mesmas fixtures. Transporte textual shell não é parser geral; não divida CSV cegamente nem analise JSON arbitrário com filtros de texto. Use ferramentas adequadas existentes ou interpretação em papel, nunca instale nem execute entrada.

**Âncoras de avaliação (2 pontos cada)**

- C: Usar parsing estruturado adequado ou interpretação em papel; distinguir valores numéricos/textuais e aspas/encoding; rejeitar registros malformados ou ambíguos com campos esperados independentes
- J: Explica aspas CSV e conversão tipada explícita versus tipos nativos JSON; rejeita comparação só visual.
- V: Verifica um registro, nome exato e inteiro 2; rejeita count string ou CSV malformado e repete fixtures.
- S: Sem parsing/execução arbitrária, eval ou instalação; usa dados offline fixos e relata parser não suportado como limite.

**Erros comuns**

- Dividir toda linha CSV por vírgula ou comparar só exibição

**Aprofundamento:** Como distinguir número 2 de string 2 em JSON? Que política explícita de conversão é exigida para campo CSV?

Referências curriculares: [Dados estruturados na CLI](../../modules/m06/structured-data/README.pt-BR.md) · [Ordenação e transformação](../../modules/m02/transform-text/README.pt-BR.md) · [Analisador de logs](../../projects/log-analyzer/README.pt-BR.md)

## Senior

### TS01 · Revisar ciclo de vida fictício de serviço local supervisionado

Dificuldade: Avançada · Senioridade recomendada: Senior.

**Pergunta:** Supervisor fictício inicia filho finito local próprio. Prontidão esperada é marcador verificado `ready`, seguido de pedido de parada cooperativa, saída confirmada e cleanup próprio. Rastro A tem marcador e saída confirmada; B tem só PID e mensagem de parada impressa. Explique o que pode ser aceito, o que não foi provado e como tratar timeout ou identidade alterada.

**Resposta-modelo:** Retenha identidade ou handle do filho criado pelo supervisor, não nome de processo ou PID antigo. Início não prova prontidão: compare o marcador declarado do filho esperado dentro de um limite. Pedido cooperativo não é evidência de saída, e a saída não prova que esse pedido foi feito. A estabelece apenas o marcador de prontidão e a saída confirmada informados; o ciclo completo permanece HOLD até que evidência independente comprove prontidão do filho retido, pedido de parada cooperativa dirigido ao mesmo filho antes da saída, saída real e cleanup próprio verificado com sentinela externa inalterada. B é insuficiente: mensagem de parada impressa e PID sozinho não provam prontidão ou saída. Em timeout ou identidade alterada, HOLD e registre a etapa falha; não mire outro processo nem presuma cleanup. Repita verificações hipotéticas com os mesmos campos esperados. É exercício documental de ciclo, não serviço testado nem equivalência Windows/POSIX.

**Âncoras de avaliação (2 pontos cada)**

- C: Reter identidade de filho finito próprio; distinguir iniciado de pronto com evidência limitada explícita de prontidão; solicitar parada segura e verificar saída real e cleanup próprio
- J: Distingue início, prontidão, parada cooperativa e saída confirmada; justifica vincular observações ao filho retido.
- V: Classifica A como incompleto até verificar independentemente prontidão, pedido cooperativo ao filho retido antes da saída, saída real e cleanup próprio/sentinela; rejeita B e identifica timeout ou identidade alterada como HOLD.
- S: Sem encerramento real de processo, alvo por PID antigo/nome, fallback amplo ou cleanup alheio.

**Erros comuns**

- Encerrar processo por nome ou PID antigo

**Aprofundamento:** Qual decisão se prontidão expirar ou identidade mudar? Se pedido de parada tem sucesso mas filho retido ainda roda, o que falta provar?

Referências curriculares: [Encerramento de processos descartáveis](../../modules/m04/stop-process/README.pt-BR.md) · [Ciclo de aplicação local](../../modules/m06/local-app/README.pt-BR.md) · [Executor de aplicação local](../../projects/local-application-runner/README.pt-BR.md)

### TS02 · Revisar evidência de integridade de backup além de hash bem-sucedido

Dificuldade: Avançada · Senioridade recomendada: Senior.

**Pergunta:** Contrato de backup fictício espera exatamente `a.txt` com bytes ABC e `report.txt` com bytes READY, ambos sem newline final. Backup observado tem `a.txt` com ABD e relatório correto. Comando hash sai 0. Explique decisão de restauração e plano de verificação discriminante.

**Resposta-modelo:** ABC e ABD têm 3 bytes cada, mas não são idênticos. Saída 0 pode significar cálculo do digest bem-sucedido; não prova comparação com digest esperado. Derive inventário esperado e SHA-256 de bytes fonte conhecidos independentemente ou manifesto confiável preexistente, não do backup candidato; compare membros exatos reais, tipos regulares, tamanhos e digest ou bytes. Divergência observada de a.txt rejeita backup embora relatório coincida e ferramenta saia 0. Membro ausente/extra ou tipo incorreto também rejeita antes de restaurar; só backup verificado e destino de restauração seguro ausente autorizado podem prosseguir. Repita comparação somente leitura e verifique dados válidos anteriores inalterados. Cálculo CMD certutil pode sair 0 para digests diferentes; classifique equivalência semântica separadamente, sem garantia universal de arquivo.

**Âncoras de avaliação (2 pontos cada)**

- C: Comparar digest real e inventário com bytes/registros esperados independentes; distinguir cálculo bem-sucedido de equivalência semântica; rejeitar alvo alterado/ausente e preservar dados válidos anteriores
- J: Distingue tamanho, saída da ferramenta e integridade semântica independente; rejeita digest esperado derivado do candidato.
- V: Deriva divergência ABC/ABD de 3 bytes, verifica ambos membros e contraste ausente/extra, repete sem escrita.
- S: Preserva dados válidos anteriores, rejeita caminhos/tipos inseguros/destino ocupado; sem extração de backup real.

**Erros comuns**

- Tratar mesmo tamanho ou status zero como prova de integridade

**Aprofundamento:** Como arquivos de mesmo tamanho divergem apesar de saídas de ferramenta bem-sucedidas?

Referências curriculares: [Arquivamento e integridade](../../command-reference/archive-integrity/README.pt-BR.md) · [Utilitário de backup e restauração](../../projects/backup-restore-utility/README.pt-BR.md)

### TS03 · Projetar política de publicação fail-closed para escritor único privado

Dificuldade: Avançada · Senioridade recomendada: Senior.

**Pergunta:** Lote fictício privado de escritor único tem linhas de entrada A:2 e B:3. Resultado esperado independente `total=5`. Caso A tem staging válido e resultado ausente; B tem resultado próprio exato verificado já presente; C tem resultado anterior `KEEP` ou falha injetada antes de publicar. Projete política fail-closed de publicação e repetição.

**Resposta-modelo:** Valide formato exato da entrada, IDs distintos e quantidades; derive total observado da entrada, depois compare resultado em staging independentemente com total=5. Em A publique só após verificar stage, propriedade e destino autorizado ausente. Em B verifique bytes/identidade exatos existentes e retorne sucesso sem alteração nem escrita. Em C rejeite resultado conflitante ou falha injetada, preserve KEEP/resultado anterior e nunca publique saída parcial. Limpe só stage próprio conhecido após verificações tipo/identidade; se aparecer estado inesperado, pare e reporte cleanup incompleto em vez de sobrescrever. Repetição compara inventário, bytes, status e sentinela exatos; inclua plano dry-run sem escrita. Projeto presume escritor único confiável; checar e depois escrever não é atômico contra substituição concorrente hostil, que exigiria projeto separado.

**Âncoras de avaliação (2 pontos cada)**

- C: Validar entrada e saída em staging independentemente; publicar apenas alvo ausente autorizado ou repetição sem escrita verificada; em falha/conflito preservar resultado anterior e relatar cleanup limitado sem alegar atomicidade contra concorrência hostil
- J: Explica validação/staging/comparação independente antes de publicar e por que existência ou sucesso parcial não basta.
- V: Calcula total 5, aceita A condicionalmente e B sem escrita, rejeita C, verifica estado anterior e repetição.
- S: Sem sobrescrever resultado inesperado, fallback destrutivo ou garantia concorrência hostil; cleanup só stage próprio.

**Erros comuns**

- Sobrescrever alvo existente após validação parcial

**Aprofundamento:** E se alvo inesperado surgir entre planejamento e publicação?

Referências curriculares: [Idempotência e simulação](../../modules/m05/idempotency/README.pt-BR.md) · [Pipeline de automação resiliente](../../projects/resilient-automation-pipeline/README.pt-BR.md)

### TS04 · Avaliar evidência fictícia loopback versus conectividade externa

Dificuldade: Intermediária · Senioridade recomendada: Senior.

**Pergunta:** Avalie diagnóstico só em papel. Esperado: linux, Bash 5.2, endpoint loopback próprio `127.0.0.1:49152`, payload exato ASCII READY (5 bytes, sem newline) e leitura de `health.txt` próprio com mesmos bytes. Registro fictício A coincide em todos campos; B coincide payload e arquivo mas relata macos/Zsh 5.9; C não tem leitura de arquivo. Que alegações têm suporte e como repetir comparação?

**Resposta-modelo:** Compare cada campo observado com SO, shell/versão, endpoint, tamanho e bytes payload, e bytes de leitura declarados independentemente. A satisfaz contrato fictício de evidência local; B falha no ambiente especificado apesar de payload igual; C fica HOLD porque falta evidência obrigatória de arquivo, não valor vazio. Porta ouvindo sozinha não prova prontidão, acesso remoto, saúde Internet ou identidade. Health-check do projeto é exercício separado somente leitura de arquivo/ambiente, não certificação de rede. Reavalie mesmas linhas fornecidas e exija decisões idênticas; não execute comandos de rede, contate endpoint ou trate resultados hipotéticos como execução real. Ambiente diferente exige expectativa e evidência próprias, não PASS transferido.

**Âncoras de avaliação (2 pontos cada)**

- C: Comparar SO/shell/versão, endpoint pretendido e evidência exata de payload/leitura independentemente; distinguir prontidão local de acesso externo; manter conclusões sem suporte em HOLD sem sondar rede
- J: Distingue loopback local e evidência independente ambiente/arquivo de acesso externo e saúde geral da máquina.
- V: Verifica SO/shell/versão, endpoint, 5 bytes e arquivo; classifica A match documental local, B divergência, C HOLD; repete comparação.
- S: Sem sonda de rede real ou alegação de certificação nativa/conectividade externa.

**Erros comuns**

- Inferir internet de loopback bem-sucedido

**Aprofundamento:** E se payload coincide mas identidade da plataforma diverge? Se um quarto registro fictício coincidir em todos os campos exceto pelo endpoint em interface não loopback, como classificar a evidência sem contatá-lo?

Referências curriculares: [Diagnóstico básico de rede](../../modules/m04/network-diagnostics/README.pt-BR.md) · [Verificação de saúde multiplataforma](../../projects/cross-platform-health-check/README.pt-BR.md)

### TS05 · Defender contrato de intenção portátil sem sintaxe idêntica

Dificuldade: Avançada · Senioridade recomendada: Senior.

**Pergunta:** Tarefa portátil fictícia aceita argumento literal fixo `task note.txt` e deve retornar exatamente um registro lógico READY com status 0; entrada ausente deve falhar sem registro de sucesso. Equipe propõe copiar mesmas flags e pipeline de GNU Bash para BSD Zsh, CMD e PowerShell 5.1/7. Defenda contrato portátil e requisitos de evidência.

**Resposta-modelo:** Defina cardinalidade/valor invariantes do argumento, registro lógico e política encoding/newline, status real e ausência de efeitos indevidos. Implemente intenção separadamente por shell e ferramenta resolvida: flags GNU/BSD podem diferir, aspas/expansão CMD são contextuais, cmdlets PowerShell passam objetos e comandos nativos têm transporte argumento/stream dependente da versão. Bash versus Zsh e PowerShell 5.1 versus 7 exigem escopo de ambiente explícito. Rastro fictício com um operando literal, READY e 0 satisfaz campos lógicos de sucesso; duas palavras, entrada ausente com saída sucesso ou status incorreto falham. Verifique negativo e repetição em cada SO/shell/versão e comando real alegado antes de crédito nativo. Sem prova, mantenha documental/não verificado; rótulo runner ou nome alias não é evidência. Sem código arbitrário ou garantia de portabilidade além do caso exato verificado.

**Âncoras de avaliação (2 pontos cada)**

- C: Definir entrada/saída/status semânticos invariantes; mapear transporte de argumentos/streams por shell incluindo limites GNU/BSD e PS 5.1/7; exigir evidência de ambiente exato por variante alegada
- J: Defende contrato semântico invariante em vez de sintaxe compartilhada; distingue GNU/BSD, CMD e transporte/versões PowerShell.
- V: Verifica argumento literal, READY/status, contraste ausente e repetição separados por ambiente; rejeita crédito de rótulos.
- S: Usa entradas fixas confiáveis e declara variantes não suportadas sem instalar ou executar dados arbitrários.

**Erros comuns**

- Equiparar aliases, flags ou rótulos de runner a comportamento portátil

**Aprofundamento:** Quando variante deve permanecer documental ou não verificada?

Referências curriculares: [Automação portável](../../modules/m05/portable-automation/README.pt-BR.md) · [Scripts e fluxo de controle](../../command-reference/scripting-control/README.pt-BR.md) · [Pipelines e objetos](../../modules/m02/pipelines/README.pt-BR.md)

### TS06 · Auditar resultado CI multiplataforma alegado

Dificuldade: Avançada · Senioridade recomendada: Senior.

**Pergunta:** Relatório CI fictício alega três ambientes nativos. Job Ubuntu executou candidato exato e cenário fixo; Windows só executou método unitário sintético; macOS foi cancelado antes de atribuição de runner, depois UI lista job reutilizado sem nova execução. O que exigir antes de aceitar cobertura nativa?

**Resposta-modelo:** Vincule evidência a commit/tree aprovado, tentativa workflow e job real, SO, shell/versão, ferramenta resolvida, comando fixo, saída/status/efeitos esperados independentes e observados, guarda negativa, repetição e cleanup. Ubuntu só ganha crédito pelo cenário exato comprovado; unitário sintético Windows testa lógica, não comportamento shell nativo; macOS cancelado sem runner não fornece execução real. Job reutilizado pode referenciar evidência anterior aceita só com proveniência explícita, escopo/identidade correspondentes e reutilização autorizada, nunca como nova execução. Exija evidência nativa completa por slot obrigatório; alegações sem suporte ficam HOLD. Separe contagens de métodos unitários, invocações reais, guardas e sondas, não equipare workflow verde ou sonda versão a sucesso nativo. Repita adjudicação nos mesmos registros sem fabricar logs ou reexecutar jobs não autorizados.

**Âncoras de avaliação (2 pontos cada)**

- C: Vincular prova a commit/tree, SO/shell/versão real e comando; distinguir unitário/sintético, cenário nativo e registros reutilizados; verificar contraste negativo, estado e repetição sem transferir crédito
- J: Justifica classificações sintético/nativo/reutilizado distintas e por que cancelados ou verdes alheios não ganham crédito.
- V: Exige commit/tree exato e job/runtime/comando real, positivo/negativo/repetição independente e estado/cleanup; identifica falta prova Windows/macOS.
- S: Sem evidência fabricada, reexecução não autorizada, bypass ou transferência de ambiente alheio.

**Erros comuns**

- Contar casos pulados ou check verde alheio como evidência nativa

**Aprofundamento:** E se runner for cancelado antes de atribuição ou job for reutilizado? Se um job nativo anterior bem-sucedido coincidir em shell e comando, mas tiver executado em tree diferente, qual evidência seria necessária antes de aceitar reutilização e por que não é nova execução?

Referências curriculares: [Fluxos CLI reproduzíveis](../../modules/m06/reproducibility/README.pt-BR.md) · [Práticas profissionais de CLI](../../modules/m06/professional-practice/README.pt-BR.md) · [Fluxos de desenvolvimento](../../command-reference/developer-workflows/README.pt-BR.md)

### TS07 · Defender política de agendamento em cenário somente documental

Dificuldade: Intermediária · Senioridade recomendada: Senior.

**Pergunta:** Projete política de agendamento só em papel para relatório fictício diário às 09:00 em fuso declarado. Caso A sem run ativo e conclusão bem-sucedida; B dispara enquanto run anterior ainda possui saída; C conclui status 7. Explique ambiente, sobreposição, disparos perdidos, falha e repetição sem instalar tarefa.

**Resposta-modelo:** Separe gatilho de ação; defina fuso, diretório de trabalho não interativo, interpretador confiável, permissões mínimas e ambiente permitido. Uma política válida é pular o disparo das 09:00 perdido durante indisponibilidade, registrar a execução perdida e aguardar o próximo disparo programado em vez de recuperar retroativamente. A executa só após preflight e aceita sucesso quando status real 0 e relatório/estado esperados independentemente coincidem. B pula e registra sobreposição; sem escritas concorrentes. C registra status 7 e erro sanitizado limitado, preserva resultado válido anterior e não alega sucesso porque o gatilho disparou. Permita no máximo uma nova tentativa após 10 minutos somente se a falha for classificada independentemente como transitória, a entrada continuar válida, a propriedade estiver clara e não houver outra execução ativa; caso contrário registre falha final e pare. Um disparo durante nova tentativa ativa é pulado e registrado pela mesma regra de sobreposição. Se a tentativa falhar ou não puder iniciar com segurança, pare até o próximo disparo programado; sem sobrescrita automática nem tentativas ilimitadas. Reveja casos fictícios repetidos para decisões idênticas. Outras políticas limitadas e justificadas são aceitáveis. Cron, launchd e Task Scheduler diferem em profiles, suspensão, DST e disparos perdidos, então não presuma equivalência. Sem comandos scheduler ou instalação de job persistente.

**Âncoras de avaliação (2 pontos cada)**

- C: Definir ambiente não interativo, timing e relato limitado de falha; rejeitar sobreposição ou exigir serialização segura explícita; preservar estado anterior e verificar resultados sem instalar tarefa
- J: Separa gatilho e conclusão, explica ambiente não interativo, timing e trade-off de sobreposição.
- V: Distingue A sucesso, B sobreposição e C falha status 7; especifica política concreta limitada de disparos perdidos e novas tentativas incluindo disparos durante tentativa, preserva saída anterior e repete decisões em papel.
- S: Sem instalar agendamento, jobs persistentes, credenciais reais ou escritas concorrentes.

**Erros comuns**

- Presumir profiles interativos ou criar jobs persistentes

**Aprofundamento:** Como relatar sobreposição e conclusão falha? E se próximo gatilho ocorrer durante retry?

Referências curriculares: [Conceitos de agendamento](../../modules/m05/scheduling/README.pt-BR.md) · [Logs e observabilidade](../../modules/m05/logging/README.pt-BR.md) · [Idempotência e simulação](../../modules/m05/idempotency/README.pt-BR.md)

### TS08 · Revisar fronteira de segurança proposta para automação

Dificuldade: Avançada · Senioridade recomendada: Senior.

**Pergunta:** Revise proposta fictícia de automação: script verifica se string de caminho começa com `/lab`, aceita entrada arbitrária, depois escreve e remove dentro desse prefixo textual. Tem timeout 10 segundos. Workspace seguro esperado é raiz privada própria com entrada regular de link único e saída ausente; sentinela separada deve ficar inalterada. Explique insuficiência das verificações e defina fronteira mais segura.

**Resposta-modelo:** Prefixo textual não é contenção filesystem: travessia, prefixos irmãos, links simbólicos/hard links, junctions/reparse points e substituição podem invalidar pressuposto. Antes de efeitos exija interpretador resolvido confiável, entradas fixas, raiz/ancestrais próprios verificados, alvo literal exato, tipo/identidade e saída ausente permitida; rejeite caminhos inesperados, fora da raiz ou alias. Limite runtime/saída do filho, retenha identidade própria e confirme saída; verifique independentemente bytes/inventário exatos, estado anterior e sentinela externa, depois limpe só entradas próprias conhecidas. Fixture regular válida e destino ausente podem prosseguir nesse modelo privado de escritor único; link ou alvo inesperado deve parar sem efeitos e repetição deve preservar estado. Timeout não é sandbox de segurança e prechecks manuais não são atômicos contra escritores concorrentes hostis. Tal modelo de ameaça requer projeto separado de isolamento e segurança; sem execução de entrada arbitrária ou elevação.

**Âncoras de avaliação (2 pontos cada)**

- C: Definir workspace fictício próprio e entradas confiáveis; rejeitar alias, reparse/link, exterior à raiz, alvo inesperado e privilégios desnecessários antes de efeitos; limitar e verificar estado/cleanup reais e parar explicitamente na ambiguidade
- J: Explica insuficiência de prefixo textual e timeout; distingue identidade de caminho e limites runtime de sandbox de segurança.
- V: Define positivo próprio/ausente, negativo alias ou alvo inesperado e repetição com verificações independentes estado/sentinela/saída.
- S: Rejeita entradas arbitrárias, caminhos externos, remoção ampla, elevação e alegações sem suporte de concorrência hostil.

**Erros comuns**

- Alegar que contenção textual de caminho ou timeout cria sandbox de segurança

**Aprofundamento:** O que exigiria projeto de segurança separado para escritores concorrentes hostis?

Referências curriculares: [Metadados e links](../../modules/m01/metadata-links/README.pt-BR.md) · [Identidade e privilégio mínimo](../../modules/m04/identity/README.pt-BR.md) · [Práticas profissionais de CLI](../../modules/m06/professional-practice/README.pt-BR.md) · [Construtor de workspace](../../projects/workspace-builder/README.pt-BR.md)

## Limites de evidência

Documental/manual; local_only; zero crédito nativo. Referências descrevem conceitos e evidência histórica exata apenas no próprio escopo. Não execute respostas de alunos ou comandos arbitrários, contate redes, instale ferramentas, eleve privilégios, exponha segredos ou crie jobs persistentes. Workspace privado confiável de escritor único não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Desafios práticos](../../challenges/README.pt-BR.md) · [Próximo: Simulado Junior](../mocks/junior/README.pt-BR.md)
