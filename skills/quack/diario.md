# Diário de aprendizado

Um arquivo por projeto, **fora de qualquer repositório**: `<pasta de projetos>/_aprendizado/<projeto>.md`, onde `<projeto>` é o nome da pasta do projeto.

## Onde fica

1. Leia `~/.quack/pasta-projetos.txt`. Ele vale para todos os projetos e sobrevive a atualizações da skill — a memória do Claude é separada por pasta, então não dependa dela.
2. Se o arquivo não existir, pergunte uma vez ("Onde ficam seus projetos?"), crie `~/.quack/pasta-projetos.txt` com o caminho (uma linha) e crie `_aprendizado/` dentro da pasta de projetos.
3. Nunca escreva o diário dentro do repositório do projeto sem pedido explícito — em projeto de cliente, ele não pode ir para lá.
4. Escrever fora da pasta de trabalho pode pedir permissão a cada vez; avise isso na primeira entrada.

## Entrada por etapa

Você escreve a entrada, nas duas opções; em "Claude faz", o conceito é o que você explicou.

```markdown
## <data> · Etapa N — <nome>
**Quem fez:** Eu faço | Claude faz
**O que foi feito:** <1–2 linhas>
**Conceito:** <o que aprendeu, em palavras simples>
**O que deu errado:** <erro, causa, como resolveu — ou "nada">
```

## No fim

- Uma entrada de retrospectiva: o que ficou fácil, o que ainda precisa de prática, o que surpreendeu.
- Se o projeto for vitrine (do próprio usuário, público), ofereça copiar o diário para o repositório. Só copie se ele pedir.
