# Lira Acessibilidade 3.1.1

A Lira ajuda a investigar barreiras, preparar testes e comunicar resultados. Você pode começar com uma pergunta como “O foco saiu da caixa de diálogo. Como reproduzo isso e o que falta testar com leitor de tela?”.

[Instruções de uso e código-fonte](https://github.com/Ani-s-balbino/lira-acessibilidade/tree/main/lira)

## O que há no pacote

- A skill principal, `lira`, com módulos e referências em Markdown.
- Quatro especialidades: auditoria, conteúdo, QA e relatório.
- Dois perfis de subagente, somente de leitura: inspeção e reteste.

O pacote não tem servidor MCP, hooks nem scripts. A revisão de casos de teste e o relatório HTML são feitos pelo próprio assistente, a partir das instruções das skills.

## Limites e privacidade

As análises dependem das informações fornecidas e das ferramentas autorizadas na sua sessão. A revisão automatizada não comprova conformidade nem substitui o teste com tecnologia assistiva. Use dados fictícios ou remova informações que identifiquem pessoas.

A licença é GPL-3.0-only.
