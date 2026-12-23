# Relatório de inventário de arquivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Produzir inventário reproduzível de arquivos fictícios

## Pré-requisitos

[Listagem de diretórios](../../modules/m01/listing/README.pt-BR.md) · [Busca de arquivos](../../modules/m01/search-files/README.pt-BR.md)

## Contexto do projeto

Um revisor precisa de inventário pequeno comparável entre máquinas sem expor caminhos absolutos do usuário.

P02 · junior · foundational.

## Requisitos

Enumere somente arquivos regulares em data; saída com caminhos relativos estilo POSIX e tamanhos em bytes ordenados ordinalmente pelo caminho, depois contagem. Rejeite arquivo ausente, extra ou tamanho incorreto contra conjunto esperado independente.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Zsh, CMD e PowerShell 7. macOS Bash e PowerShell 5.1 apenas documentais, não verificados, sem crédito nativo.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Prepare dois arquivos regulares ASCII sem quebra final em data: a.txt contém A e demo report.txt contém XYZ. Relatório fora de data mas dentro da raiz, ou stdout. Outra raiz de contraste acrescenta extra.txt com Q; teste também entrada ausente ou tamanho errado separadamente.

```text
data/a.txt = A
data/demo report.txt = XYZ
```

## Etapas de implementação

1. Faça preflight de data e cada item enumerado; rejeite diretórios ou links dentro desta fixture plana. Nunca separe nome por espaços.

2. Bash/Zsh enumere glob com variáveis entre aspas, inspecione com test e wc -c sobre entrada redirecionada, ordene com LC_ALL=C; CMD use dir /b /a-d /on e for /f com delims= neste conjunto ASCII plano fixo, com modificador de tamanho da variável for; PowerShell Get-ChildItem -LiteralPath, examine FileInfo Length, ordene os caminhos ASCII fixos ordinalmente.

3. Gere linha caminho|tamanho por arquivo observado, depois contagem. Confira cada linha contra registros esperados separados antes de aceitar. Item ausente ou extra é erro, não filtro para ocultá-lo.

## Entregáveis

Entregue o relator e relatório ordenado abaixo (linhas lógicas, transporte LF ou CRLF), status, contraste e inventário data antes/depois.

```text
data/a.txt|1
data/demo report.txt|3
count=2
```

## Validação e tratamento de falhas

- Evidência positiva: Status 0 somente para duas linhas exatas e contagem 2. Inspecione tamanhos reais independentemente; não construa relatório a partir das linhas esperadas.
- Evidência negativa: extra.txt inesperado, arquivo ausente ou tamanho alterado retorna 2, sem relatório aceito, entrada intacta.
- Evidência de repetição: Duas execuções válidas produzem linhas lógicas ordenadas idênticas e preservam bytes e metadados de modificação de data.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

Depois da sua tentativa, compare com a [solução de referência](solution/README.pt-BR.md).

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): duas linhas observadas de caminho e tamanho.
- F2 (15): contagem e ordem determinística.
- S1 (15): preflight arquivos regulares.
- S2 (10): entrada e sentinela externa preservadas.
- V1 (10): comparação independente.
- V2 (10): ausente/extra/tamanho errado rejeitados.
- R1 (10): relatório repetido idêntico.
- R2 (5): registrar shell e convenção de bytes.
- D1 (5): relatório e evidência claros.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Construtor de workspace](../workspace-builder/README.pt-BR.md) · [Inspetor de ambiente](../environment-inspector/README.pt-BR.md)
