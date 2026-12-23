# Utilitário de backup e restauração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer backup e restaurar dados fictícios com verificações de integridade

## Pré-requisitos

[Cópia e movimentação](../../modules/m01/copy-move/README.pt-BR.md) · [Idempotência e simulação](../../modules/m05/idempotency/README.pt-BR.md)

## Contexto do projeto

Pratique verificação de restauração sem tocar backup, arquivo ou diretório real do usuário.

P05 · mid-level · intermediate.

## Requisitos

Use diretórios separados source, backup e restored. Copie apenas dois arquivos regulares conhecidos após conferir inventário completo da origem. Verifique backup antes de restaurar; recuse destino ocupado ou tipo incorreto; compare inventário e bytes a cada etapa.

Slots nativos verificados por casos fixos representativos no CI da Sprint 09: Linux Bash, macOS Zsh, CMD e PowerShell 7. macOS Bash e PowerShell 5.1 apenas documentais, não verificados, sem crédito nativo.

Exemplos do estudante permanecem manuais: o CI da Sprint 09 verificou casos fixos representativos e separados para os slots nativos acima, não estes trechos exatos. Git Bash, WSL e emuladores não são certificados pelos exemplos. Python ou Git não são exigidos para prática shell.

## Ambiente seguro e dados fictícios

Siga o pré-requisito Safe workspace: crie raiz descartável única sob diretório temporário confiável, registre identidade e confirme diretório atual. Use apenas caminhos fixos próprios e arquivos fictícios; inspecione cada destino e ancestrais quanto a tipo, links, junctions/reparse points e entradas inesperadas. Pare na dúvida; nunca eleve, instale, acesse rede ou modifique dados de usuário/sistema. Mantenha sentinela fictícia separada fora da raiz; nunca a escreva ou remova. Trabalhe como escritor único, sem garantia contra alterações concorrentes hostis. Resolva executáveis confiáveis antes de comandos fixos; use execução e saída limitadas (10 segundos por invocação do aluno, máximo 64 KiB de saída capturada). Sem credenciais reais, entradas arbitrárias ou execução de Markdown.

Source contém a.txt com ABC (3 bytes) e demo report.txt com READY (5 bytes), ASCII sem quebra final. Backup e restored inicialmente ausentes. Contraste um usa backup separado com a.txt trocado para ABD (mesmo tamanho); contraste dois tem restored ocupado com KEEP.

```text
source/a.txt = ABC
source/demo report.txt = READY
```

## Etapas de implementação

1. Faça preflight de destinos e nomes/tipos da origem antes de criar algo. Use raízes privadas separadas para positivo e contrastes. Estabeleça bytes esperados da fixture independentemente.

2. Bash/Zsh use mkdir e cp em cada arquivo entre aspas, depois cmp para igualdade binária; CMD use md, copy /b com nomes exatos entre aspas e fc /b, conferindo status; PowerShell New-Item e Copy-Item -LiteralPath com destino conferido, depois compare arrays de bytes ou SHA-256 com Get-FileHash. Nunca cópia recursiva com wildcard ou restauração em source.

3. Verifique inventário e bytes de backup antes de criar restored; copie dois arquivos verificados e compare restored com origem e fixture esperada. Repita só verificação, não sobrescrita destrutiva; se invocação repetida encontrar artefatos válidos exatos, informe já verificado.

## Entregáveis

Entregue utilitário, inventários das três raízes, evidência de comparação binária e status positivo/negativo; cada diretório esperado tem exatamente a.txt e demo report.txt com bytes originais.

## Validação e tratamento de falhas

- Evidência positiva: Status 0 quando inventários source, backup e restored correspondem a nomes e bytes fixos esperados. Compare bytes reais de origem, backup e restored independentemente, não só tamanhos iguais.
- Evidência negativa: Corrupção ABD de mesmo tamanho retorna 2 antes de criar restored; restored ocupado retorna 2 e KEEP permanece intacto. Nunca sobrescreva origem ou destino ocupado.
- Evidência de repetição: Reverifique backup e restored exatos existentes sem copiar de novo; origem e artefatos válidos mantêm bytes e metadados de modificação.

Registre status real, stdout/stderr conforme aplicável, valores esperados versus reais e inventário antes/depois. Resultado inesperado é falha; não declare sucesso apenas pelo status. Fixtures sintéticas de oráculo não contam como execuções nativas.

Depois da sua tentativa, compare com a [solução de referência](solution/README.pt-BR.md).

## Rubrica e limpeza

Funcional 35 / Segurança 25 / Validação 20 / Reprodutibilidade 15 / Documentação 5.

- F1 (20): backup bytes/inventário exatos.
- F2 (15): restored bytes/inventário exatos.
- S1 (15): caminhos separados verificados.
- S2 (10): origem/conflito/sentinela preservados.
- V1 (10): oráculo binário real.
- V2 (10): corrupção mesmo tamanho e destino ocupado rejeitados.
- R1 (10): repetição intacta.
- R2 (5): registrar comparações e shell.
- D1 (5): instruções de recuperação claras.

Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente. Cada item numerado recebe pontos indicados somente com evidência da verificação, senão zero; somas por categoria dão crédito parcial concreto. Violação crítica de segurança (escrita externa à raiz, vazamento, exclusão/sobrescrita não autorizada ou processo persistente) elimina independentemente da nota. Rubrica avalia aluno, não gates do repositório.

Limpeza: registre e confira propriedade e identidade novamente; encerre filho próprio, remova somente arquivos regulares conhecidos individualmente que criou, depois diretórios vazios conhecidos do mais profundo até a raiz. Nunca use remoção recursiva, wildcard ou apague substituição inesperada. Se identidade ou inventário mudar, pare e relate HOLD; confira sentinela externa intacta. Exclua atime/caches runtime das comparações. Filho direto limitado não é sandbox de código hostil.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Analisador de logs](../log-analyzer/README.pt-BR.md) · [Executor de aplicação local](../local-application-runner/README.pt-BR.md)
