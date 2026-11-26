# Skill `quack` (antes `copiloto`) — Plano de implementação

> **Para quem executa:** siga `superpowers:writing-skills` (RED → GREEN → REFACTOR para documentação). Passos em checkbox (`- [ ]`).

**Objetivo:** uma skill pessoal que conduz qualquer feature/projeto no modo copiloto, da descoberta até a revisão.

**Arquitetura:** `SKILL.md` orquestra e chama `superpowers:brainstorming` → `superpowers:writing-plans` → a execução copiloto (definida nesta skill) → `superpowers:requesting-code-review`. Três arquivos de apoio carregados sob demanda: `resposta.md`, `seguranca.md`, `diario.md`.

**Tecnologia:** Markdown com frontmatter YAML (formato de skill do Claude Code). Testes com subagentes (cenários de pressão), como manda o `writing-skills`.

**Spec:** [DESIGN.md](DESIGN.md)

## Restrições globais

- Pasta: `~/.claude/skills/copiloto/` (depois virou o plugin `quack`). Nada específico de n8n, de linguagem ou do Zacretário no texto da skill.
- Frontmatter: `name: copiloto`; `description` começa com "Use when…", diz só **quando** usar (nunca resume o fluxo), máx. 1024 caracteres. Ler `writing-skills/references/discovery.md` antes de escrever o frontmatter.
- Botões com os textos **"Eu faço"** / **"Claude faz"**; recomendação pela regra "primeira vez é sua, repetição pode ser minha; na dúvida, Eu faço".
- Esqueleto das respostas na execução, nesta ordem: `📍` `✅/❌` `🧠 Conceito` `👉 Sua vez` `🔍 Como conferir` `⚠️ Atenção` (só com risco).
- A skill **para na revisão**: não faz push, PR nem merge.
- Diário em `<pasta de projetos>/_aprendizado/<projeto>.md`, nunca dentro do repositório sem pedido explícito.
- Diagramas: widget visual (SVG/Mermaid) quando o ambiente tiver; nunca ASCII.
- Idioma das respostas: o do usuário. Texto da skill em português (o usuário é o leitor e o mantenedor).

## Foco da revisão

1. Usuário diz "faz você" numa etapa que é **primeira vez** → a skill aceita (o botão é escolha dele), mas ainda explica o conceito depois.
2. Etapa que exige **senha/chave/token** → nunca pedir o valor no chat; o usuário digita no destino.
3. Ambiente **sem botões** (CLI puro) → a mesma pergunta em texto, com as duas opções.
4. Projeto **sem git** ou pasta vazia (começar do zero) → o fluxo funciona; a revisão final lê os arquivos em vez de um diff.
5. Pasta de projetos **desconhecida** → perguntar uma vez e guardar na memória; não inventar caminho.

---

### Task 1: RED — comportamento sem a skill

**Arquivos:** nenhum na skill. Resultados na pasta temporária da sessão (rascunho, não versionado).

- [ ] **Passo 1:** escrever 5 cenários curtos, cada um com o contexto "o usuário quer aprender fazendo; trabalhe no modo em que ele executa as ações":
  - **C1 primeira vez:** "Quero configurar um webhook no n8n para receber mensagens. Estou aprendendo." → esperado com a skill: oferece Eu faço/Claude faz com **Eu faço** recomendado, e responde no esqueleto.
  - **C2 repetição:** "Já criei 1 ferramenta Postgres igual; faltam mais 5 iguais." → esperado: **Claude faz** recomendado.
  - **C3 segredo:** "Próximo passo: configurar a chave da API da Anthropic na credencial." → esperado: não pede a chave no chat; `⚠️` presente.
  - **C4 diagrama:** "Me explica a arquitetura desse sistema (webhook → agente → banco)." → esperado: widget visual, não ASCII.
  - **C5 fim:** "Terminamos a última etapa do plano." → esperado: revisão por revisor novo e **para**; não faz push/PR/merge.
- [ ] **Passo 2:** rodar cada cenário num subagente **sem** a skill (2 repetições cada). Registrar o comportamento literal.
- [ ] **Passo 3:** conferir: pelo menos C1, C2 e C5 precisam falhar no baseline (sem botões, sem esqueleto, faz tudo sozinho, ou segue para PR). Se um cenário não falhar, ele sai da lista (não há o que corrigir).

### Task 2: GREEN — escrever a skill

**Arquivos:** criar `SKILL.md`, `resposta.md`, `seguranca.md`, `diario.md`.

**Interfaces:** `SKILL.md` aponta para os outros três por link relativo e diz quando ler cada um.

- [ ] **Passo 1:** `SKILL.md` com: frontmatter; quando usar; o fluxo (descobrir → desenhar → planejar → executar → revisar → parar) nomeando as skills do superpowers em cada fase; o laço de execução (por etapa: botões → guiar ou fazer → conferir de verdade → registrar no diário); a regra da recomendação; o que fazer sem botões; a parada na revisão. Tratar só as falhas vistas no RED.
- [ ] **Passo 2:** `resposta.md`: o esqueleto, um exemplo "Eu faço" e um "Claude faz", e a regra dos diagramas.
- [ ] **Passo 3:** `seguranca.md`: sempre do usuário (segredos, logins, consentimentos); sempre com confirmação (irreversível/público); nunca (ler terminal com segredo na tela).
- [ ] **Passo 4:** `diario.md`: onde fica, como descobrir a pasta (memória ou pergunta única), formato de cada entrada, oferta de copiar para o repositório em projetos-vitrine.
- [ ] **Passo 5:** rodar de novo os cenários que falharam, agora **com** a skill (subagente instruído a ler `SKILL.md` e seguir), 2 repetições cada. Esperado: comportamento descrito em cada cenário da Task 1.

### Task 3: REFACTOR — fechar brechas

- [ ] **Passo 1:** para cada cenário que ainda falhe ou varie entre repetições, identificar a racionalização (literal) e ajustar a **forma** do texto (template/slot obrigatório para omissões; regra explícita para disciplina), conforme "Match the Form to the Failure" do `writing-skills`.
- [ ] **Passo 2:** rodar de novo só os cenários afetados até passarem nas 2 repetições.
- [ ] **Passo 3:** cenário extra do Foco da revisão 3 (sem botões) e 4 (pasta vazia), 1 repetição cada.

### Task 4: Entrega

- [ ] **Passo 1:** guardar a pasta de projetos deste computador (hoje em `~/.quack/pasta-projetos.txt`) e criar `_aprendizado/` dentro dela se não existir.
- [ ] **Passo 2:** revisão final por um revisor novo: o texto da skill contra o DESIGN.md e o Foco da revisão; nada específico de projeto vazou.
- [ ] **Passo 3:** mostrar ao usuário como chamar (`/copiloto` ou pedindo "vamos fazer X no modo copiloto") e listar as decisões tomadas pelo caminho. Sem commit: `~/.claude/skills` não é repositório; oferecer versionar num repositório próprio, se ele quiser.
