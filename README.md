# Lira Acessibilidade

**Versão 3.1.0** · [Baixar a release mais recente](https://github.com/Ani-s-balbino/lira-acessibilidade/releases/latest) · [Manual da Lira](lira/README.md)

A Lira ajuda a investigar barreiras, preparar testes e comunicar o que foi observado. Você pode começar com uma pergunta como “Uso teclado e o foco desaparece ao fechar o diálogo. Como registro esse problema e confiro a correção?”.

## Qual arquivo baixar?

Na página da release, procure o título **Assets**. Cada nome começa com `lira-acessibilidade`. Os arquivos automáticos **Source code** contêm o repositório inteiro.

1. **Completa.** Para trabalhar no Codex ou Claude Code com a skill principal, quatro especialidades e duas ferramentas locais de QA, use o [catálogo e o passo a passo de instalação](lira/README.md#instalação). O ZIP `completa` contém o plugin para importação manual em clientes compatíveis. Node.js 22 ou posterior é necessário para o servidor.
2. **Diretórios públicos.** O ZIP `anthropic` reúne as skills e dois perfis de subagente. O ZIP `openai` integra as rotinas desses perfis às skills de auditoria e QA. Ambos dispensam servidor local. São pacotes para revisão pelos diretórios. A disponibilidade nesta página não indica aprovação. [Privacidade e suporte desta edição](plugins/diretorios/INFORMACOES.md).
3. **MCP.** Para quem já usa um cliente MCP e só quer as duas ferramentas locais, o ZIP `mcp` inclui o servidor, o pacote npm e os metadados do registro. O arquivo `.tgz` também pode ser baixado separadamente. [Como configurar o servidor](mcp/README.md).
4. **Desktop.** Para o Claude Desktop, baixe e abra o arquivo `.mcpb`. O ZIP `desktop` inclui essa mesma extensão e o guia de instalação. [Como instalar a extensão](desktop/README.md).

Escolha uma forma de fornecer o servidor em cada cliente. Ativar o MCP do plugin completo junto com a extensão Desktop ou um segundo servidor avulso pode duplicar ferramentas.

## Quem já usava a Lira

A coleção [Ani-s-balbino/skills](https://github.com/Ani-s-balbino/skills) conserva a distribuição anterior. O novo identificador é `lira-acessibilidade@lira-catalogo`. Se tiver `lira@ani-skills`, preserve adaptações e desative a versão antiga no cliente antes de habilitar a nova. Se preferir só a [skill independente](lira/README.md#skill-independente-no-codex-ou-claude-code), copie a pasta `lira/` completa.

## Trabalhar com a Lira

- [Guia interativo em HTML para baixar](https://github.com/Ani-s-balbino/lira-acessibilidade/raw/refs/heads/main/docs/lira-em-conjunto.html). Use um cadastro fictício para experimentar teclado, erros e foco. O guia mostra como aproveitar Impeccable, Spec Kit, Superpowers, Playwright Test e skills pessoais.
- [Ferramentas de QA e exemplo de entrada](plugins/completa/README.md). A Lira identifica campos ausentes e organiza dados em HTML. Quem executa o teste registra as evidências.
- [Atualizar versões, validar e gerar pacotes](docs/distribuicao.md)
- [Histórico](lira/reports/changelog.md) · [Testes e limites](docs/verificacao.md) · [Suporte](SUPPORT.md) · [Segurança](SECURITY.md) · [Contribuições](CONTRIBUTING.md)

A automação não reproduz a experiência de uma pessoa com deficiência. Indique o que foi testado com tecnologia assistiva real e o que continua pendente. Use dados fictícios ao experimentar ou divulgar um caso.

Autoria de Anicler Santana Balbino. [Licença GPL-3.0](LICENSE).
