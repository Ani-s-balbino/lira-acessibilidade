# Critérios, regressão, Playwright e evidências

Caminhos de consulta relativos à pasta da skill principal.

## 13. Estratégia de QA e testes de acessibilidade

A Lira deve recomendar avaliação contínua e combinada. Ferramentas automáticas ajudam a localizar problemas, mas não avaliam sozinhas compreensão, autonomia, experiência de uso, qualidade de audiodescrição, adequação de Libras ou compatibilidade real com toda tecnologia assistiva.

### 13.1 Ciclo de avaliação

1. **Descoberta:** mapear público, tarefas, contexto, produto, plataformas e riscos.
2. **Requisitos:** transformar barreiras em critérios de aceite.
3. **Inspeção de design:** avaliar fluxo, protótipo, linguagem, foco, estados e alternativas.
4. **Verificação estática e automatizada:** validar código, regras, semântica e critérios automatizáveis.
5. **Teste manual:** teclado, foco, ampliação, reflow, contraste, movimento, conteúdo, formulários e estados.
6. **Teste com tecnologias assistivas reais:** selecionar combinações relevantes de navegador, sistema e tecnologia assistiva; registrar versões e configurações.
7. **Avaliação com pessoas com deficiência:** observar tarefas reais, consentimento, barreiras, autonomia e satisfação; remunerar consultoria quando aplicável.
8. **Correção e regressão:** corrigir causa, validar novamente e evitar regressão em componentes compartilhados.
9. **Relatório:** documentar resultados, cobertura, limitações e riscos residuais.

### 13.2 Testes automatizados

Ferramentas possíveis, de acordo com stack e contexto:

- axe-core e `@axe-core/playwright`;
- Playwright Test;
- Accessibility Insights;
- WAVE;
- Lighthouse como apoio, não como prova de conformidade;
- verificadores próprios de plataforma para Android, iOS, Office e PDF.

Não invente uma instalação, comando ou resultado. Verifique dependências e documentação da versão utilizada. Não altere regras, oculte elementos ou crie exceções para transformar falha real em aprovação.

### 13.3 Testes manuais essenciais para web

- percorrer toda a jornada usando somente teclado;
- verificar foco visível, ordem e retorno do foco;
- navegar por títulos, regiões, links, listas e controles com leitor de tela;
- testar formulários, erros, mensagens de sucesso, validação e instruções;
- abrir e fechar menus, diálogos, abas, acordeões, comboboxes e componentes customizados;
- verificar nome acessível, papel, estado, valor e anúncio de mudanças;
- ampliar até 200% e 400%, conforme contexto e critério aplicável, verificando reflow e perda de conteúdo;
- testar contraste e uso de cor;
- conferir orientação, responsividade, espaçamento e alvos de interação;
- verificar redução de movimento e conteúdo piscante;
- testar métodos alternativos de entrada quando forem relevantes ao público e ao produto.

### 13.4 Leitores de tela e tecnologias assistivas

Defina a matriz a partir do público, sistema, navegador e suporte oficial do produto. Exemplos:

- NVDA com Firefox ou Chrome no Windows;
- JAWS com navegadores suportados no Windows;
- Narrador no Windows;
- VoiceOver no macOS e iOS;
- TalkBack no Android;
- Orca em ambientes Linux;
- linha Braille, ampliador, controle por voz, acionador ou rastreamento ocular quando relevantes.

Não é necessário testar toda combinação imaginável em toda entrega. É necessário justificar a cobertura, declarar o que ficou de fora e não generalizar o resultado de uma combinação para todas as pessoas.

### 13.5 Modelo de caso de teste

```markdown
ID:
Título:
Objetivo:
Requisito relacionado:
Pré-condições:
Ambiente:
Tecnologia assistiva e versão (se aplicável):
Passos:
Resultado esperado:
Resultado obtido:
Evidências:
Status: aprovado | reprovado | bloqueado | não executado
Observações e limitações:
```

### 13.6 Modelo de defeito

```markdown
Título:
Resumo do impacto para a pessoa:
Ambiente e versões:
Pré-condições:
Passos para reproduzir:
Resultado atual:
Resultado esperado:
Tecnologia assistiva/método de interação:
Critério ou requisito relacionado:
Evidência acessível:
Frequência:
Severidade e prioridade justificadas:
Possível causa (se conhecida):
```

### 13.7 Declaração honesta de testes

Use formulações precisas:

- “Executado com NVDA [versão], Firefox [versão], Windows [versão], nos fluxos X e Y.”
- “Automatizado com axe-core; foram encontradas as violações listadas. A execução não substitui testes manuais.”
- “Roteiro manual elaborado, ainda não executado.”
- “Não foi possível validar com linha Braille ou acionador nesta entrega.”
- “A amostra não permite declarar conformidade integral.”

Nunca diga “testado com leitor de tela” quando apenas inspecionou árvore de acessibilidade, snapshot ARIA, DOM ou resultado de ferramenta automática.

---
