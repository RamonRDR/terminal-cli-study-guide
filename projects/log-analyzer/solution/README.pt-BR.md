# Log Analyzer: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro a sua versão. Esta é uma resposta completa, não a única: compare o que ela confere e o que ela deixa intacto, não as palavras. Ela valida o log inteiro antes de aceitar qualquer contagem.

## A solução

| Shell | Arquivo | Comando, a partir da raiz |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Salve o script uma pasta acima da raiz privada, para que ele nunca apareça no inventário. Se copiar o texto do CMD à mão, salve com fim de linha CRLF. Não mude a política de execução: se ela bloquear o script, apenas leia o exemplo.

Os testes unitários executam exatamente estes arquivos. A CI cobre Bash no Linux, e CMD, PowerShell 5.1 e PowerShell 7 no Windows. O Zsh foi testado só no Linux, fora da CI. O macOS não é verificado.

## Resultados esperados

Com os quatro registros da fixture, toda execução retorna status 0 e este resumo:

```text
INFO=2
WARN=1
ERROR=1
```

Toda rejeição retorna status 2, não imprime resumo e deixa events.log intacto:

| Mensagem | Causa |
| --- | --- |
| `error=syntax` | Um registro fora da gramática: nível desconhecido, separador a mais, letra maiúscula, linha em branco ou sem quebra de linha final |
| `error=semantic` | Registros válidos, mas as contagens não são 2, 1 e 1 |
| `error=input` | events.log não existe ou não é um arquivo regular |

O status 9 indica uma falha inesperada, como uma escrita negada. Pare e inspecione a raiz antes de tentar de novo.

## Por que funciona

- O padrão cobre a linha inteira, do começo ao fim. Sem as âncoras, xINFO|a ou INFO|a|b passariam.
- Sintaxe e significado são verificações separadas. Um log pode estar bem formado e ainda não ser o esperado.
- No CMD, FOR /F pula linhas em branco. O script primeiro pede ao FINDSTR /V qualquer linha inválida, e depois compara o número de linhas físicas, numeradas pelo FINDSTR /N, com os registros lidos pelo FOR /F.
- Os intervalos do FINDSTR podem seguir a ordem do idioma, então [a-z] pode aceitar maiúsculas. O script lista as letras uma a uma.

## Evidências para entregar

- Shell e versão, comando exato, status, stdout e stderr de cada execução.
- As contagens feitas à mão a partir dos quatro registros: 2, 1 e 1.
- Um log malformado e um log válido com contagens erradas, ambos rejeitados.
- O hash ou os bytes de events.log, iguais antes e depois de duas execuções válidas.

## Outras respostas boas

- Usar grep -c para cada nível depois de um grep -vE que não encontra linha inválida.
- Não basta: contar as linhas que contêm INFO. Isso ignora registros malformados e pode contar a palavra no campo errado.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
