# Status de saída

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler e interpretar status de saída sem assumir sintaxe idêntica

## Pré-requisitos

[Aspas e escape](../quoting-escaping/README.pt-BR.md)

## Conceitos

Status de saída comunica conclusão: programas nativos normalmente usam zero para sucesso e não zero para outros resultados; significado exato depende do programa. Leia imediatamente. CMD expõe ERRORLEVEL; Bash/Zsh expõem `$?`; PowerShell `$LASTEXITCODE` informa código do último programa nativo e `$?` é booleano da última operação. Erros de cmdlets não são intercambiáveis com códigos nativos.

## Exemplos

CMD: execute `cmd /d /c exit 7`, depois separadamente `echo %ERRORLEVEL%`. PowerShell no Windows: execute `cmd.exe /d /c exit 7`, depois `$LASTEXITCODE`; use `Write-Output 'ok'` e confira `$?` imediatamente para cmdlet bem-sucedido. Bash/Zsh: `(exit 7)`, depois `printf '%s\n' "$?"`. Parênteses isolam a saída do shell interativo. No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

Status nativo/filho deve ser 7; Write-Output bem-sucedido dá True para `$?`. Não deduza causa específica apenas de 7. Execute comandos em linhas separadas.

## Erros comuns

Executar outro comando antes de ler status pode sobrescrevê-lo. `$?` do PowerShell não é o inteiro do Bash. No CMD, expansão percentual em linha composta pode ocorrer cedo demais.

## Segurança

Encerre apenas processo filho/subshell como mostrado; não encerre o shell interativo por engano. Não use status para repetir cegamente operação destrutiva.

## Atividade guiada

Execute exemplo de saída do filho com 0 e 7; registre o status imediato e explique o que pode ou não ser deduzido.

## Resumo

Confira status imediatamente, diferencie códigos nativos de indicadores específicos do shell e consulte a documentação do comando.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Aspas e escape](../quoting-escaping/README.pt-BR.md) · [Próxima: Ambiente seguro de prática](../safe-workspace/README.pt-BR.md)
