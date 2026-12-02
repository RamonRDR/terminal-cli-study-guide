# Sprint 04 · Pipelines, redirecionamento e texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main: `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree: `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Sprint 03 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

Escopo: sete IDs M02 existentes, 21 novas aulas localizadas, 23 publicados / 65 planejados; 48 blobs M00/M01 intactos. 04A especificação; 04B aulas; 04C harness fixo e regressões; 04D PR, logs reais, Codex no HEAD exato e auditoria independente; 04E squash explícito e encerramento pós-merge. Sete grupos fixos por shell: Linux Bash; macOS Bash/Zsh; CMD, Windows PowerShell 5.1 e PowerShell 7. Cada caso usa fixture temporária nova e estado exato de arquivos regulares antes/depois de cada comando. Valide stdout, stderr e status separadamente, registros ordenados com duplicatas, bytes exatos de redirecionamento incluindo BOM por versão e encoding/finais de linha. Registros do console permitem LF ou CRLF uniforme no Windows, apenas LF no POSIX; bytes dos arquivos nunca são normalizados. Status nativo 1 sem correspondência difere de falha; objetos PowerShell vazios podem indicar sucesso. CMD fc /b verifica igualdade e diferença pelo status, com exibição localizada redirecionada a NUL. Redirecionamento de saída PowerShell testado; formatação de fluxo de erro de cmdlets permanece didática. POSIX od verifica hex, BitConverter PowerShell verifica bytes e decodificação explícita UTF-8. Não execute Markdown arbitrário. Sem elevação, testes interativos de paginadores, garantia contra concorrência adversarial, certificação Git Bash/WSL/emuladores, release ou integração. Critérios desmarcados até evidência e aceite.

RC04-01/CR-03: CMD recebe uma linha de comando Windows literal com executável explícito e invólucro /d /s /c; aspas internas permanecem intactas e apenas valores Step fixos exatos são permitidos. Regressões nativas Windows executam nove comandos FINDSTR, FIND e FOR /F com aspas, incluindo correspondência e ausência, e conferem o estado independente da fixture. Outros shells mantêm sequências de argumentos. RC04-02: evidência hexadecimal consiste em uma linha de dados com bytes exatos. GNU aceita um LF final; Darwin permite uma linha vazia final adicional do BSD od (observada no job 142312854313). Rejeite linhas extras de dados, terceiro LF, CR, tokens malformados, bytes errados e linhas extras com espaços; não normalize bytes dos arquivos. Compatibilidade nativa depende do CI real.

Correções FMA-10–12: M02 usa validador próprio de estado plano, preservando M01. Exige arquivos regulares sem reparse points/junções/symlinks, exatamente um hard link (contagem ausente/zero rejeitada), nomes/bytes exatos antes e depois de cada subprocesso concluído. Regressão nativa exige hard links reais no mesmo volume, sem elevação ou fallback que alegue sucesso nativo. Cada shell nativo executa três cenários (quatro escritas reais sem substituição, primeira escrita seguida de rejeição no pós-check, primeira escrita seguida de rejeição no próximo pré-check); sentinela externa conferida em cada limite. Regressão real de alias da origem separada por SO. Sem garantia contra concorrência adversarial. 133 comandos originais intactos; 10 extras por shell (um pipeline, oito filtros, uma contagem), 193 no total em 42 grupos. contrast.txt tem 13 registros ordenados, incluindo correspondências parciais, caixa, metacaracteres literais e duplicatas. Cinco rejeições semânticas cruzadas com saídas reais por shell (30 total), mais oráculo independente de predicados nos unitários. CMD FIND /C conta linhas correspondentes, não ocorrências; nove regressões nativas originais de aspas mantidas, 29 construções CMD simuladas por runner. Projeção fields.txt com cabeçalho alinhada nas três aulas. Esperados 75 métodos unitários por runner (225 total), 18 cenários nativos de redirecionamento (6 positivos/12 negativos), 36 subprocessos reais de redirecionamento nos unitários, três controles de alias da origem, 25 rejeições sintéticas de mutação semântica por runner. Evidências pendentes de novo CI e reauditoria independente.

## Critérios de aceite

- [x] AC-04.01 · Encerramento Sprint 03 e baseline exata
- [x] AC-04.02 · Governança preservada
- [x] AC-04.03 · Especificação trilíngue
- [x] AC-04.04 · Sete aulas canônicas M02
- [x] AC-04.05 · 21 documentos localizados
- [x] AC-04.06 · 48 blobs M00/M01 preservados
- [x] AC-04.07 · Paridade estrutural e semântica
- [x] AC-04.08 · Objetivos, IDs e dependências canônicos
- [x] AC-04.09 · 264 caminhos preservados
- [x] AC-04.10 · Inventário Standard preservado
- [x] AC-04.11 · Contrato 0.2.0 preservado
- [x] AC-04.12 · 23 publicados / 65 planejados
- [x] AC-04.13 · Fluxos de entrada e saída
- [x] AC-04.14 · Redirecionamento seguro e efeitos exatos
- [x] AC-04.15 · Pipelines de texto e objetos
- [x] AC-04.16 · Leitura integral e parcial
- [x] AC-04.17 · Filtragem e correspondências
- [x] AC-04.18 · Ordenação, contagem e transformação
- [x] AC-04.19 · Codificação, BOM e finais de linha
- [x] AC-04.20 · Fixtures seguras e validação independente
- [x] AC-04.21 · Regressões anteriores e CI real em três runners
- [x] AC-04.22 · Codex no HEAD exato e auditoria independente
- [x] AC-04.23 · Squash explicitamente autorizado
- [x] AC-04.24 · Pós-merge e encerramento

## Encerramento oficial

Sprint 04 encerrada, 24/24 aceitos. FMA-01–12, CR-01–04 e CI-04.01–04 encerrados. CI pós-merge: 225 execuções unitárias, 42 grupos M02, 193 comandos fixos, 42 steps; zero erros. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).
