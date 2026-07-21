# TrainShare

**Alunos:**
- Gabriel Henrique Silva — **Matrícula:** 21.2.8120
- Alexssander Fernandes Cândido — **Matrícula:** 22.1.8153

---

Sistema web para criação, gerenciamento e compartilhamento de treinos de musculação.

Desenvolvido como projeto prático da disciplina de Banco de Dados — UFOP.

## Tecnologias

- **Backend:** Python 3 + Flask
- **Banco de dados:** PostgreSQL
- **Acesso ao BD:** psycopg2 
- **Frontend:** HTML + CSS + JavaScript

## Funcionalidades

- Cadastro e login de usuários
- Criação de treinos com dias e exercícios
- Edição e exclusão de treinos próprios
- Visualização detalhada de qualquer treino acessível
- Controle de visibilidade: público ou privado
- Exploração de treinos públicos com busca por texto
- Cópia de treino público para a própria conta (editável de forma independente)

## Estrutura do Projeto

```
TrainShare/
├── app.py                # Aplicação Flask (rotas, queries SQL, lógica)
├── init_db.py            # Script para inicializar o banco de dados
├── requirements.txt      # Dependências Python
├── sql/
│   ├── create_tables.sql # DDL — criação das tabelas
│   └── seed.sql          # DML — dados iniciais de exemplo
├── static/
│   └── css/
│       └── style.css     # Estilos globais
├── templates/
│   ├── base.html         # Layout base
│   ├── login.html        # Página de login
│   ├── cadastro.html     # Página de cadastro
│   ├── meus_treinos.html # Dashboard do usuário
│   ├── form_treino.html  # Criar / editar treino
│   ├── ver_treino.html   # Visualização detalhada
│   └── explorar.html     # Explorar treinos públicos
└── docs/
    ├── diagrams /
    │   ├── diagrama_er_peter_chen.pdf
    │   └── diagrama_er_uml.pdf
    ├── tutorial.md
    ├── modelo_logico.md
    └── regras_de_negocio.md
```

## Instalação Rápida

Consulte `docs/tutorial.md` para o guia completo passo a passo.

```bash
# 1. Clone / extraia o projeto
cd TrainShare

# 2. Instale dependências
pip install -r requirements.txt

# 3. Configure o banco (ajuste a URL se necessário)
export DATABASE_URL="postgresql://postgres:senha@localhost:5432/trainshare"

# 4. Inicialize o banco
python init_db.py

# 5. Execute
python app.py
```

Acesse: http://localhost:5000
