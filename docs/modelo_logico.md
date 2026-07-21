# Modelo Lógico — TrainShare

## Mapeamento Conceitual → Lógico

### usuarios
```
usuarios(
    id          SERIAL          PK,
    nome        VARCHAR(100)    NOT NULL,
    email       VARCHAR(150)    NOT NULL UNIQUE,
    senha_hash  VARCHAR(255)    NOT NULL,
    criado_em   TIMESTAMP       DEFAULT NOW()
)
```

### treinos
```
treinos(
    id              SERIAL          PK,
    usuario_id      INTEGER         FK → usuarios(id) ON DELETE CASCADE,
    nome            VARCHAR(150)    NOT NULL,
    descricao       TEXT,
    publico         BOOLEAN         NOT NULL DEFAULT FALSE,
    copiado_de      INTEGER         FK → treinos(id) ON DELETE SET NULL,
    criado_em       TIMESTAMP       DEFAULT NOW(),
    atualizado_em   TIMESTAMP       DEFAULT NOW()
)
```

### dias_treino
```
dias_treino(
    id          SERIAL          PK,
    treino_id   INTEGER         FK → treinos(id) ON DELETE CASCADE,
    nome        VARCHAR(50)     NOT NULL,
    ordem       SMALLINT        NOT NULL DEFAULT 0
)
```

### exercicios
```
exercicios(
    id          SERIAL          PK,
    dia_id      INTEGER         FK → dias_treino(id) ON DELETE CASCADE,
    nome        VARCHAR(150)    NOT NULL,
    series      SMALLINT        NOT NULL CHECK (series > 0),
    repeticoes  VARCHAR(30)     NOT NULL,
    ordem       SMALLINT        NOT NULL DEFAULT 0
)
```

---

## Dependências entre Tabelas

```
usuarios
  └── treinos (1:N via usuario_id)
        ├── treinos (auto-ref, 0:1 via copiado_de)
        └── dias_treino (1:N via treino_id)
              └── exercicios (1:N via dia_id)
```

## Decisões de Projeto

- `copiado_de` é uma chave estrangeira auto-referencial na tabela `treinos`. Quando o treino original é excluído, o campo é anulado (`SET NULL`), preservando a cópia.
- `repeticoes` é `VARCHAR` para suportar valores flexíveis como "8-12", "até a falha" ou "30s".
- A exclusão em cascata (`ON DELETE CASCADE`) garante que ao remover um treino, todos os seus dias e exercícios associados sejam removidos automaticamente, mantendo consistência sem necessidade de lógica adicional na aplicação.
- Não foi necessária uma tabela de junção `treino_exercicios` separada porque os exercícios pertencem exclusivamente a um dia de treino específico. O relacionamento `exercicio → dia → treino` já captura essa hierarquia de forma natural.
