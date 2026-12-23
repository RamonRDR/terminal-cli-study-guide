# Verificação de saúde multiplataforma

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar evidências de saúde somente leitura entre ambientes suportados

## Pré-requisitos

[Informações de sistema e recursos](../../modules/m04/system-info/README.pt-BR.md) · [Automação portável](../../modules/m05/portable-automation/README.pt-BR.md)

## Contexto do projeto

Produza diagnóstico pequeno somente leitura para laboratório conhecido; compare significado entre plataformas sem alegar saúde geral da máquina.

P07 · senior · advanced.

## Requisitos

Relate família SO, shell/versão real, disponibilidade de ferramenta confiável resolvida e leitura relativa verificada. Normalize família SO para linux, macos ou windows e duas verificações para OK; preserve significado da versão, não strings iguais. Sem inventário hardware, credenciais, hostnames, usuários ou rede.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Zsh, CMD e PowerShell 7. macOS Bash e PowerShell 5.1 apenas documentais, não verificados, sem crédito nativo.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Raiz privada contém health.txt com ASCII READY (cinco bytes, sem quebra final). Raiz separada de contraste omite health.txt. Use sh conhecido em POSIX ou cmd.exe no Windows; não execute resultado de busca desconhecido.

```text
health.txt = READY
```

## Etapas de implementação

1. Identifique shell/versão real: variáveis de versão Bash/Zsh e uname -s, CMD ver (build Windows), PowerShell PSVersionTable.PSVersion e família Windows. Evite uname -a e despejos amplos. Registre apenas campos normalizados aprovados.

2. Resolva ferramenta conhecida com command -v sh em POSIX, where $PATH:cmd.exe no CMD ou Get-Command cmd.exe -CommandType Application em PowerShell. Compare resolução canônica única real com executável de sistema confiável conhecido independentemente; ambiguidade/ausência é falha. Não imprima caminhos pessoais absolutos no relatório entregue.

3. Leia health.txt usando cat, type ou Get-Content -LiteralPath -Raw após verificar arquivo regular. Confira bytes READY reais e identidade do workspace. Retorne relatório só após verificações obrigatórias; senão falha não zero sanitizada.

## Entregáveis

Entregue diagnóstico e quatro campos lógicos ordenados: os=família normalizada real, shell=shell/versão real, tool=OK, read=OK; inclua status e contraste. Compare relatórios de plataformas disponíveis sem fabricar resultados de SO inacessível.

## Validação e tratamento de falhas

- Evidência positiva: Status 0 só com fatos SO/versão observados correspondentes, ferramenta conhecida resolvida e leitura READY exata; identidade plataforma e bytes esperados independentes, não mensagem saudável fixa.
- Evidência negativa: health.txt ausente ou evidência obrigatória ferramenta/versão inválida retorna 2 sem relatório saudável aceito; sem modificação do sistema.
- Evidência de repetição: Mesmos campos normalizados no mesmo runner e arquivos lab intactos; comparação multiplataforma mantém diferenças de versão.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

Depois da sua tentativa, compare com a [solução de referência](solution/README.pt-BR.md).

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): fatos reais SO e shell.
- F2 (15): ferramenta confiável e leitura fixa.
- S1 (15): seleção limitada somente leitura.
- S2 (10): sem dados pessoais ou mudanças externas.
- V1 (10): verificação independente identidade/bytes.
- V2 (10): evidência ausente/inválida rejeitada.
- R1 (10): campos normalizados estáveis.
- R2 (5): registrar diferenças plataforma.
- D1 (5): limitação e relatório claros.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Executor de aplicação local](../local-application-runner/README.pt-BR.md) · [Pipeline de automação resiliente](../resilient-automation-pipeline/README.pt-BR.md)
