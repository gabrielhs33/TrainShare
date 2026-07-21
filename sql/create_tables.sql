-- TrainShare - Script de criação das tabelas
-- PostgreSQL

CREATE TABLE IF NOT EXISTS usuarios (
    id          SERIAL PRIMARY KEY,
    nome        VARCHAR(100) NOT NULL,
    email       VARCHAR(150) NOT NULL UNIQUE,
    senha_hash  VARCHAR(255) NOT NULL,
    criado_em   TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS treinos (
    id              SERIAL PRIMARY KEY,
    usuario_id      INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    nome            VARCHAR(150) NOT NULL,
    descricao       TEXT,
    publico         BOOLEAN NOT NULL DEFAULT FALSE,
    copiado_de      INTEGER REFERENCES treinos(id) ON DELETE SET NULL,
    criado_em       TIMESTAMP DEFAULT NOW(),
    atualizado_em   TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS dias_treino (
    id          SERIAL PRIMARY KEY,
    treino_id   INTEGER NOT NULL REFERENCES treinos(id) ON DELETE CASCADE,
    nome        VARCHAR(50) NOT NULL,   -- Ex: "Segunda-feira", "Dia A"
    ordem       SMALLINT NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS exercicios (
    id              SERIAL PRIMARY KEY,
    dia_id          INTEGER NOT NULL REFERENCES dias_treino(id) ON DELETE CASCADE,
    nome            VARCHAR(150) NOT NULL,
    series          SMALLINT NOT NULL CHECK (series > 0),
    repeticoes      VARCHAR(30) NOT NULL,  -- Ex: "10", "8-12", "até a falha"
    ordem           SMALLINT NOT NULL DEFAULT 0
);
