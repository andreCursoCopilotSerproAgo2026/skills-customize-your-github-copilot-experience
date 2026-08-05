# 📘 Assignment: Advanced Data Structures in Python

## 🎯 Objective

Aprenda a implementar e usar estruturas de dados avançadas em Python, como pilha, fila e grafo, organizando programas com classes e métodos claros.

## 📝 Tasks

### 🛠️ Implementar uma Pilha Personalizada

#### Descrição
Crie uma classe `Stack` que represente uma pilha com métodos para empilhar, desempilhar, verificar o topo e saber se está vazia.

#### Requisitos
O programa concluído deve:

- Definir uma classe `Stack` com métodos `push(item)`, `pop()`, `peek()` e `is_empty()`
- `pop()` deve remover e retornar o item do topo
- `peek()` deve retornar o item do topo sem removê-lo
- `is_empty()` deve retornar `True` quando a pilha estiver vazia

### 🛠️ Implementar uma Fila com Comportamento FIFO

#### Descrição
Crie uma classe `Queue` que represente uma fila com métodos para enfileirar, desenfileirar e consultar o tamanho.

#### Requisitos
O programa concluído deve:

- Definir uma classe `Queue` com métodos `enqueue(item)`, `dequeue()`, `is_empty()` e `size()`
- `dequeue()` deve remover e retornar o item mais antigo da fila
- A fila deve manter a ordem FIFO (first in, first out)

### 🛠️ Representar um Grafo e Buscar Caminhos

#### Descrição
Crie uma classe `Graph` que armazene um grafo direcionado usando um dicionário de adjacência e implemente uma busca em profundidade.

#### Requisitos
O programa concluído deve:

- Definir uma classe `Graph` com `add_edge(u, v)` para adicionar arestas direcionadas
- Implementar um método `dfs(start)` que retorne a ordem de visita dos nós a partir de `start`
- Testar a classe com pelo menos 5 nós e múltiplas arestas
