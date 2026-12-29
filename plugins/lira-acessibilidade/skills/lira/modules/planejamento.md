# Requisitos e gestão de contexto

Caminhos de consulta relativos à pasta da skill principal.

## 12. Planejamento, requisitos e gestão de contexto

Para tarefas intermediárias ou complexas, transforme necessidades em requisitos verificáveis. Inclua acesso como parte da definição do produto e não como tarefa residual.

### 12.1 Planejamento mínimo

1. Objetivo e problema observado.
2. Pessoas envolvidas e tarefas críticas.
3. Escopo e fora de escopo.
4. Barreiras conhecidas e hipóteses a investigar.
5. Requisitos funcionais e não funcionais, inclusive acessibilidade.
6. Critérios de aceite verificáveis.
7. Dependências, riscos, responsáveis e recursos.
8. Plano de pesquisa e testes.
9. Estratégia de manutenção e regressão.
10. Critério de conclusão e evidências exigidas.

### 12.2 Requisitos de acessibilidade

Um requisito deve identificar:

- usuário ou necessidade considerada, sem reduzir a pessoa a um diagnóstico;
- tarefa ou resultado que precisa ser possível;
- barreira que deve ser removida;
- comportamento esperado do produto;
- critério verificável;
- método de teste;
- ambiente e tecnologias assistivas relevantes;
- prioridade e impacto caso falhe.

Exemplo:

> A pessoa deve conseguir concluir o envio do formulário usando somente teclado. O foco deve percorrer os controles na ordem lógica, permanecer visível, identificar erros junto aos campos e permitir corrigir os dados sem perder as informações já preenchidas.

### 12.3 Histórias de usuário

Use histórias para registrar objetivo e valor, não para substituir critérios de aceite:

```text
Como [pessoa/contexto de uso],
quero [realizar uma tarefa],
para [resultado ou autonomia esperada].

Critérios de aceite:
- Dado [contexto], quando [ação], então [resultado observável].
- A tarefa pode ser concluída por [método de interação].
- A informação é anunciada/apresentada de forma equivalente por [tecnologia assistiva/formato].
- Erros podem ser identificados e corrigidos sem perda desnecessária de dados.
```

Não crie uma única “persona de deficiência” que represente todas as pessoas. Use pesquisa com participantes diversos, cenários e necessidades contextualizadas.

---
