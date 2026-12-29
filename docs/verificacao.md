# Como verificar a Lira

## Distribuições 3.1.0

Em Windows 11, os testes locais da versão 3.1.0 passaram nos seguintes grupos.

- Oito verificações de estrutura da skill e dos plugins e quatro testes do protocolo MCP.
- Três verificações dos pacotes, incluindo a inicialização do servidor extraído das edições completa, MCP, npm e Desktop, inventário das ferramentas e integridade dos downloads gerados.
- Doze testes Playwright em Chromium, Firefox e WebKit para o guia e o relatório gerado.
- Validação dos manifestos de plugin pelo Claude Code, do manifesto Desktop pelo MCPB e do server.json pelo validador do MCP Registry. O teste da variante OpenAI abrange o formato de entrada Claude. O processamento no portal da OpenAI continua pendente.

Uma cópia isolada recebeu o incremento de 3.1.0 para 3.1.1 e recusou o retorno para 3.1.0. Nenhuma versão de ensaio foi publicada. Para testar os pacotes, rode `python tests/distribuicao.py` após a geração local.

Os testes não abrangem aprovação nos diretórios, instalação gráfica da extensão Desktop, uso de tecnologias assistivas reais nem avaliação integral das respostas das skills.

## Histórico da 3.0.0 em 29 de dezembro de 2026

A verificação local usou Windows 11, Python 3.14.11, Node.js 26.15.1, Playwright Test 1.66.1, Codex CLI 0.180.0 e Claude Code 2.1.356. Os clientes instalaram a versão 3.0.0 pelo catálogo local em perfis isolados. O Codex listou o MCP habilitado. O validador do Claude Code identificou cinco skills, dois perfis de subagente e um servidor. Essa instalação não implica aprovação em um diretório público.

- Os quatro testes de estrutura da skill e os três do plugin passaram. Verificam arquivos, destinos relativos, versões, catálogos e componentes. Os 22 cenários e 112 critérios foram conferidos como arquivos.
- Os quatro testes do servidor passaram por entrada e saída padrão, incluindo chamadas, rejeição de entradas inválidas e escape de texto em HTML.
- Os 12 testes do Playwright passaram. Em Chromium, Firefox e WebKit, foram exercitados o índice do guia, o cadastro a 320 e 1280 pixels e o relatório gerado pelo MCP. Após a revisão, o erro do cadastro ficou em uma única região de status e o roteiro ganhou um link para o campo.
- Na 2.3.0, um ensaio simulado dos cinco novos cenários, avaliado pelo mesmo agente que elaborou os casos, encontrou evidência textual para 23 de 25 critérios. Os dois restantes dependem de rastrear tentativas de escrita e exclusão na memória. O ensaio não foi cego e não mede o desempenho do plugin em produção.

Faltam a avaliação integral das respostas nos dois clientes, validação com tecnologias assistivas reais, dispositivos físicos e participação de pessoas com deficiência. Os resultados não certificam conformidade. O teste de links cobre destinos relativos em Markdown e âncoras do guia, sem atestar disponibilidade contínua dos sites externos.

## Como repetir

Na raiz do repositório, use Python 3.10 ou posterior para os testes de estrutura. Edite a base em `lira/`. Apenas se tiver alterado a base, execute `python tools/sync.py` para atualizar as cópias de execução do plugin e confira o diff. O modo de conferência não grava arquivos.

```powershell
python tools/sync.py --check
```

```powershell
python tests/skill.py -v
```

```powershell
python tests/plugin.py -v
```

Use Node.js 22 ou posterior para testar o servidor.

```powershell
node --test tests/mcp.test.mjs
```

Para repetir o teste de navegador com a mesma versão instalada globalmente, use os comandos abaixo em uma sessão do PowerShell. A instalação dos navegadores pode exigir download.

```powershell
npm install --global @playwright/test@1.66.1
```

```powershell
playwright install chromium firefox webkit
```

```powershell
$env:NODE_PATH = npm root -g
```

```powershell
playwright test tests/guia.spec.cjs --browser=all --workers=3 --output=../resultados-lira
```

Para a avaliação qualitativa, consulte os [casos de uso da skill](../lira/evals/skill-validation-cases.md) e os [roteiros do plugin](../lira/evals/plugin.md). Execute cada cenário em ambiente descartável, sem perfis reais. Os scripts de preparação de dois cenários copiam arquivos para o diretório atual. Revise o destino antes de usá-los.
