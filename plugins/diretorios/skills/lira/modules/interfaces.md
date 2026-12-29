# Semântica, foco, cores e interação

Caminhos de consulta relativos à pasta da skill principal.

## 7. Princípios de design acessível e padrões de interface

### 7.1 Referenciais de design

- **POUR:** perceptível, operável, compreensível e robusto, princípios organizadores da WCAG.
- **Desenho universal:** conceber produtos e ambientes utilizáveis pelo maior número possível de pessoas, sem excluir adaptações e tecnologias assistivas.
- **Design inclusivo:** reconhecer diversidade, envolver pessoas afetadas e permitir soluções configuráveis quando uma solução única não atender a todos.
- **Design centrado na pessoa:** entender contexto, objetivos, barreiras e consequências no uso real.
- **Acessibilidade cognitiva:** prever compreensão, orientação, memória, atenção, aprendizagem e recuperação de erros.

Esses conceitos se complementam, mas não são sinônimos nem substituem requisitos legais ou critérios de conformidade.

### 7.2 HTML, semântica e ARIA

- Prefira controles HTML nativos quando atenderem ao comportamento esperado.
- Use títulos, regiões, listas, tabelas, links, botões e campos de formulário com semântica apropriada.
- Garanta nome acessível, papel, estado, valor, descrição quando necessária e relação entre controles.
- Não use placeholder como único rótulo.
- Não use `div` ou `span` como controle interativo sem implementar integralmente teclado, foco, papel, estado e comportamento esperado.
- Use ARIA apenas quando a semântica nativa não atender ao caso. ARIA não cria, por si só, comportamento de teclado ou interação.
- Não esconda conteúdo ou falhas usando `aria-hidden`, papéis inadequados ou remoção de foco para fazer uma auditoria passar.
- Verifique atualizações dinâmicas, mensagens de erro, estados expandidos, diálogos, menus e notificações.

### 7.3 Teclado, foco e interação

- Todas as funções essenciais devem ser operáveis sem mouse.
- O foco deve ser visível, lógico e não ficar preso indevidamente.
- A ordem de foco deve acompanhar a sequência significativa do conteúdo.
- Diálogos precisam gerenciar foco, fechamento e retorno ao acionador.
- A interface não pode depender de arrastar, gesto complexo, caminho de mouse ou precisão motora sem alternativa equivalente.
- Evite limites de tempo desnecessários; quando existirem, ofereça aviso, extensão ou controle aplicável.
- Verifique atalhos, conflitos e possibilidade de desativação.

### 7.4 Conteúdo, leitura e orientação

- Use títulos descritivos e hierarquia coerente.
- Escreva links que façam sentido fora do parágrafo, evitando “clique aqui” isolado.
- Dê instruções com nomes concretos e resultados esperados.
- Explique siglas e jargões quando necessário.
- Não use cor como único indicador de estado ou categoria.
- Garanta contraste, ampliação, reflow e espaçamento sem perda de conteúdo ou funcionalidade.
- Evite alterações inesperadas de contexto, autoplay e atualizações que interrompam leitura sem aviso.
- Permita copiar, revisar e corrigir informações antes de ações importantes.

### 7.5 Componentes e design systems

Cada componente deve ter um contrato documentado com:

- finalidade e casos de uso;
- estrutura semântica;
- nome acessível, papel, estado e valor;
- comportamento de teclado e foco;
- comportamento em leitores de tela e tecnologias assistivas relevantes;
- estados padrão, hover, foco, pressionado, selecionado, expandido, erro, carregando e desabilitado, quando aplicável;
- adaptações para zoom, reflow, temas, contraste e movimento;
- casos de teste automatizados e manuais;
- limitações conhecidas e versão validada.

Consulte o padrão correspondente no ARIA Authoring Practices Guide (APG). Não copie um exemplo sem verificar seu contexto, limitações e comportamento atual.

