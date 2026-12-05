# Dados estruturados na CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer diferenças no tratamento de JSON e CSV entre shells

## Pré-requisitos

[Ciclo de aplicação local](../local-app/README.pt-BR.md)

## Conceitos

JSON representa valores estruturados; CSV representa registros tabulares com regras de delimitador, aspas e encoding. Vírgula dentro de campo CSV entre aspas é dado, não limite de coluna. Bash/Zsh e CMD transportam texto, mas não oferecem parser JSON/CSV nativo completo. PowerShell tem cmdlets estruturados que produzem objetos.

## Exemplos

Prepare workspace privado vazio verificado, crie manualmente dois arquivos ASCII regulares novos demo.json e demo.csv exatamente como mostrado (uma quebra final cada; LF ou CRLF, sem BOM). Inspecione caminhos e propriedade, verifique cat ou cmdlets PowerShell confiáveis, use exemplo somente leitura do shell correspondente. Dois primeiros blocos são dados, não comandos. JSON e CSV usam nomes diferentes intencionalmente; compare cada com registro esperado próprio. Sem instalar parser, sem jq obrigatório.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```json
{"name":"demo report","count":2}
```

```csv
name,count
"demo, report",2
```

```bash
cat './demo.json'
cat './demo.csv'
```

```batch
type "demo.json"
type "demo.csv"
```

```powershell
$j = Get-Content -LiteralPath './demo.json' -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
$c = @(Import-Csv -LiteralPath './demo.csv' -ErrorAction Stop)
$j.name
$j.count
$c[0].name
$c[0].count
```

## Resultados esperados

Shells textuais exibem registros originais, não campos parseados. PowerShell deve emitir demo report, 2, demo, report (um nome com vírgula), 2 como quatro saídas lógicas; count JSON é numérico enquanto CSV importado é texto. Registro malformado/incorreto deve ser detectado pelo parser apropriado ou check semântico independente; parser aceitar valor não prova schema pretendido. S4 comparará dados fixos com oráculo Python stdlib independente e repetibilidade; sem Python obrigatório ao aluno.

## Erros comuns

Não divida CSV em toda vírgula, parseie JSON arbitrário com grep/findstr, confunda formatação de exibição com valor ou presuma rejeição idêntica entre parsers. Não compare CRLF/LF brutos como se sempre representassem registros diferentes.

## Segurança

Trate entrada como dados, nunca comandos shell. Sem eval, avaliação de expressão de dados, execução de fórmulas não confiáveis em planilha, instalação de ferramentas externas ou dados secretos. Fixtures próprias, operação somente leitura, rejeição de estrutura inesperada e inventário preservado.

## Atividade guiada

No papel identifique name/count de cada registro. Repita leitura correspondente duas vezes com entradas idênticas; compare observações lógicas e inventário. Como revisão negativa, considere JSON sem count ou CSV com campo extra; distinga validade sintática de divergência semântica. Sem editar fixtures ou instalar parser.

## Resumo

Transporte, parsing e validação semântica são separados; preserve aspas, encoding e limites explícitos de evidência.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ciclo de aplicação local](../local-app/README.pt-BR.md) · [Próximo: Fluxos CLI reproduzíveis](../reproducibility/README.pt-BR.md)
