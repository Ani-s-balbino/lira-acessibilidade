# Como atualizar e distribuir a Lira Acessibilidade

O arquivo `VERSION` contém a versão atual. A pasta `lira/` é a fonte da skill principal. Edite as especialidades e o servidor em `plugins/completa/`. A sincronização copia a base para as duas edições de plugin e o servidor para `mcp/` e `desktop/`. Os manifestos de cada cliente ficam separados.

## Preparar uma versão

Use Python 3.10 ou posterior, Node.js 22 ou posterior, npm e Git. Na raiz do projeto, confira a branch e as alterações existentes. Faça uma cópia das personalizações antes de regenerar os arquivos derivados. O script modifica o diretório atual do projeto, sem criar commits ou publicar em serviços externos.

Para atualizar, escolha um número superior ao atual e escreva o resumo da alteração. Este exemplo ilustra uma versão futura.

```powershell
python tools/release.py --versao 3.1.1 --nota "Melhora as instruções de reteste de formulários."
```

O script atualiza a identificação do software, a data da distribuição, os manifestos, a documentação, o histórico e as cópias de execução. A data de revisão das fontes normativas é independente. Se houver erro depois da atualização, corrija o problema e rode o comando sem argumentos para manter o número já escolhido.

Quando mudar o conteúdo sem trocar a versão, sincronize as cópias.

```powershell
python tools/sync.py
```

Para conferir a versão e executar os testes de estrutura e do servidor sem gerar os pacotes, use a opção de verificação.

```powershell
python tools/release.py --verificar
```

Para empacotar a versão atual, execute o comando abaixo. O resultado fica em `dist/vVERSÃO/`. Repetir a operação substitui os artefatos gerados para esse número somente na pasta local. Preserve os arquivos que já tiver distribuído e atribua uma nova versão a qualquer alteração publicada.

```powershell
python tools/release.py
```

O script confere os hashes, a ausência de servidor nos pacotes de diretório e a inicialização das quatro cópias do servidor. Confira as alterações, os [testes de navegador](verificacao.md) e os [roteiros de integração](../lira/evals/plugin.md). Antes de compartilhar, confira o arquivo `SHA256SUMS.txt` e o hash do download. No PowerShell, substitua o nome de exemplo pelo arquivo baixado.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath ./arquivo.zip
```

## GitHub

Após a revisão, registre e envie as alterações aprovadas. Crie uma release no GitHub com a tag correspondente ao conteúdo de `VERSION` e anexe os arquivos gerados, incluindo a lista de hashes. Confira o commit de destino. Os arquivos automáticos de código-fonte não contêm os pacotes de distribuição.

## Diretórios de plugins

O ZIP Anthropic mantém os perfis em `agents/`. O ZIP OpenAI segue o [fluxo oficial de conversão](https://developers.openai.com/plugins/guides/submit-claude-plugin) de um arquivo Claude, com o manifesto `.claude-plugin/plugin.json`. As rotinas dos perfis ficam dentro das skills de auditoria e QA. Confira o manifesto convertido no portal. Ambas as variantes dispensam MCP. Em cada diretório, atualize o cadastro existente quando houver um, respeitando revisões em andamento. [Referência de plugins da Anthropic](https://code.claude.com/docs/en/plugins-reference).

## npm e MCP Registry

Valide a identidade com `npm whoami`. Confira se aceita a exposição dos metadados públicos. O pacote só aparece no npm depois de uma publicação autorizada. Se o identificador estiver ocupado, escolha outro e ajuste também o campo identifier de server.json e os testes. Na pasta de saída, confira o conteúdo do único arquivo tgz, sem publicar.

```powershell
npm publish --dry-run --ignore-scripts (Get-Item ./lira-acessibilidade-*.tgz).FullName
```

A publicação efetiva usa o mesmo arquivo com `--access public` no lugar de `--dry-run`, após revisão e autenticação. Depois, confirme que a versão está disponível no npm, que o mcpName coincide com o nome do servidor e que o namespace corresponde à conta GitHub. Na pasta `mcp/`, valide o cadastro com a ferramenta oficial.

```powershell
mcp-publisher validate server.json
```

A validação envia os metadados públicos ao serviço. Para publicar, siga o [guia do MCP Registry](https://modelcontextprotocol.io/registry/quickstart) e autorize o acesso ao GitHub no fluxo próprio do registro. A validação por si só não cria o cadastro.

## Claude Desktop

O arquivo MCPB é um ZIP com o manifesto na raiz, ícone PNG, licença, instruções e servidor local. O ZIP Desktop inclui o MCPB pronto para abrir. A extensão não é assinada. Valide o manifesto com o [utilitário oficial MCPB](https://github.com/anthropics/mcpb), confira o conteúdo e teste em uma instalação do Claude Desktop antes da submissão ao diretório.
