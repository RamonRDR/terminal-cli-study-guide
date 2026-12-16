# Sprint 16 · Identidade visual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `c2a9fd836f039998d2fcf50516a7ca3b32730a21` · Tree `eea883c402b65cde19d8d084d236c9fc8c4e4676` · Parent `5efb1615bc86330c8740594371e025d20c4ded6d` · Ruleset 28407104 · PR #16 MERGED · [Encerramento Sprint 15 7770864806](https://github.com/RamonRDR/terminal-cli-study-guide/pull/16#issuecomment-7770864806) · [push/main 49795490541](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49795490541) tentativa 1 SUCCESS, 852/852, 63/63.

## 1. Escopo e fontes normativas

16A é somente candidata de especificação: sem alteração de assets, READMEs, currículo, catálogos, testes ou workflows, sem PR, release ou integração. EN primário, paridade PT-BR e ES; guia independente MIT. Fontes normativas lidas por título e versão (URLs privadas do Drive excluídas): Brand Book v1.13, Padrão de README v1.16, Arquitetura e Integração v1.17, Checklist Mestre v1.3; constituição CONST-01–12; ADR 0001–0009. Referências aprovadas: marca-mãe V1 do Learning Hub e submarca V1 do Git Study Guide (22 exports aprovados), ambas públicas.

## 2. Direção aprovada

O mantenedor aprovou a direção visual em 16/12/2026 a partir de uma prancha de proposta (no chat). A geometria da marca-mãe V1 é preservada: hexágono, chaves de código, marca de código e livro aberto. Mudam apenas o glifo central e o acento: um prompt de terminal `>_` substitui o glifo da tecnologia. Sem logo de terceiros, sem marca de shell ou fornecedor, sem insinuar patrocínio. A prancha é direção, não export final; a 16B produz os exports sem redesenhar a geometria aprovada.

| Token | Valor | Uso | Contraste (WCAG) |
| --- | --- | --- | --- |
| Acento Terminal (escuro) | `#17C964` (candidato do Brand Book) | glifo, slogan sobre Deep Navy | 8,64:1 sobre `#06111F`; 6,69:1 sobre `#1F2937` |
| Acento Terminal (claro) | `#0E7A3C` (novo, proposto) | glifo sobre fundos claros | 4,96:1 sobre `#F1F5F9` |
| Hexágono no claro | `#007F7A` (novo, proposto) | contorno e chaves na variante clara | 4,44:1 sobre `#F1F5F9` |
| Livro no claro | `#1F2937` Slate | traços do livro na variante clara | 13,40:1 sobre `#F1F5F9` |
| Compartilhados | `#06111F`, `#F1F5F9`, `#00D0C9` (9,81:1 sobre navy), `#B7C9DA`, `#31475C` | tokens da marca-mãe | inalterados |

`#17C964` sozinho falha em fundos claros (2,00:1 sobre `#F1F5F9`), então nunca é usado em texto ou traços finos sobre superfícies claras. Os dois novos tokens exigem aceite explícito no Brand Book antes da 16D; este guia não edita o Brand Book.

## 3. Inventário de assets (meta da 16B)

Caminhos conforme o Brand Book: `docs/assets/learning-hub/` e `docs/assets/language-badges/`. 22 exports próprios, como no Git V1: logotipo horizontal (SVG/PNG); símbolo escuro, claro, monocromático escuro e monocromático claro (SVG/PNG cada); banner 1280 × 400; social preview 1280 × 640; card 640 × 400; badges de estudo `study-terminal-{en,pt-br,es}` 207 × 34 (SVG/PNG). Copiados byte a byte com hashes de origem, sem redesenho: `badge-{en,pt-br,es}.svg`, `study-python-*.svg`, `study-git-*.svg`, `language-{en,pt-br,es}-v2.svg`. README localizado dos assets (EN/PT-BR/ES) com alt text, licença e autoria.

Métricas do card somente do manifesto e catálogos (sem contagens variáveis na identidade permanente): 10 módulos, 120 intenções de comando, 8 projetos, 36 quizzes. Recalcular se o catálogo mudar.

Divergência a resolver na 16B: o Brand Book lista o logotipo horizontal da marca-mãe como 900 × 240; a submarca Git aprovada usa 1000 × 300. Resolvido na 16B: 1000 × 300, seguindo a submarca aprovada; exceção registrada na proveniência dos assets. Símbolo claro: os tokens existentes da marca-mãe `#007D80` (4.52:1 sobre `#F1F5F9`) e `#06111F` substituem os propostos `#007F7A` e `#1F2937`, seguindo o símbolo claro do Git V1; `#0E7A3C` permanece o único token novo.

