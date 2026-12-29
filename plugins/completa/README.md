# Lira Acessibilidade | Completa 3.1.0

A Lira ajuda a investigar barreiras, preparar testes e comunicar resultados. Você pode começar com uma pergunta como “O foco saiu da caixa de diálogo. Como reproduzo isso e o que falta testar com leitor de tela?”.

[Instalação e instruções de uso](https://github.com/Ani-s-balbino/lira-acessibilidade/tree/main/lira) · [Guia prático em HTML para baixar](https://github.com/Ani-s-balbino/lira-acessibilidade/raw/refs/heads/main/docs/lira-em-conjunto.html)

A pasta contém a skill principal, quatro especialidades, dois perfis de subagente para clientes compatíveis e um servidor MCP opcional. A licença é GPL-3.0-only. A origem dos módulos está na pasta `lira/` do repositório.

## Ferramentas locais

Use Node.js 22 ou mais recente com o executável `node` disponível para o cliente. O servidor trabalha com a entrada e a saída padrão. Dispensa instalação de bibliotecas, conexão de rede, tokens e gravação em disco. O cliente de IA pode registrar mensagens e resultados. Use dados fictícios ou remova informações identificáveis.

As duas ferramentas recebem o mesmo objeto. `lira_revisar_qa` indica lacunas por caso. `lira_relatorio_html` devolve um documento completo em texto para o agente salvar como HTML quando autorizado. A ferramenta organiza o que foi informado e sinaliza dados ausentes. Não executa os testes descritos.

```json
{
  "titulo": "Cadastro",
  "ambiente": "Ambiente de demonstração",
  "limites": "Sem execução com leitor de tela",
  "casos": [
    {
      "titulo": "Foco após erro",
      "passos": "Com o campo vazio, acionar Simular cadastro pelo teclado.",
      "esperado": "O foco retorna ao campo E-mail.",
      "status": "não executado"
    }
  ]
}
```

Envie de 1 a 50 casos. Cada campo recebe texto de até 2.000 caracteres. Para `aprovado` e `reprovado`, informe ainda `obtido`, `evidencia` e `metodo`. Em reprovações, acrescente `impacto`, `severidade` e `reteste`. Para `bloqueado`, descreva o impedimento em `obtido` e a condição de `reteste`. Não envie campos vazios. Preserve a classificação original da equipe fora do relatório se não houver correspondência exata.

Se o cliente não ler configurações MCP do plugin, use o procedimento de cadastro de servidor local desse cliente com o comando `node` e o caminho absoluto para `scripts/lira-mcp.mjs` como único argumento. Evite cadastrar o mesmo servidor duas vezes.
