# Pipeline de automação resiliente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Projetar fluxo local repetível com tratamento de falhas e verificação

## Pré-requisitos

[Automação portável](../../modules/m05/portable-automation/README.pt-BR.md) · [Práticas profissionais de CLI](../../modules/m06/professional-practice/README.pt-BR.md)

## Contexto do projeto

Lote local pequeno deve validar entrada, preparar resultado e publicar apenas artefato verificado. Modele falha e idempotência, não orquestração de produção.

P08 · senior · advanced.

## Requisitos

Entrada orders.txt contém duas linhas lógicas A|2 e B|3, ASCII com quebra final. Valide dois IDs distintos exatos e quantidades de um dígito; derive total=5 da entrada real, prepare linha de resultado, compare valor esperado independente antes de publicar result.txt. Se resultado válido exato existir, repita sem regravar. Rejeite resultado anterior conflitante.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Use entrada abaixo. Stage e result.txt inicialmente ausentes, raízes privadas separadas de contraste com entrada malformada ou falha fixa injetada após staging e antes de publicar; um contraste começa com result.txt total=5 verificado. Sentinela externa intocada.

```text
A|2
B|3
```

## Etapas de implementação

1. Faça preflight origem, stage e resultado, exija escritor único privado. Valide cada registro por gramática ancorada, IDs distintos e contagem; recuse entrada malformada ou inesperada. Bash/Zsh use awk com campos estritos e soma, CMD use FINDSTR padrões exatos dos dois IDs fixos e dígitos numéricos validados, FOR /F com delimitador pipe e set /a apenas sobre dígitos validados (conte registros físicos independentemente); PowerShell use -cmatch, split e conversão inteira após validar. Na rota de repetição normal, verifique entrada, total calculado independentemente e resultado válido anterior antes de retornar 0; não crie stage.

2. Grave total calculado em stage novo com ausência/criação exclusiva verificada. Releia conteúdo real preparado e compare independentemente a total=5. Para falha fixa injetada, retorne 7 após staging e antes de publicar, remova só stage próprio; em resultado válido existente teste falha antes da decisão de sucesso por repetição.

3. Sem falha e resultado ausente, publique na mesma raiz privada por rename/move verificado (mv, move, Move-Item -LiteralPath) só após conferir ausência do destino; resultado exato existente é sucesso sem escrita, resultado conflitante é rejeição. Compare bytes/linhas lógicas finais e entrada intacta, remova só stage conhecido se ainda próprio. Sem alegação de atomicidade contra concorrência hostil.

## Entregáveis

Entregue pipeline, inventário fixo de entrada, result.txt final com linha lógica total=5 e quebra final, status/evidência separados de primeira, repetição, entrada inválida e falha injetada com/sem resultado anterior.

```text
total=5
```

## Validação e tratamento de falhas

- Evidência positiva: Status 0 só após soma real, verificação staging e final; compare 5 independente e registro exato, entrada intacta, staging ausente após concluir.
- Evidência negativa: Entrada malformada ou total errado status 2; falha intermediária fixa status 7, sem resultado se ausente e bytes/metadados do anterior válido intactos se presente. Stage limpo; resultado conflitante não sobrescrito.
- Evidência de repetição: Segunda execução boa status 0 com mesmos bytes e metadados de modificação do resultado verificado, sem regravar, entrada intacta e sem resíduo staging.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

Depois da sua tentativa, compare com a [solução de referência](solution/README.pt-BR.md).

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): soma real validada e registro staging.
- F2 (15): publicação verificada e registro final exato.
- S1 (15): caminhos privados guardados e propriedade.
- S2 (10): resultado anterior/entrada/sentinela protegidos.
- V1 (10): oráculo independente staging/final.
- V2 (10): contraste malformado/falha intermediária.
- R1 (10): resultado repetido intacto e sem stage.
- R2 (5): registrar status fases e limites.
- D1 (5): fluxo e evidência de recuperação claros.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Verificação de saúde multiplataforma](../cross-platform-health-check/README.pt-BR.md)
