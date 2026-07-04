# 📚 Documentação dos Exercícios

## Exercício 1: Sistema de Cadastro de Produtos

### Objetivo
Criar um programa interativo que permite cadastrar múltiplos produtos e exibir estatísticas sobre eles.

### Requisitos Atendidos
✅ **Loop (while)** - Permite cadastrar vários produtos até o usuário digitar "sair"
✅ **Condicionais (if/else)** - Validações de entrada e condições para parar o loop
✅ **Acumuladores** - Soma de preços, contagem de produtos, cálculo de média
✅ **Comparações** - Encontra o produto mais caro e conta produtos acima de R$100
✅ **Validação de Entrada** - Verifica nome vazio e preço inválido

### Funcionalidades
- Cadastro ilimitado de produtos
- Validação de entrada (nome não vazio, preço numérico positivo)
- Cálculo automático de:
  - Total de produtos
  - Soma total de preços
  - Média de preços
  - Produto mais caro
  - Quantidade de produtos acima de R$100 (com percentual)
- Formatação de moeda brasileira
- Listagem formatada de todos os produtos

### Fluxo do Programa
```
1. Solicitação de nome do produto
2. Se "sair" → encerra loop
3. Senão, solicita preço
4. Valida entrada
5. Adiciona à lista
6. Repete até "sair"
7. Exibe relatório completo
```

### Commits
- `ea8a8cc`: Versão inicial com funcionalidades básicas
- `e0699bc`: Versão melhorada com formatação de moeda e percentuais

---

## Exercício 2: Jogo de Adivinhação Melhorado

### Objetivo
Criar um jogo interativo onde o usuário tenta adivinhar um número aleatório entre 1 e 100 com limite de tentativas.

### Requisitos Atendidos
✅ **Loop (while)** - Continua até acertar ou atingir o limite de tentativas
✅ **Condicionais (if/else)** - Verifica se "muito alto", "muito baixo" ou "acertou"
✅ **Lógica de Programação** - Sistema de tentativas e comparações
✅ **Validação de Entrada** - Verifica se é número e está no intervalo 1-100
✅ **Tratamento de Erros** - Try/except para entradas inválidas
✅ **Histórico de Tentativas** - Lista todas as tentativas do jogador
✅ **Jogo Novamente** - Menu para jogar mais ou sair

### Funcionalidades
- Número aleatório entre 1 e 100
- Máximo de 7 tentativas
- Feedback de "muito alto/baixo"
- Sistema de pontuação (maior pontução = menos tentativas)
- Histórico de tentativas
- Opção de jogar novamente
- **Extra**: Estatísticas globais (jogos totais, taxa de vitória, melhor resultado, média de tentativas)
- **Extra**: Dica inicial sugerindo começar pelo meio (50)

### Fluxo do Programa
```
1. Gera número aleatório 1-100
2. Loop de tentativas:
   a. Solicita número do usuário
   b. Valida entrada (número, intervalo)
   c. Compara com número secreto
   d. Se correto → vitória + pontos
   e. Se errado → dica + tentativa seguinte
3. Se acabar tentativas → derrota
4. Exibe histórico
5. Menu para jogar novamente
6. Ao sair → exibe estatísticas globais
```

### Commits
- `f03f328`: Versão inicial com jogo funcional
- `c77141c`: Adicionadas estatísticas globais, dicas e melhor formatação

---

## 📊 Resumo de Commits

| Hash    | Mensagem                                        | Arquivo |
|---------|------------------------------------------------|---------|
| 7202741 | Commit inicial                                 | README  |
| ea8a8cc | Ex1: Versão inicial do sistema de cadastro    | ex1.py  |
| e0699bc | Ex1: Melhorias - formatação e percentuais     | ex1.py  |
| f03f328 | Ex2: Versão inicial do jogo                   | ex2.py  |
| c77141c | Ex2: Adicionadas estatísticas e dicas         | ex2.py  |

---

## 🚀 Como Executar

### Exercício 1
```bash
python ex1.py
```
Digite nomes de produtos e preços. Digite "sair" para finalizar e ver o relatório.

### Exercício 2
```bash
python ex2.py
```
Adivinhe o número entre 1 e 100 em até 7 tentativas.

---

## 📝 Conceitos Aplicados

### Loops
- `while True` para repetição contínua
- Condições de parada (break, return)

### Condicionais
- `if/elif/else` para comparações
- Validação de entrada
- Branching lógico

### Funções
- Modularização de código
- Reutilização de funções
- Variáveis globais para estado

### Estruturas de Dados
- Listas para armazenar dados
- Dicionários para estruturar informações

### Validação e Tratamento de Erros
- `try/except` para exceções
- `isdigit()` e `strip()` para limpeza de entrada
- Verificações de intervalo

---

**Data de conclusão:** 03/07/2026
**Aluno:** Viviane Norberto
