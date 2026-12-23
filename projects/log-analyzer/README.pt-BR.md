# Analisador de logs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resumir logs sintéticos e validar resultados esperados

## Pré-requisitos

[Filtragem de texto](../../modules/m02/filter-text/README.pt-BR.md) · [Ordenação e transformação](../../modules/m02/transform-text/README.pt-BR.md) · [Logs e observabilidade](../../modules/m05/logging/README.pt-BR.md)

## Contexto do projeto

Uma equipe operacional precisa de totais por severidade de log sintético pequeno, não análise de logs reais.

P04 · mid-level · intermediate.

## Requisitos

Aceite somente registros com gramática LEVEL|event, LEVEL INFO/WARN/ERROR, event uma ou mais letras ASCII minúsculas ou underscores. Sem vazios, separadores extras ou espaços arbitrários. Conte nível exato, ordem INFO/WARN/ERROR e rejeite registro malformado antes de aceitar relatório.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Zsh, CMD e PowerShell 7. macOS Bash e PowerShell 5.1 apenas documentais, não verificados, sem crédito nativo.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Prepare events.log com quatro registros lógicos e quebra final. Use LF em POSIX e CRLF em CMD se necessário. Contraste acrescenta BROKEN|retry ou troca registro por separador extra; teste também contagem válida mas errada.

```text
INFO|task_started
WARN|retry_requested
ERROR|task_failed
INFO|task_finished
```

## Etapas de implementação

1. Leia todas as linhas lógicas sem descartar vazias, valide gramática e conte só após validar. Bash/Zsh use awk com regex ancorada e primeiro campo exato, LC_ALL=C; PowerShell Get-Content -LiteralPath com -cmatch e divisão exata.

2. Em CMD use findstr /r /x /v com três padrões para linhas não correspondentes inválidas, detecte adicionalmente linhas físicas vazias e compare contagem de registros (for /f sozinho ignora vazias). Use padrões exatos de linha por nível e conte correspondências; confira status FINDSTR, inclusive sem correspondência versus erro. Não passe entrada como sintaxe batch executável; fixture ASCII fixa não é parser geral de logs hostis.

3. Emita três contadores na ordem indicada só após validar entrada inteira. Compare com contadores fixos independentes. Preserve bytes da origem e registro de status.

## Entregáveis

Entregue analisador, três contagens ordenadas abaixo, status, resultados de contrastes malformado e semântico e evidência da origem intacta.

```text
INFO=2
WARN=1
ERROR=1
```

## Validação e tratamento de falhas

- Evidência positiva: Status 0 só após gramática exata e contagens 2/1/1; compare relatório independentemente à fixture de quatro registros.
- Evidência negativa: Entrada malformada ou contagem gramaticalmente válida mas divergente retorna 2, sem resumo aceito; origem intacta.
- Evidência de repetição: Mesmo resumo e bytes da origem intactos em duas execuções válidas; sem saída dependente de timestamp.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

Depois da sua tentativa, compare com a [solução de referência](solution/README.pt-BR.md).

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): gramática estrita sobre cada registro.
- F2 (15): três contagens observadas exatas.
- S1 (15): entrada fixa segura.
- S2 (10): origem e sentinela preservadas.
- V1 (10): contagem esperada independente.
- V2 (10): contrastes malformado e semântico rejeitados.
- R1 (10): resumo repetido idêntico.
- R2 (5): registrar diferenças de newline/comandos.
- D1 (5): analisador e evidência claros.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Inspetor de ambiente](../environment-inspector/README.pt-BR.md) · [Utilitário de backup e restauração](../backup-restore-utility/README.pt-BR.md)
