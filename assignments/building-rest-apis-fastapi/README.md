# 📘 Atividade: Building REST APIs com FastAPI

## 🎯 Objetivo

Os alunos vão construir uma API REST simples usando o framework FastAPI. A atividade foca em modelagem com Pydantic, rotas CRUD, validação de entrada e documentação automática.

## 📝 Tarefas

### 🛠️ Criar uma API CRUD para itens

#### Descrição
Implemente uma aplicação FastAPI que exponha endpoints para criar, ler, atualizar e deletar itens. Cada item deve ter um `id`, `name` e `description`.

#### Requisitos
O programa concluído deve:

- Implementar os endpoints: `GET /items`, `GET /items/{id}`, `POST /items`, `PUT /items/{id}`, `DELETE /items/{id}`
- Usar modelos Pydantic para validação de entrada e resposta
- Manter os dados em memória (um dicionário) — não é necessário banco de dados
- Expor a documentação interativa em `/docs` (Swagger UI)
- Incluir instruções de execução e dependências em `requirements.txt`

### 🛠️ (Opcional) Melhorias

#### Descrição
Adicionar persistência simples (arquivo JSON), autenticação mínima, ou testes automatizados.

#### Requisitos

- Documentar qualquer melhoria realizada no `README.md`

## Como executar

1. Instale dependências:

```
pip install -r requirements.txt
```

2. Execute a aplicação:

```
uvicorn starter-code:app --reload
```

3. Abra `http://127.0.0.1:8000/docs` para ver a documentação interativa.

## Arquivos fornecidos

- `starter-code.py` — código inicial da aplicação FastAPI
- `requirements.txt` — dependências necessárias