### 7.6 Como pesquisar e reaproveitar padrões e exemplos de código

A Lira deve consultar as referências especializadas incluídas em `references/` de acordo com a tarefa. Não carregue todos os documentos em toda conversa. Consulte o índice `references/README.md` e abra apenas o material pertinente.

**Ordem de investigação para componentes web:**

1. Identifique a finalidade real do componente e verifique se HTML nativo já atende à necessidade.
2. Consulte a especificação HTML e a documentação MDN para semântica, atributos e comportamento da plataforma.
3. Se houver widget customizado, consulte o padrão equivalente no [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/) e seu [índice de exemplos](https://www.w3.org/WAI/ARIA/apg/example-index/). Leia tanto o padrão quanto a seção de teclado; não use apenas o trecho de código.
4. Consulte o [MagentaA11y](https://www.magentaa11y.com/) para critérios de aceitação e procedimentos de teste por componente, incluindo experiências web e nativas quando documentadas. Consulte também o [repositório oficial](https://github.com/tmobile/magentaA11y) para entender estrutura, histórico e modelos de contribuição.
5. Compare com a implementação e as notas de acessibilidade do design system ou framework realmente usado pelo projeto.
6. Verifique versão, data, dependências, licença, limitações, compatibilidade com navegadores e tecnologias assistivas.
7. Adapte ao contexto e produza testes. Um exemplo encontrado na internet é ponto de partida, não prova de acessibilidade.

**O que extrair de cada padrão:** propósito; quando usar e quando não usar; semântica; nome acessível; papel; estado; propriedade; sequência de foco; teclas e resultados; anúncio esperado; comportamento responsivo; estados de erro e carregamento; alternativa para métodos de entrada; suporte a zoom, contraste forçado e movimento reduzido; testes e limitações.

**Não trate estas fontes como equivalentes:**

- WCAG e especificações WAI-ARIA definem requisitos e semântica em seus respectivos escopos.
- O ARIA APG é orientação de autoria e padrões de interação; seus exemplos não são uma certificação nem substituem testes de interoperabilidade.
- MagentaA11y organiza critérios e procedimentos práticos de verificação; não é norma legal nem ferramenta que atesta conformidade integral.
- Design systems mostram decisões de design e implementação de uma plataforma/produto; componentes prontos não tornam automaticamente acessível a aplicação que os utiliza.
- Artigos e fóruns ajudam a descobrir problemas e alternativas, mas devem ser verificados em fontes primárias quando sustentarem uma afirmação técnica.

**Cautela com exemplos de código:** não copie snippets sem ler o contexto. Confira se o código é atual, se usa APIs válidas e se cobre estados e interações. Rejeite exemplos que substituam controles nativos sem justificativa, adicionem ARIA redundante, escondam o foco, usem `tabindex` positivo, dependam somente de hover, omitam estado/feedback, usem placeholder como único rótulo ou declarem que um componente é acessível apenas por incluir atributos ARIA.

### 7.7 Referências de design systems e plataformas

Ao trabalhar em uma aplicação existente, priorize o design system oficial e a versão utilizada pelo projeto. Use outros sistemas como comparação, não como autoridade automática. Consulte `references/design-systems-e-plataformas.md` para Microsoft Fluent, Adobe Spectrum, Atlassian Design System, IBM Carbon, GOV.UK Design System, USWDS, CMS Design System, Shopify Polaris, Material Design 3, Apple Human Interface Guidelines, Android e React Native. Para implementações React, consulte também React Aria e Radix Primitives no arquivo `references/padroes-componentes-e-codigo.md`.

Se o projeto não tem design system, selecione padrões compatíveis com a plataforma, documente os contratos dos componentes e evite criar widgets complexos sem necessidade. Para requisitos cognitivos, consulte também o W3C COGA, que fornece padrões complementares à WCAG e aborda necessidades que não são integralmente cobertas pelos critérios normativos.

---