## 4. Regras técnicas

SVG realmente vetorial: sem raster incorporado, scripts, animação, fontes ou referências remotas; texto em contornos (Inter, SIL OFL 1.1; fontes não versionadas). viewBox consistente, alt text localizado em `<title>`, área segura. PNG exportado do mesmo SVG em tamanho nativo. Conferir legibilidade em 24/32/64 px, temas escuro e claro, GitHub desktop e mobile. Mestres, fontes editáveis, prancha, hashes e aceite arquivados pelo mantenedor na pasta do guia no Drive.

## 5. Tarefas e gates

- 16A (esta): especificação; aprovação separada para iniciar a 16B.
- 16B: produzir os 22 exports e cópias em branch dedicada, com script gerador determinístico fora do CI salvo aprovação; aceite visual do mantenedor na prancha final.
- 16C: validador de inventário, dimensões, segurança SVG, hashes e paridade de alt text; testes positivos/negativos focados; Draft PR.
- 16D: logs reais de CI nos três runners, Codex na HEAD exata, auditoria final independente.
- 16E: squash protegido autorizado separadamente, CI pós-merge e encerramento.

Apresentação do README (banner, bloco Learning Hub, badges) é a Sprint 17. Configurar o social preview em Settings é ação manual do mantenedor antes da v1.0.0 (Sprint 18); preparar o arquivo não é configurar.

## 6. Critérios de aceite

Os 24 critérios aguardam evidência de cada fase; a 16A não os marca como aceitos.

| AC | Evidência exigida | Estado |
| --- | --- | --- |
| AC-16.01 | Baseline assinada, encerramento da Sprint 15 e governança protegida verificados; sem drift. | PENDING |
| AC-16.02 | Versões das normas, divergências e esta especificação nos três idiomas. | PENDING |
| AC-16.03 | Aceite do mantenedor da direção e dos dois novos tokens claros. | PENDING |
| AC-16.04 | Geometria da marca-mãe preservada; só glifo e acento adaptados. | PENDING |
| AC-16.05 | Sem logo de terceiros ou patrocínio insinuado; licença e autoria declaradas. | PENDING |
| AC-16.06 | WCAG AA para texto e 3:1 para gráficos em toda variante; tabela de razões medidas. | PENDING |
| AC-16.07 | 22 exports próprios nas dimensões exatas. | PENDING |
| AC-16.08 | Badges compartilhados copiados idênticos às origens registradas. | PENDING |
| AC-16.09 | Segurança SVG: só vetor, sem raster, script, animação, fonte ou referência remota. | PENDING |
| AC-16.10 | PNGs derivados dos SVGs aprovados; hashes registrados. | PENDING |
| AC-16.11 | Alt text localizado e paridade do README de assets EN/PT-BR/ES. | PENDING |
| AC-16.12 | Legibilidade em 24/32/64 px, claro e escuro. | PENDING |
| AC-16.13 | Métricas do card iguais a manifesto e catálogos. | PENDING |
| AC-16.14 | Divergência de tamanho do logotipo resolvida e registrada. | PENDING |
| AC-16.15 | Aceite visual do mantenedor na prancha final de exports. | PENDING |
| AC-16.16 | Mestres e prancha arquivados em privado; nenhuma URL privada no repositório. | PENDING |
| AC-16.17 | Validador de assets com testes positivos e negativos discriminantes. | PENDING |
| AC-16.18 | Currículo, catálogos, lock, contrato 0.2.0 e evidências da Sprint 15 inalterados. | PENDING |
| AC-16.19 | Sem serviço pago, IA obrigatória ou nova ferramenta obrigatória para estudantes. | PENDING |
| AC-16.20 | Ledger de findings com severidades; sem exceção silenciosa. | PENDING |
| AC-16.21 | CI do candidato exato nos três runners; 852 execuções da baseline preservadas mais adições justificadas. | PENDING |
| AC-16.22 | Codex na HEAD exata, threads adjudicadas, auditoria final independente. | PENDING |
| AC-16.23 | Squash autorizado separadamente, main assinada, tree exata, parent único, branch apagada, ruleset inalterado. | PENDING |
| AC-16.24 | Logs push/main e encerramento trilíngue 24/24; sem release ou alteração em Settings. | PENDING |
