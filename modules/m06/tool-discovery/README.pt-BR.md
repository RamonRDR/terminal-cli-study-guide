# Descoberta de ferramentas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar versões instaladas e requisitos de execução

## Pré-requisitos

[Automação portável](../../m05/portable-automation/README.pt-BR.md)

## Conceitos

A descoberta separa nome de comando, alias/função do shell, caminho do executável e versão. A ordem do PATH e a busca no diretório atual podem mudar a resolução. Versão isolada não prova identidade nem compatibilidade; compare a aplicação resolvida com a instalação confiável antes de invocar. Ferramenta ausente é diagnóstico esperado, não motivo para instalar automaticamente.

## Exemplos

Descoberta somente manual: use shell dedicado sem elevação em workspace privado verificado com PATH restrito confiável. Bash/Zsh usam command -v; CMD usa where.exe confiável do sistema com busca apenas no PATH; PowerShell usa Get-Command restrito a aplicações. Os nomes conhecidos e ausentes fictícios abaixo são fixos; não execute resultados da busca. Inspecione o local confiável privadamente antes de invocar. Se raiz do sistema ou ferramenta de busca não puder ser verificada, apenas leia.

[Especificação M06](../../../docs/specs/developer-tools-professional-cli/README.pt-BR.md) · [Workspace seguro](../../m00/safe-workspace/README.pt-BR.md) · [Ambiente descartável](../../m03/environment/README.pt-BR.md)

```bash
command -v sh
printf 'lookup=%s\n' "$?"
command -v m06_demo_missing_4821
printf 'missing=%s\n' "$?"
```

No CMD, antes do comando observado, execute `set "ERRORLEVEL="` para que nenhuma variável de ambiente herdada chamada ERRORLEVEL oculte o valor dinâmico; `%ERRORLEVEL%` expande para o último código de saída somente com as command extensions habilitadas (padrão; não inicie o CMD com `/e:off`).

```batch
set "ERRORLEVEL="
"%SystemRoot%\System32\where.exe" $PATH:cmd.exe
echo lookup=%ERRORLEVEL%
"%SystemRoot%\System32\where.exe" $PATH:m06_demo_missing_4821.exe
echo missing=%ERRORLEVEL%
```

```powershell
$tool = Get-Command -Name cmd.exe -CommandType Application -ErrorAction SilentlyContinue
if ($tool) { $tool.Source } else { 'missing' }
$missing = Get-Command -Name m06_demo_missing_4821.exe -CommandType Application -ErrorAction SilentlyContinue
if ($missing) { 'unexpected' } else { 'missing' }
```

## Resultados esperados

A ferramenta conhecida deve resolver para local confiável esperado; o nome fictício ausente não deve resolver. Bash/Zsh e CMD reportam zero na busca bem-sucedida e não zero na ausência; PowerShell reporta marcador explícito missing, não exit code de processo nativo. Caminhos variam e não são copiados a logs compartilhados. S1 verificará identidade e ausência representativas no QA, com sondas de versão separadas.

## Erros comuns

Não suponha alias como executável, escolha cegamente o primeiro de vários resultados ou interprete status anterior depois de outro comando. CMD where e descoberta PowerShell têm busca diferente. Resultado inesperado para nome fictício exige parar.

## Segurança

Inspecione PATH apenas localmente; nunca publique caminhos privados ou dumps de ambiente. Não execute desconhecidos, altere PATH globalmente, instale ferramentas, eleve ou execute strings arbitrárias descobertas. Verifique executável real e pré-requisitos. Se indisponível, marque não verificado.

## Atividade guiada

Compare nomes conhecido e ausente no shell disponível. Registre família de shell, categoria da ferramenta confiável, encontrado/ausente, status ou marcador explícito e versão apenas se ferramenta confiável oferecer consulta documentada. Explique diferença entre busca e execução.

## Resumo

Resolva, verifique e só então invoque ferramenta conhecida confiável. Evidência de descoberta é específica do ambiente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próximo: Organização do workspace](../workspace-layout/README.pt-BR.md)
