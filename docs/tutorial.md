# Tutorial de Instalação e Execução — TrainShare

## Pré-requisitos

- Python 3.10 ou superior
- PostgreSQL 14 ou superior
- pip (gerenciador de pacotes Python)

---

## 1. Instalar o PostgreSQL

### Ubuntu / Debian

```bash
sudo apt update
sudo apt install -y postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### macOS (Homebrew)

```bash
brew install postgresql@15
brew services start postgresql@15
```

### Windows

Baixe o instalador em: https://www.postgresql.org/download/windows/
Execute o instalador e siga as instruções. Anote a senha do usuário `postgres`.

---

## 2. Criar o banco de dados

Abra o terminal do PostgreSQL:

```bash
sudo -u postgres psql        # Linux
psql -U postgres             # macOS / Windows
```

Dentro do prompt do psql:

```sql
CREATE DATABASE trainshare;
\q
```

---

## 3. Extrair o projeto

Descompacte o arquivo `TrainShare.zip` em uma pasta de sua preferência:

```bash
unzip TrainShare.zip
cd TrainShare
```

---

## 4. Instalar dependências Python

É recomendado usar um ambiente virtual:

```bash
python3 -m venv venv
source venv/bin/activate          # Linux / macOS
venv\Scripts\activate             # Windows (PowerShell)
```

Instale os pacotes:

```bash
pip install -r requirements.txt
```

---

## 5. Configurar a conexão com o banco

Defina a variável de ambiente `DATABASE_URL` com as credenciais do PostgreSQL.

### Linux / macOS

```bash
export DATABASE_URL="postgresql://postgres:SUA_SENHA@localhost:5432/trainshare"
```

### Windows (PowerShell)

```powershell
$env:DATABASE_URL = "postgresql://postgres:SUA_SENHA@localhost:5432/trainshare"
```

> Se você não definiu senha para o usuário `postgres`, tente:
> `postgresql://postgres@localhost:5432/trainshare`

---

## 6. Inicializar o banco de dados

Este passo cria as tabelas e insere dados de exemplo:

```bash
python init_db.py
```

Saída esperada:

```
Conectando ao PostgreSQL...
Criando tabelas...
  ✓ sql/create_tables.sql
Inserindo dados de exemplo...
  ✓ sql/seed.sql

✅ Banco de dados inicializado com sucesso!
   Usuários de exemplo:
   • ana@email.com / senha123
   • carlos@email.com / senha123
```

---

## 7. Executar o sistema

```bash
python app.py
```

Acesse no navegador: **http://localhost:5000**

---

## 8. Usando o sistema

1. Faça login com um dos usuários de exemplo ou crie uma nova conta.
2. Em **Meus Treinos**, clique em **+ Novo Treino** para criar um treino.
3. Preencha o nome, descrição e marque se deseja torná-lo público.
4. Adicione dias e exercícios (nome, séries, repetições).
5. Clique em **Salvar Treino**.
6. Em **Explorar**, veja treinos públicos de outros usuários e copie-os.
7. Treinos copiados aparecem em Meus Treinos e podem ser editados livremente.

---

## Solução de Problemas

| Problema | Solução |
|----------|---------|
| `connection refused` | Verifique se o PostgreSQL está rodando: `sudo systemctl status postgresql` |
| `password authentication failed` | Confira a senha do usuário postgres na URL |
| `database "trainshare" does not exist` | Execute o passo 2 (criar banco) |
| `ModuleNotFoundError: flask` | Ative o ambiente virtual e rode `pip install -r requirements.txt` |
| Porta 5000 em uso | Execute com `python app.py` e defina `FLASK_RUN_PORT=5001` |
