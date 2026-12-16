# Organização do workspace

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Organizar um workspace local reproduzível

## Pré-requisitos

[Descoberta de ferramentas](../tool-discovery/README.pt-BR.md)

## Conceitos

Um workspace reproduzível tem raiz conhecida, caminhos relativos previsíveis e separação entre código, dados, documentação e saída temporária. Diretório de trabalho pertence a um processo, não ao nome do projeto. Inventário pequeno evidencia mudanças involuntárias.

## Exemplos

Prepare diretório novo vazio privado pela aula de workspace seguro. Em editor local manual, crie somente arquivo ASCII regular de link único chamado demo report.txt com uma linha ready e quebra final; mantenha missing.txt ausente. Verifique componentes do caminho, propriedade, inventário e ferramentas de leitura confiáveis; entre na raiz no shell dedicado e execute exemplo correspondente somente leitura. Bash/Zsh: verifique cat; PowerShell: use cmdlets internos confiáveis.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```bash
pwd -P
cat './demo report.txt'
printf 'read=%s\n' "$?"
cat './missing.txt'
printf 'missing=%s\n' "$?"
```

No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

```batch
set "ERRORLEVEL="
cd
type "demo report.txt"
echo read=%ERRORLEVEL%
type "missing.txt"
echo missing=%ERRORLEVEL%
```

```powershell
Get-Location
Get-Content -LiteralPath './demo report.txt' -ErrorAction Stop
try { Get-Content -LiteralPath './missing.txt' -ErrorAction Stop }
catch { 'missing' }
```

## Resultados esperados

Observe raiz privada e uma linha ready. Leitura ausente falha (não zero em Bash/Zsh e CMD; erro terminante capturado e marcador explícito missing em PowerShell). Nenhum arquivo é criado ou alterado. Exibição de caminho e erro diferem; não compartilhe caminhos brutos. S2 comparará identidade, conteúdo exato e inventário controlados.

## Erros comuns

Caminhos relativos não são relativos à aba do editor. Ausência de aspas divide nomes com espaços; exibir diretório com sucesso não prova identidade de arquivo. Erros PowerShell podem não terminar sem tratamento explícito.

## Segurança

Use somente fixtures regulares próprias em diretório privado verificado; rejeite symlinks, junctions/reparse points, entradas inesperadas e substituições. Nunca redirecione saída a alvo existente nem limpe diretório desconhecido. Pare em identidade incerta; limpe apenas artefatos próprios verificados.

## Atividade guiada

Esboce src, data, docs e tmp como layout proposto no papel; não crie arquivos desnecessários. Execute leitura fixa e caso ausente apenas com precondições satisfeitas. Compare inventário antes/depois e explique qual caminho relativo depende do cwd.

## Resumo

Explicite cwd, entradas e efeitos; reproduzibilidade começa com workspace conhecido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Descoberta de ferramentas](../tool-discovery/README.pt-BR.md) · [Próximo: Terminal integrado ao editor](../editor-terminal/README.pt-BR.md)
