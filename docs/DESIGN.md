# Skill `quack` (antes `copiloto`) — Design

Data: 2026-11-26
Status: aprovado (2026-11-26)
Origem: a migração do Zacretário para n8n (repositório Zacretario, branch `feat/n8n`, PR #1), feita nesse modo.

## Intenção e porquê

Uma skill pessoal que conduz o desenvolvimento de **qualquer** feature, task ou projeto (inclusive começar um do zero) no **modo copiloto**: o Claude leva até o lugar certo, explica o que fazer e por quê, e o usuário executa, aprendendo fazendo. Ela empacota o jeito de trabalhar que funcionou na migração do Zacretário para que ele não dependa de lembrar e repetir as instruções a cada projeto.

Por quê (palavras do usuário): o objetivo principal é **aprender**; o mesmo jeito serve para projetos próprios e para freelances.

## Objetivos

- Um ponto de entrada para ir da ideia até a revisão, em qualquer pasta ou projeto.
- Respostas fáceis de seguir: tarefas pequenas, tópicos, uma seção "sua vez" sempre no mesmo lugar.
- O usuário decide, etapa por etapa, se faz ou se o Claude faz, com uma recomendação que protege o aprendizado.
- Um diário de aprendizado por projeto, guardado num lugar só do usuário.

## Não-objetivos

- Decidir a integração final (PR, merge, nada). A skill **para na revisão**; o contexto do projeto decide o resto.
- Substituir o superpowers: descoberta, design e plano continuam nas skills dele.
- Ser específica de n8n, de uma linguagem ou do Zacretário.

## Anti-objetivos

- O Claude fazer tudo sozinho e o usuário só assistir (o aprendizado morre).
- Segredos aparecendo no chat ou lidos de um terminal.
- Diário de aprendizado indo parar no repositório de um cliente.
- Diagramas em ASCII.

## Abordagens consideradas

| | Abordagem | A favor | Contra |
|---|---|---|---|
| **A (escolhida)** | **Maestro sobre o superpowers**: a skill conduz e chama `superpowers:brainstorming` → `superpowers:writing-plans` → a **execução copiloto, que é dela** → `superpowers:requesting-code-review` | Pequena; só escreve o que é novo; melhora junto com o superpowers | Depende do plugin superpowers |
| B | Tudo em um, sem plugins | Funciona sozinha | Duplica e piora o superpowers |
| C | Só o modo de execução | Menor | Não cobre "começar um projeto com ela" |

## Decisões

**Do usuário:**
- Fluxo: descobrir → desenhar → planejar → **executar (copiloto)** → **revisar**, e para aí.
- Botões em cada etapa, **"Eu faço" / "Claude faz"** (textos ajustáveis), com recomendação pela regra **"a primeira vez é sua, a repetição pode ser minha"** (na dúvida, "Eu faço").
- Formato das respostas: explicações, tarefas pequenas, tópicos, seção "sua vez"; o Claude pode refinar a apresentação.
- Diagramas visuais e coloridos (widget de diagrama), nunca ASCII.
- Diário de aprendizado num lugar só do usuário, dentro da pasta de projetos.

**Do Claude (propostas, podem ser corrigidas):**
- **Esqueleto fixo das respostas na execução**, sempre nesta ordem:
  - `📍 Etapa N de M · nome`
  - `✅` o que foi conferido da etapa anterior (ou `❌` e o que deu errado)
  - `🧠 Conceito:` 2–3 linhas, em bloco de citação
  - `👉 Sua vez:` uma ação por linha, com o nome exato do botão ou campo
  - `🔍 Como conferir:` o que deve aparecer quando der certo
  - `⚠️ Atenção:` só quando houver risco
- **"Claude faz"** também termina com o resultado e o conceito em 2–3 linhas, para o usuário entender o que foi feito.
- **Sempre do usuário, sem botão:** senhas, chaves e tokens; logins em contas; aprovar telas de consentimento. **Sempre com confirmação:** ações irreversíveis ou públicas (apagar, reinstalar, publicar, enviar, push). **Nunca:** ler um terminal enquanto há segredo na tela; o usuário avisa quando limpou.
- **Botões:** usar o mecanismo de botões do ambiente (caixa de próximo passo do app, ou a ferramenta de perguntas com opções); sem botões, a mesma pergunta em texto com as duas opções.
- **Diário:** um arquivo por projeto em `<pasta de projetos>/_aprendizado/<projeto>.md`; uma entrada por etapa (o que foi feito, o conceito, o que deu errado). Na primeira vez em cada máquina a skill pergunta a pasta de projetos e guarda na memória. Em projetos-vitrine, oferece no fim copiar o diário para o repositório — só se o usuário pedir.
- **Verificação:** depois de cada ação do usuário, o Claude confere de verdade (lendo a página, a execução, o terminal ou a API) antes de seguir, e diz o que conferiu.
- **Arquivos:** `SKILL.md` (fluxo e regras), `resposta.md` (esqueleto com exemplos), `seguranca.md`, `diario.md`. Idioma das respostas: o do usuário.
- A skill é escrita seguindo `superpowers:writing-skills` (incluindo testar a skill antes de dar por pronta).

## Deixado para quem construir

- O texto exato de cada arquivo e os exemplos do esqueleto.
- Como o fluxo de execução se encaixa no plano gerado pelo `writing-plans` (ler o plano, uma etapa por vez, registro de progresso).
- A descrição da skill (o gatilho que faz o Claude usá-la).
