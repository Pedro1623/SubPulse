# 📡 SubPulse

API REST para **controle de assinaturas** (Netflix, Spotify, ferramentas etc.), construída com **FastAPI**, **SQLAlchemy** e **SQLite**. Permite cadastrar, listar, consultar, atualizar e remover assinaturas.

## 🎯 Funcionalidades

- CRUD completo de assinaturas
- Validação automática dos dados com **Pydantic**
- Banco SQLite criado automaticamente na primeira execução
- Documentação interativa gerada pelo FastAPI (Swagger UI)
- Respostas `404` claras quando a assinatura não existe

## 🛠️ Tecnologias

- Python 3
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Pydantic](https://docs.pydantic.dev/)
- SQLite
- Uvicorn

## 📁 Estrutura

```
SubPulse/
├── main.py            # Rotas da API
├── models.py          # Modelo SQLAlchemy (tabela subscriptions)
├── schemas.py         # Schemas Pydantic (entrada e saída)
├── database.py        # Conexão e sessão do banco
├── requirements.txt   # Dependências
└── test.json          # Exemplo de corpo de requisição
```

## 🗃️ Modelo de dados

| Campo           | Tipo    | Descrição                                      |
|-----------------|---------|------------------------------------------------|
| `id`            | int     | Identificador (gerado automaticamente)         |
| `name`          | string  | Nome do serviço                                |
| `price`         | float   | Valor da cobrança                              |
| `billing_cycle` | string  | Ciclo de cobrança (`Monthly`/`Yearly`)         |
| `renewal_day`   | int     | Dia do mês da renovação                        |
| `category`      | string  | Categoria (ex.: Streaming)                     |
| `is_active`     | boolean | Se a assinatura está ativa (padrão: `true`)    |

## 🚀 Como executar

1. Clone o repositório e entre na pasta:

   ```bash
   cd SubPulse
   ```

2. (Opcional) Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Linux/macOS
   .venv\Scripts\activate         # Windows
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Inicie o servidor:

   ```bash
   uvicorn main:app --reload
   ```

5. Acesse **http://127.0.0.1:8000**, que redireciona para a documentação interativa em `/docs`.

## 🔌 Endpoints

| Método   | Rota                          | Descrição                    |
|----------|-------------------------------|------------------------------|
| `GET`    | `/`                           | Redireciona para `/docs`     |
| `POST`   | `/subscriptions/`             | Cria uma assinatura          |
| `GET`    | `/subscriptions/`             | Lista todas as assinaturas   |
| `GET`    | `/subscriptions/{id}`         | Busca uma assinatura por ID  |
| `PUT`    | `/subscriptions/{id}`         | Atualiza uma assinatura      |
| `DELETE` | `/subscriptions/{id}`         | Remove uma assinatura (204)  |
| `GET`    | `/subscrition/summary`        | Resumo das assinaturas ativas *(em correção, veja abaixo)* |

### Exemplo: criar uma assinatura

```bash
curl -X POST http://127.0.0.1:8000/subscriptions/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Netflix",
    "price": 71.90,
    "billing_cycle": "Monthly",
    "renewal_day": 1,
    "category": "Streaming",
    "is_active": true
  }'
```

Resposta:

```json
{
  "name": "Netflix",
  "price": 71.9,
  "billing_cycle": "Monthly",
  "renewal_day": 1,
  "category": "Streaming",
  "is_active": true,
  "id": 1
}
```

## ⚠️ Problemas conhecidos

- **`GET /subscrition/summary` ainda não funciona**: a função retorna uma tupla, mas o `response_model` espera um objeto, então a rota responde com erro 500. Além disso, `monthly_total` e `yearly_total` estão tipados como `int` no schema (deveriam ser `float`), e o nome da rota tem um erro de digitação (`subscrition`). A correção é retornar um dicionário/objeto, trocar os tipos para `float` e renomear a rota para `/subscriptions/summary`.
- O `requirements.txt` contém pacotes que o projeto não usa (como `matplotlib` e `pyautogui`), vindos de outros projetos no mesmo ambiente.

## 🧭 Próximos passos

- [ ] Corrigir e renomear o endpoint de resumo
- [ ] Testes automatizados com `pytest` e `TestClient`
- [ ] Validar `billing_cycle` e `renewal_day` (ex.: `Enum` e intervalo 1–31)
- [ ] Filtros na listagem (categoria, ativas/inativas)
- [ ] Alertas de renovação próxima
- [ ] Pipeline de CI com GitHub Actions
- [ ] Limpar o `requirements.txt`

## 👤 Autor

**Pedro Henrique**, estudante de Computação (IES Ages) em busca de estágio em desenvolvimento/QA.
