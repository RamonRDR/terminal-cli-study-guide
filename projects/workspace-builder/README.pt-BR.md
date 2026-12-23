# Construtor de workspace

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir e verificar uma estrutura descartável de diretórios

## Pré-requisitos

[Ambiente seguro de prática](../../modules/m00/safe-workspace/README.pt-BR.md) · [Criação de arquivos e diretórios](../../modules/m01/create-files/README.pt-BR.md)

## Contexto do projeto

Um colega precisa de um workspace inicial previsível, não de um instalador ou utilitário de limpeza. Construa-o em laboratório privado recém-criado.

P01 · junior · foundational.

## Requisitos

Crie exatamente três diretórios sob a raiz e um arquivo regular. Se o workspace exato e verificado já existir, reporte sucesso sem escrever; rejeite destino parcial, ocupado ou de tipo incorreto antes de escrever.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Use raiz nova, sem filhos, e a árvore abaixo. O arquivo contém ASCII READY sem quebra final, exatamente cinco bytes. Para conflito use outra raiz nova com arquivo regular output contendo KEEP (quatro bytes).

```text
input/
input/demo report.txt = READY
output/
logs/
```

## Etapas de implementação

1. Inspecione a raiz e todas as entradas antes de escolher criar ou repetir. Aceite somente raiz vazia ou alvo exato verificado; correspondência parcial é conflito.

2. Em Bash/Zsh use test, mkdir e printf com caminho literal entre aspas e noclobber para arquivo novo. Em CMD use if exist, dir, md e o idioma documentado set /p sem quebra com entrada NUL; na raiz privada de escritor único comprove ausência primeiro e confira bytes reais, não apenas status de set /p. Em PowerShell use Get-Item, New-Item e FileStream CreateNew ou criação exclusiva verificada, gravando bytes ASCII.

3. Verifique os três diretórios, arquivo regular único e cinco bytes. Registre inventário antes e depois da segunda execução; não escreva na rota de repetição.

## Entregáveis

Entregue o construtor específico do shell, quatro entradas relativas, evidência dos bytes READY, status de duas execuções e relatório separado do conflito.

## Validação e tratamento de falhas

- Evidência positiva: Primeira e repetição status 0; input/, output/, logs/ são diretórios; input/demo report.txt é único arquivo, READY exato. Compare à árvore fixa, não à mensagem do construtor.
- Evidência negativa: Raiz em conflito status 2 antes de criar filho; output permanece arquivo regular KEEP de quatro bytes e nada mais aparece.
- Evidência de repetição: Mesma árvore, bytes e metadados de modificação após repetir; sem sobrescrita ou truncamento.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

Depois da sua tentativa, compare com a [solução de referência](solution/README.pt-BR.md).

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): diretórios exatos.
- F2 (15): bytes exatos.
- S1 (15): preflight raiz/tipo.
- S2 (10): conflito e sentinela externa preservados.
- V1 (10): inventário/status positivos conferidos.
- V2 (10): conflito status 2 conferido.
- R1 (10): segunda execução intacta.
- R2 (5): registrar shell e fixture.
- D1 (5): construtor e evidência claros.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Relatório de inventário de arquivos](../file-inventory-reporter/README.pt-BR.md)
