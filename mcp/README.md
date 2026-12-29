# Lira Acessibilidade | MCP

O servidor local usa Node.js 22 ou posterior e o transporte stdio. A ferramenta `lira_revisar_qa` identifica campos ausentes. A ferramenta `lira_relatorio_html` devolve um documento HTML como texto. Elas trabalham somente com os registros recebidos, sem abrir sites ou gravar arquivos. O cliente pode manter histórico. Retire dados pessoais e segredos dos registros.

## Usar o ZIP sem cadastro no npm

Extraia o ZIP de MCP numa pasta permanente. No cliente que aceita servidores locais, informe `node` como comando e o caminho absoluto do arquivo `lira-mcp.mjs` como argumento. No Windows, se a pasta escolhida for `C:\Ferramentas\Lira`, o exemplo abaixo ilustra a configuração de clientes que usam a chave `mcpServers`.

```json
{
  "mcpServers": {
    "lira-acessibilidade": {
      "command": "node",
      "args": ["C:/Ferramentas/Lira/lira-mcp.mjs"]
    }
  }
}
```

Reinicie o cliente e confirme se as duas ferramentas aparecem. Peça “Use lira_revisar_qa para identificar o que falta neste caso” com o [exemplo do manual](https://github.com/Ani-s-balbino/lira-acessibilidade/tree/main/plugins/completa). Confira o histórico de chamadas. Um resultado em texto produzido sem chamada não confirma a integração.

## Usar o arquivo npm

Na pasta que contém o único arquivo `.tgz` da release, instale o pacote local com PowerShell.

```powershell
npm install --global --ignore-scripts (Get-Item ./lira-acessibilidade-*.tgz).FullName
```

O executável se chama `lira-acessibilidade`. O servidor aguarda mensagens JSON-RPC pela entrada padrão. Não há interface gráfica. Para clientes que exigem executáveis nativos no Windows, prefira o comando `node` descrito acima.

A disponibilidade do arquivo no GitHub independe de publicação no npm e no MCP Registry. Confira a autoria e a versão antes de instalar de um registro público. [Projeto e código-fonte](https://github.com/Ani-s-balbino/lira-acessibilidade).
