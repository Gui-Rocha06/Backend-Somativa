# MangeFlix — API REST (Django + Django REST Framework)

Backend da plataforma de filmes online **MangeFlix**, evoluído sobre a estrutura do projeto `loja` / app `produtos` mantendo compatibilidade com os recursos legados e seguindo os padrões de serializers, viewsets, permissões JWT, admin e testes automatizados.

---

## Tecnologias Utilizadas

- Python 3.13 / Django 5.2.7
- Django REST Framework
- `djangorestframework-simplejwt` (autenticação JWT)
- `django-cors-headers` (integração com frontend Vue.js / Vite)
- `python-dotenv` (variáveis de ambiente)
- `dj-database-url`, `psycopg[binary]`, `gunicorn`, `whitenoise` (deploy PostgreSQL / Railway)

---

## Instalação e Configuração Local

1. **Criar e ativar ambiente virtual** (opcional, recomendado):
   ```bash
   python -m venv venv
   # Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # Linux/macOS:
   source venv/bin/activate
   ```

2. **Instalar dependências**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar variáveis de ambiente**:
   Copie `.env.example` para `.env` e ajuste os valores:
   ```bash
   cp .env.example .env
   ```
   Principais variáveis:
   - `SECRET_KEY`: chave secreta do Django.
   - `DEBUG`: `True` para desenvolvimento local (SQLite) ou `False` em produção.
   - `ALLOWED_HOSTS`: hosts permitidos separados por vírgula.
   - `CORS_ALLOWED_ORIGINS`: origens permitidas do frontend Vue.js/Vite separadas por vírgula.
   - `DATABASE_URL`: string de conexão PostgreSQL em produção (opcional em desenvolvimento quando `DEBUG=True`).

4. **Executar as migrações do banco de dados**:
   ```bash
   python manage.py migrate
   ```

5. **Popular o catálogo inicial de filmes (Seed)**:
   ```bash
   python manage.py popular_filmes
   ```
   O comando é idempotente e cadastra 18 filmes variados (título, sinopse, gênero, ano de lançamento, URL de pôster e, para os filmes do catálogo ViceFlix, duração e nota de 1 a 5).

6. **Iniciar o servidor**:
   ```bash
   python manage.py runserver
   ```

---

## Execução dos Testes

```bash
python manage.py test -v 2
```

O pipeline de CI em `.github/workflows/ci.yml` executa automaticamente `manage.py check`, verificação de migrações pendentes e `manage.py test -v 2` a cada `push` ou `pull_request` nas branches `main` e `master`.

---

## Documentação Resumida dos Endpoints

| Método | Rota | Autenticação | Descrição |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/cadastro/` | Pública | Cadastra novo usuário (`nome`, `email`, `password` e `confirmacao_senha` opcional) |
| `POST` | `/api/login/` | Pública | Autentica via `email` ou `username` + `password` e retorna JWT (`access` e `refresh`) |
| `POST` | `/api/usuarios/cadastro/` | Pública | Rota do app mobile: cadastra usuário (`username`, `nome`, `email`, `password`, `confirmacao_senha`) |
| `POST` | `/api/token/` | Pública | Rota do app mobile: autentica com `username` (ou e-mail) + `password` e retorna `access`, `refresh` e `user` |
| `POST` | `/api/token/refresh/` | Pública | Gera novo `access` token a partir do `refresh` token |
| `GET` | `/api/filmes/` | Pública | Lista o catálogo de filmes; aceita filtros `?titulo=...`, `?genero=...` e `?search=...` |
| `GET` | `/api/filmes/{id}/` | Pública | Detalha um filme específico |
| `GET` | `/api/favoritos/` | Bearer JWT | Lista os favoritos do usuário autenticado com os dados completos do filme aninhados |
| `POST` | `/api/favoritos/` | Bearer JWT | Adiciona um filme aos favoritos (`{"filme": 1}` ou `{"filme_id": 1}`), bloqueando duplicidades (`400`) |
| `DELETE` | `/api/favoritos/{id}/` | Bearer JWT | Remove um favorito pertencente ao usuário autenticado |

### Exemplos de Payloads

**Cadastro (`POST /api/cadastro/`):**
```json
{
  "nome": "Ana Clara",
  "email": "ana@mangeflix.com",
  "password": "SenhaForte123!",
  "confirmacao_senha": "SenhaForte123!"
}
```

**Login (`POST /api/login/`):**
```json
{
  "email": "ana@mangeflix.com",
  "password": "SenhaForte123!"
}
```

**Favoritar filme (`POST /api/favoritos/` com header `Authorization: Bearer <access_token>`):**
```json
{
  "filme": 1
}
```
