# Fluxos CLI reproduzíveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar entradas, versões, saídas e etapas repetíveis

## Pré-requisitos

[Dados estruturados na CLI](../structured-data/README.pt-BR.md)

## Conceitos

Fluxo reproduzível registra intenção, entradas sanitizadas, versão runtime/shell, contexto cwd, operação, resultado esperado, status e efeitos. Repetibilidade exige comparar observações sob mesmas premissas, não apenas rodar duas vezes. Registro só é evidência quando baseado em execução observada.

## Exemplos

Use workspace privado novo verificado e prepare somente demo report.txt com linha ASCII ready e quebra final, como em organização workspace. Verifique ferramentas de leitura confiáveis e inventário; execute bloco somente leitura correspondente duas vezes no shell dedicado. Bloco texto final é registro ilustrativo a preencher após observar, não evidência já obtida. Registre versão do shell separadamente, sem caminhos privados.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```bash
cat './demo report.txt'
printf 'status=%s\n' "$?"
```

No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

```batch
set "ERRORLEVEL="
type "demo report.txt"
echo status=%ERRORLEVEL%
```

```powershell
try {
    Get-Content -LiteralPath './demo report.txt' -ErrorAction Stop
    'status=ok'
} catch {
    'status=failed'
}
```

```text
input=demo report.txt
expected=ready
observed=ready
status=ok
repeat=2
effect=read-only
```

## Resultados esperados

Ambas leituras devem produzir ready e sucesso (zero nativo Bash/Zsh e CMD, ok explícito PowerShell). Registre linhas lógicas e fixture própria/inventário intactos; quebras de linha podem diferir. Se qualquer leitura falhar, fluxo não reproduzido. S4 dará evidência representativa repetida de dados estruturados com validação semântica independente.

## Erros comuns

Não copie esperado para observado sem executar, compare duração como se fosse saída exata ou conte sonda de versão como fluxo aprovado. Não alegue igualdade de bytes por texto lógico apenas.

## Segurança

Não registre ambiente completo, caminhos privados absolutos, segredos ou logs pessoais brutos. Sem mutação, instalação ou comandos arbitrários. Pare se identidade/conteúdo fixture ou premissas diferirem; verifique inventário antes/depois, limpe somente estado próprio conhecido.

## Atividade guiada

Preencha dois registros de observação com versão, saída esperada e observada, status explícito e efeitos. Se indisponível, marque não executado e compare contrato proposto no papel. Explique como entrada ausente ou mutação inesperada invalida repetibilidade.

## Resumo

Repita mesmo contrato com evidência observada; fluxo reproduzível explicita premissas e efeitos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Dados estruturados na CLI](../structured-data/README.pt-BR.md) · [Próximo: Práticas profissionais de CLI](../professional-practice/README.pt-BR.md)
