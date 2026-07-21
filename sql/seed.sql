-- TrainShare - Dados iniciais de exemplo
-- Senha de todos os usuários de exemplo: "senha123"
-- Hash gerado com werkzeug pbkdf2:sha256

INSERT INTO usuarios (nome, email, senha_hash) VALUES
(
    'Ana Ferreira',
    'ana@email.com',
    'scrypt:32768:8:1$zV7UWVq24E7fy6nu$55d4ae5c06e05e9c3026859b15e85167919a7d482301272da57f8345e4a17b492c256e9456d044383b0713cf54357f2ac61d33ee3431cd0c7d18badbc4f5bc2b'
),
(
    'Carlos Souza',
    'carlos@email.com',
    'scrypt:32768:8:1$zV7UWVq24E7fy6nu$55d4ae5c06e05e9c3026859b15e85167919a7d482301272da57f8345e4a17b492c256e9456d044383b0713cf54357f2ac61d33ee3431cd0c7d18badbc4f5bc2b'
);

-- Treino público da Ana
INSERT INTO treinos (usuario_id, nome, descricao, publico) VALUES
(1, 'Push Pull Legs - Hipertrofia', 'Treino clássico PPL focado em ganho de massa muscular. 6 dias por semana.', TRUE);

INSERT INTO dias_treino (treino_id, nome, ordem) VALUES
(1, 'Push (Peito, Ombro, Tríceps)', 0),
(1, 'Pull (Costas, Bíceps)', 1),
(1, 'Legs (Pernas)', 2);

-- Dia Push
INSERT INTO exercicios (dia_id, nome, series, repeticoes, ordem) VALUES
(1, 'Supino Reto com Barra', 4, '8-10', 0),
(1, 'Supino Inclinado com Halteres', 3, '10-12', 1),
(1, 'Crucifixo na Polia', 3, '12-15', 2),
(1, 'Desenvolvimento com Halteres', 4, '10-12', 3),
(1, 'Elevação Lateral', 4, '12-15', 4),
(1, 'Tríceps Testa', 3, '10-12', 5),
(1, 'Tríceps Corda', 3, '12-15', 6);

-- Dia Pull
INSERT INTO exercicios (dia_id, nome, series, repeticoes, ordem) VALUES
(2, 'Barra Fixa', 4, '6-10', 0),
(2, 'Remada Curvada com Barra', 4, '8-10', 1),
(2, 'Puxada Frente na Polia', 3, '10-12', 2),
(2, 'Remada Unilateral com Haltere', 3, '10-12', 3),
(2, 'Rosca Direta com Barra', 4, '10-12', 4),
(2, 'Rosca Martelo', 3, '12-15', 5);

-- Dia Legs
INSERT INTO exercicios (dia_id, nome, series, repeticoes, ordem) VALUES
(3, 'Agachamento Livre', 4, '8-10', 0),
(3, 'Leg Press 45°', 4, '10-12', 1),
(3, 'Cadeira Extensora', 3, '12-15', 2),
(3, 'Mesa Flexora', 3, '10-12', 3),
(3, 'Stiff com Halteres', 3, '10-12', 4),
(3, 'Panturrilha em Pé', 4, '15-20', 5);

-- Treino público do Carlos
INSERT INTO treinos (usuario_id, nome, descricao, publico) VALUES
(2, 'Full Body para Iniciantes', 'Treino de corpo inteiro ideal para quem está começando. 3 dias por semana.', TRUE);

INSERT INTO dias_treino (treino_id, nome, ordem) VALUES
(2, 'Treino A', 0),
(2, 'Treino B', 1),
(2, 'Treino C', 2);

INSERT INTO exercicios (dia_id, nome, series, repeticoes, ordem) VALUES
(4, 'Agachamento com Halteres', 3, '12', 0),
(4, 'Supino com Halteres', 3, '12', 1),
(4, 'Remada com Haltere', 3, '12', 2),
(4, 'Elevação Lateral', 3, '15', 3),
(4, 'Prancha Abdominal', 3, '30s', 4),
(5, 'Levantamento Terra Sumô', 3, '10', 0),
(5, 'Rosca Direta', 3, '12', 1),
(5, 'Tríceps Testa', 3, '12', 2),
(5, 'Abdominal Crunch', 3, '15', 3),
(5, 'Panturrilha em Pé', 3, '20', 4),
(6, 'Avanço com Halteres', 3, '10', 0),
(6, 'Crucifixo com Halteres', 3, '12', 1),
(6, 'Puxada no Graviton', 3, '10', 2),
(6, 'Desenvolvimento com Halteres', 3, '12', 3),
(6, 'Prancha Lateral', 3, '20s', 4);
