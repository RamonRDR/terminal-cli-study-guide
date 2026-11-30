# Aspas e escape

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Prever argumentos literais e expandidos entre shells

## Pré-requisitos

[Ajuda e descoberta](../help-discovery/README.pt-BR.md)

## Conceitos

Aspas protegem espaços e controlam expansão. No Bash/Zsh, aspas simples são literais e duplas permitem expansão de parâmetros; barra invertida pode escapar um caractere. No PowerShell, strings com aspas simples são literais (duplique aspas simples internas), duplas expandem variáveis e o acento grave é escape. CMD não agrupa com aspas simples; aspas duplas e circunflexo dependem do contexto, variáveis percentuais expandem mesmo entre aspas duplas. Programas nativos podem interpretar argumentos novamente. Evite entrada não confiável em comandos.

## Exemplos

CMD (linhas separadas): `set "name=student"`, depois `echo %name%`, depois `echo ^&`. PowerShell: `$name = 'student'`; `Write-Output '$name'`; `Write-Output "$name"`. Bash/Zsh: `name=student`; `printf '%s\n' '$name' "$name"`. Use somente exemplos do seu shell.

Exemplos são expectativas didáticas, não alegações gerais de compatibilidade. Veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md); somente casos fixos dos runners são testados.

## Resultados esperados

CMD imprime student e um e comercial; PowerShell e Bash/Zsh mostram $name literal e student expandido em linhas separadas. Echo no CMD tem sintaxe própria e pode manter aspas duplas.

## Erros comuns

Aspas simples no CMD são caracteres comuns. Expansão sem aspas pode dividir ou aplicar glob no Bash; regras de argumentos nativos PowerShell variam por versão. Aspas abertas podem gerar prompt de continuação.

## Segurança

Use dados fixos inofensivos. Não construa comandos de texto não confiável nem use eval/Invoke-Expression. Cancele continuação acidental com Ctrl+C em vez de acrescentar texto desconhecido.

## Atividade guiada

Preveja saída literal ou expandida antes de executar o exemplo adequado. Troque student por valor com espaço e preserve-o como um argumento quando aplicável.

## Resumo

Aspas são regras de parsing específicas do shell, não escape universal de texto.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ajuda e descoberta](../help-discovery/README.pt-BR.md) · [Próxima: Status de saída](../exit-status/README.pt-BR.md)
