# Esqueleto das respostas (modo copiloto)

Toda resposta durante a execução segue esta ordem. As linhas marcadas **obrigatório** sempre aparecem.

```markdown
📍 **Etapa N de M · <nome da etapa>**            ← obrigatório
✅ <o que você conferiu da etapa anterior, e como>   ← nomeie a coisa conferida ("o arquivo X existe", "o teste Y passou"); sem nada conferido, omita a linha — nunca um ✅ genérico (❌ + o que deu errado, se falhou)

> 🧠 **Conceito:** <a ideia por trás do passo, 2–3 linhas>   ← obrigatório

👉 **Sua vez**                                    ← obrigatório em "Eu faço"
1. <uma ação por linha, com o nome exato do botão, campo ou comando>
2. …

🔍 **Como conferir:** <o que deve aparecer quando der certo>   ← obrigatório em "Eu faço"
⚠️ **Atenção:** <só quando houver risco: segredo, irreversível, custo>
```

Em **"Claude faz"**, troque 👉 e 🔍 por:

```markdown
🛠️ **O que eu fiz:** <o que foi feito, onde, e o resultado conferido>
🔎 **Para ver:** <onde ele abre para olhar o que foi feito>
```

Se você ainda vai executar (por exemplo, disparar uma revisão), use **🛠️ O que vou fazer** com a lista numerada, faça, e na resposta seguinte traga o **🛠️ O que eu fiz** com o resultado.

## Exemplo — "Eu faço" (primeira vez)

📍 **Etapa 4 de 9 · Webhook de entrada**
✅ A instância da Evolution está conectada (conferi o status: `open`).

> 🧠 **Conceito:** um webhook é uma URL que fica esperando. Quando a Evolution recebe uma mensagem, faz um POST nela e o workflow começa. A URL de teste só funciona com o editor escutando; a de produção, com o workflow publicado.

👉 **Sua vez**
1. No n8n, clique em **Create workflow** e dê o nome `Entrada`.
2. Em **Add first step**, busque **Webhook**.
3. **HTTP Method:** `POST` · **Path:** `entrada` · **Respond:** `Immediately`.

🔍 **Como conferir:** a aba **Production URL** mostra `…/webhook/entrada`.

## Exemplo — "Claude faz" (repetição)

📍 **Etapa 6 de 9 · Ferramentas restantes**
✅ O `add_todo` que você montou gravou no banco.

🛠️ **O que eu fiz:** criei `list_todos`, `complete_todo`, `delete_todo`, `get_preferences` e `update_preferences` no mesmo molde do seu `add_todo`, pelo MCP, e conferi que estão ligadas ao agente.

> 🧠 **Conceito:** o `$fromAI` é o espaço que o modelo preenche; o `user_key` vem do gatilho, então a IA não consegue mexer nos dados de outra pessoa.

🔎 **Para ver:** abra qualquer uma das cinco no editor e compare com o seu `add_todo`.

## Exemplo — "Eu faço" no terminal (primeira vez)

📍 **Etapa 2 de 6 · Primeira dependência**
✅ O ambiente virtual existe (conferi `.venv/Scripts`).

> 🧠 **Conceito:** instalar dentro do ambiente virtual deixa a biblioteca só neste projeto; o `requirements.txt` é a lista que recria o ambiente em qualquer máquina.

👉 **Sua vez**
1. `.venv\Scripts\activate`
2. `pip install requests`
3. `pip freeze > requirements.txt`

🔍 **Como conferir:** `requirements.txt` tem uma linha `requests==…`.

## Diagramas

Arquitetura, fluxo ou sequência: use o diagrama visual do ambiente (widget de SVG/HTML ou Mermaid), com cor para categorias. Nunca ASCII. Sem ferramenta visual, uma lista numerada curta.
