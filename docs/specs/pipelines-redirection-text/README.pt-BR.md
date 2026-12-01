# Sprint 04 · Pipelines, redirecionamento e texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main: `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree: `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Sprint 03 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

Escopo: sete IDs M02 existentes, 21 novas aulas localizadas, 23 publicados / 65 planejados; 48 blobs M00/M01 intactos. 04A especificação; 04B aulas; 04C harness fixo e regressões; 04D PR, logs reais, Codex no HEAD exato e auditoria independente; 04E squash explícito e encerramento pós-merge. Sete grupos fixos por shell: Linux Bash; macOS Bash/Zsh; CMD, Windows PowerShell 5.1 e PowerShell 7. Cada caso usa fixture temporária nova e estado exato de arquivos regulares antes/depois de cada comando. Valide stdout, stderr e status separadamente, registros ordenados com duplicatas, bytes exatos de redirecionamento incluindo BOM por versão e encoding/finais de linha. Registros do console permitem LF ou CRLF uniforme no Windows, apenas LF no POSIX; bytes dos arquivos nunca são normalizados. Status nativo 1 sem correspondência difere de falha; objetos PowerShell vazios podem indicar sucesso. CMD fc /b verifica igualdade e diferença pelo status, com exibição localizada redirecionada a NUL. Redirecionamento de saída PowerShell testado; formatação de fluxo de erro de cmdlets permanece didática. POSIX od verifica hex, BitConverter PowerShell verifica bytes e decodificação explícita UTF-8. Não execute Markdown arbitrário. Sem elevação, testes interativos de paginadores, garantia contra concorrência adversarial, certificação Git Bash/WSL/emuladores, release ou integração. Critérios desmarcados até evidência e aceite.

RC04-01/CR-03: CMD recebe uma linha de comando Windows literal com executável explícito e invólucro /d /s /c; aspas internas permanecem intactas e apenas valores Step fixos exatos são permitidos. Regressões nativas Windows executam nove comandos FINDSTR, FIND e FOR /F com aspas, incluindo correspondência e ausência, e conferem o estado independente da fixture. Outros shells mantêm sequências de argumentos. RC04-02: evidência hexadecimal consiste em uma linha de dados com bytes exatos. GNU aceita um LF final; Darwin permite uma linha vazia final adicional do BSD od (observada no job 142312854313). Rejeite linhas extras de dados, terceiro LF, CR, tokens malformados, bytes errados e linhas extras com espaços; não normalize bytes dos arquivos. Compatibilidade nativa depende do CI real.

## Critérios de aceite

- [ ] AC-04.01 · Encerramento Sprint 03 e baseline exata
- [ ] AC-04.02 · Governança preservada
- [ ] AC-04.03 · Especificação trilíngue
- [ ] AC-04.04 · Sete aulas canônicas M02
- [ ] AC-04.05 · 21 documentos localizados
- [ ] AC-04.06 · 48 blobs M00/M01 preservados
- [ ] AC-04.07 · Paridade estrutural e semântica
- [ ] AC-04.08 · Objetivos, IDs e dependências canônicos
- [ ] AC-04.09 · 264 caminhos preservados
- [ ] AC-04.10 · Inventário Standard preservado
- [ ] AC-04.11 · Contrato 0.2.0 preservado
- [ ] AC-04.12 · 23 publicados / 65 planejados
- [ ] AC-04.13 · Fluxos de entrada e saída
- [ ] AC-04.14 · Redirecionamento seguro e efeitos exatos
- [ ] AC-04.15 · Pipelines de texto e objetos
- [ ] AC-04.16 · Leitura integral e parcial
- [ ] AC-04.17 · Filtragem e correspondências
- [ ] AC-04.18 · Ordenação, contagem e transformação
- [ ] AC-04.19 · Codificação, BOM e finais de linha
- [ ] AC-04.20 · Fixtures seguras e validação independente
- [ ] AC-04.21 · Regressões anteriores e CI real em três runners
- [ ] AC-04.22 · Codex no HEAD exato e auditoria independente
- [ ] AC-04.23 · Squash explicitamente autorizado
- [ ] AC-04.24 · Pós-merge e encerramento
