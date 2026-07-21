#!/usr/bin/env python3
"""
init_db.py — Cria o banco de dados e carrega os dados iniciais.
Execute uma vez antes de rodar o app:
    python init_db.py
"""
import os
import psycopg2

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/trainshare"
)

def run_sql_file(conn, path):
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
    with conn.cursor() as cur:
        cur.execute(sql)
    conn.commit()
    print(f"  ✓ {path}")

def main():
    print("Conectando ao PostgreSQL...")
    conn = psycopg2.connect(DATABASE_URL)
    print("Criando tabelas...")
    run_sql_file(conn, "sql/create_tables.sql")
    print("Inserindo dados de exemplo...")
    run_sql_file(conn, "sql/seed.sql")
    conn.close()
    print("\n✅ Banco de dados inicializado com sucesso!")
    print("   Usuários de exemplo:")
    print("   • ana@email.com / senha123")
    print("   • carlos@email.com / senha123")

if __name__ == "__main__":
    main()
