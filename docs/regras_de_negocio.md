# Regras de Negócio — TrainShare

## Usuários

**RN01** — O e-mail é único no sistema. Não é possível cadastrar dois usuários com o mesmo endereço de e-mail.

**RN02** — A senha deve ter no mínimo 6 caracteres. O sistema armazena apenas o hash da senha (nunca o texto puro).

**RN03** — Um usuário só pode visualizar, editar ou excluir seus próprios treinos. A exceção são treinos públicos, que podem ser visualizados e copiados por qualquer usuário autenticado.

---

## Treinos

**RN04** — Todo treino pertence a exatamente um usuário (o criador).

**RN05** — Um treino pode ser público ou privado. Treinos privados só podem ser acessados pelo dono.

**RN06** — Um treino deve ter ao menos um dia cadastrado para ser salvo.

**RN07** — O nome do treino é obrigatório. A descrição é opcional.

**RN08** — Ao excluir um treino, todos os seus dias e exercícios são removidos automaticamente (cascata).

---

## Dias de Treino

**RN09** — Um dia de treino pertence a exatamente um treino.

**RN10** — O nome do dia é obrigatório (ex: "Segunda-feira", "Dia A", "Push").

**RN11** — A ordem dos dias determina a sequência de exibição e é gerenciada pelo usuário através da interface.

---

## Exercícios

**RN12** — Um exercício pertence a exatamente um dia de treino.

**RN13** — O nome do exercício é obrigatório.

**RN14** — O número de séries deve ser um inteiro positivo (mínimo 1).

**RN15** — As repetições são registradas como texto para permitir formatos variados: "10", "8-12", "até a falha", "30s", etc.

**RN16** — A ordem dos exercícios dentro de um dia determina a sequência de exibição.

---

## Compartilhamento e Cópia

**RN17** — Somente treinos marcados como públicos aparecem na aba "Explorar".

**RN18** — Um usuário não vê seus próprios treinos na aba "Explorar" (somente treinos de outros).

**RN19** — Ao copiar um treino público, é criado um novo treino na conta do usuário copiante. O novo treino começa como privado.

**RN20** — A cópia é completamente independente do original. Edições na cópia não afetam o original, e vice-versa.

**RN21** — Se o treino original for excluído pelo dono, as cópias permanecem na conta dos outros usuários. A referência `copiado_de` é anulada, mas o conteúdo do treino copiado é preservado integralmente.

**RN22** — O sistema registra a rastreabilidade da cópia: o treino copiado indica o nome do autor original enquanto o treino original existir.
