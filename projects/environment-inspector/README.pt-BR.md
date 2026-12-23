# Inspetor de ambiente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Relatar dados selecionados do ambiente sem segredos

## Pré-requisitos

[Variáveis de ambiente](../../modules/m03/environment/README.pt-BR.md) · [Diagnóstico de ambiente](../../modules/m03/environment-diagnostics/README.pt-BR.md)

## Contexto do projeto

Um relatório de suporte deve mostrar só configurações fictícias aprovadas, nunca despejo do ambiente real.

P03 · junior · foundational.

## Requisitos

Use apenas M07_MODE e M07_REGION, distinga presente e ausente e reporte exatamente dois registros. Defina sentinela fictícia M07_PRIVATE no filho isolado, mas nunca imprima nome ou valor no relatório/logs. Preserve configurações do pai.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Use filho com M07_MODE=demo, M07_REGION ausente, M07_PRIVATE=DO-NOT-REPORT. Valores fictícios fixos, não segredo. Contraste usa M07_MODE ausente; modo obrigatório falha. Confira estado pai antes/depois sem exibir valores.

```text
M07_MODE=demo
M07_REGION: absent
M07_PRIVATE=DO-NOT-REPORT
```

## Etapas de implementação

1. Inicie filho descartável, não edição global/do usuário. Bash/Zsh use subshell, export valor fixo e unset do outro nome; leia somente os dois nomes com expansão e distinga ausente de vazio.

2. CMD use batch filho com setlocal, set de nomes fixos e limpeza com set NAME=; CMD não representa valor vazio distinto neste exercício. Use if defined para cada nome permitido; nunca set sem argumentos. PowerShell execute script filho, defina entradas Env escolhidas e remova só nome fictício opcional exato com LiteralPath; use Test-Path e leituras explícitas.

3. Emita só registros permitidos em ordem. Valide modo obrigatório, compare a registros esperados independentes e confira ausência da sentinela proibida em stdout/stderr/relatório; encerre filho.

## Entregáveis

Entregue inspetor e relatório abaixo, prova de saída do filho e preservação do pai, e rejeição sanitizada.

```text
M07_MODE=demo
M07_REGION=ABSENT
```

## Validação e tratamento de falhas

- Evidência positiva: Status 0 com exatamente dois registros lógicos. Confira stdout/stderr independentemente para nome e valor proibidos e compare snapshot pai sem expor valores.
- Evidência negativa: Modo obrigatório ausente retorna 2 com erro sanitizado; rejeite relatório candidato contendo nome ou valor proibido mesmo que pareça correto.
- Evidência de repetição: Relatório idêntico em segundo filho, configurações pai intactas e sem alterações persistentes.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

Depois da sua tentativa, compare com a [solução de referência](solution/README.pt-BR.md).

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): modo do filho real.
- F2 (15): região ausente e duas linhas exatas.
- S1 (15): escopo filho e lista permitida.
- S2 (10): sem vazamento, pai preservado.
- V1 (10): relatório/status positivos verificados.
- V2 (10): modo ausente e vazamento rejeitados.
- R1 (10): segundo filho idêntico.
- R2 (5): registrar convenção ausência.
- D1 (5): evidência sanitizada.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Relatório de inventário de arquivos](../file-inventory-reporter/README.pt-BR.md) · [Analisador de logs](../log-analyzer/README.pt-BR.md)
