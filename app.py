import os
import psycopg2
import psycopg2.extras
from functools import wraps
from flask import (
    Flask, render_template, request, redirect,
    url_for, session, flash, jsonify, g
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "trainshare-dev-secret-2024")

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/trainshare"
)

# DB helpers

def get_db():
    if "db" not in g:
        g.db = psycopg2.connect(DATABASE_URL, cursor_factory=psycopg2.extras.RealDictCursor)
    return g.db


@app.teardown_appcontext
def close_db(exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def query(sql, params=(), one=False, commit=False):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(sql, params)
    if commit:
        conn.commit()
        cur.close()
        return None
    rows = cur.fetchone() if one else cur.fetchall()
    cur.close()
    return rows


def query_returning(sql, params=()):
    """Execute INSERT/UPDATE returning the generated id."""
    conn = get_db()
    cur = conn.cursor()
    cur.execute(sql, params)
    row = cur.fetchone()
    conn.commit()
    cur.close()
    return row


# Auth decorator

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Faça login para continuar.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated


# Routes - Auth

@app.route("/")
def index():
    if "usuario_id" in session:
        return redirect(url_for("meus_treinos"))
    return redirect(url_for("login"))


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")
        confirmar = request.form.get("confirmar", "")

        errors = []
        if not nome:
            errors.append("Nome é obrigatório.")
        if not email:
            errors.append("E-mail é obrigatório.")
        if len(senha) < 6:
            errors.append("Senha deve ter ao menos 6 caracteres.")
        if senha != confirmar:
            errors.append("As senhas não coincidem.")

        if not errors:
            existente = query("SELECT id FROM usuarios WHERE email = %s", (email,), one=True)
            if existente:
                errors.append("E-mail já cadastrado.")

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("cadastro.html", nome=nome, email=email)

        senha_hash = generate_password_hash(senha)
        row = query_returning(
            "INSERT INTO usuarios (nome, email, senha_hash) VALUES (%s, %s, %s) RETURNING id, nome",
            (nome, email, senha_hash)
        )
        session["usuario_id"] = row["id"]
        session["usuario_nome"] = row["nome"]
        flash("Conta criada com sucesso! Bem-vindo ao TrainShare.", "success")
        return redirect(url_for("meus_treinos"))

    return render_template("cadastro.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")

        usuario = query(
            "SELECT id, nome, senha_hash FROM usuarios WHERE email = %s",
            (email,), one=True
        )

        if not usuario or not check_password_hash(usuario["senha_hash"], senha):
            flash("E-mail ou senha incorretos.", "error")
            return render_template("login.html", email=email)

        session["usuario_id"] = usuario["id"]
        session["usuario_nome"] = usuario["nome"]
        flash(f"Bem-vindo de volta, {usuario['nome']}!", "success")
        return redirect(url_for("meus_treinos"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu da sua conta.", "info")
    return redirect(url_for("login"))


# Routes - Meus Treinos

@app.route("/treinos")
@login_required
def meus_treinos():
    uid = session["usuario_id"]
    treinos = query(
        """
        SELECT t.id, t.nome, t.descricao, t.publico, t.criado_em,
               t.copiado_de,
               u2.nome AS original_autor
        FROM treinos t
        LEFT JOIN treinos orig ON orig.id = t.copiado_de
        LEFT JOIN usuarios u2 ON u2.id = orig.usuario_id
        WHERE t.usuario_id = %s
        ORDER BY t.atualizado_em DESC
        """,
        (uid,)
    )
    return render_template("meus_treinos.html", treinos=treinos)


# Routes - Criar / Editar Treino

@app.route("/treinos/novo", methods=["GET", "POST"])
@login_required
def criar_treino():
    if request.method == "POST":
        data = request.get_json()
        uid = session["usuario_id"]

        nome = (data.get("nome") or "").strip()
        descricao = (data.get("descricao") or "").strip()
        publico = bool(data.get("publico", False))
        dias = data.get("dias", [])

        if not nome:
            return jsonify({"ok": False, "msg": "Nome do treino é obrigatório."}), 400
        if not dias:
            return jsonify({"ok": False, "msg": "Adicione ao menos um dia ao treino."}), 400

        row = query_returning(
            "INSERT INTO treinos (usuario_id, nome, descricao, publico) VALUES (%s, %s, %s, %s) RETURNING id",
            (uid, nome, descricao, publico)
        )
        treino_id = row["id"]

        _salvar_dias(treino_id, dias)

        return jsonify({"ok": True, "id": treino_id})

    return render_template("form_treino.html", treino=None, dias=[])


@app.route("/treinos/<int:treino_id>/editar", methods=["GET", "POST"])
@login_required
def editar_treino(treino_id):
    uid = session["usuario_id"]
    treino = query(
        "SELECT * FROM treinos WHERE id = %s AND usuario_id = %s",
        (treino_id, uid), one=True
    )
    if not treino:
        flash("Treino não encontrado.", "error")
        return redirect(url_for("meus_treinos"))

    if request.method == "POST":
        data = request.get_json()
        nome = (data.get("nome") or "").strip()
        descricao = (data.get("descricao") or "").strip()
        publico = bool(data.get("publico", False))
        dias = data.get("dias", [])

        if not nome:
            return jsonify({"ok": False, "msg": "Nome do treino é obrigatório."}), 400
        if not dias:
            return jsonify({"ok": False, "msg": "Adicione ao menos um dia ao treino."}), 400

        query(
            "UPDATE treinos SET nome=%s, descricao=%s, publico=%s, atualizado_em=NOW() WHERE id=%s AND usuario_id=%s",
            (nome, descricao, publico, treino_id, uid), commit=True
        )

        # Recria dias e exercícios
        query("DELETE FROM dias_treino WHERE treino_id = %s", (treino_id,), commit=True)
        _salvar_dias(treino_id, dias)

        return jsonify({"ok": True, "id": treino_id})

    dias = _carregar_dias(treino_id)
    return render_template("form_treino.html", treino=treino, dias=dias)


@app.route("/treinos/<int:treino_id>/excluir", methods=["POST"])
@login_required
def excluir_treino(treino_id):
    uid = session["usuario_id"]
    query(
        "DELETE FROM treinos WHERE id = %s AND usuario_id = %s",
        (treino_id, uid), commit=True
    )
    flash("Treino excluído.", "info")
    return redirect(url_for("meus_treinos"))


@app.route("/treinos/<int:treino_id>")
@login_required
def ver_treino(treino_id):
    uid = session["usuario_id"]
    treino = query(
        """
        SELECT t.*, u.nome AS autor_nome
        FROM treinos t
        JOIN usuarios u ON u.id = t.usuario_id
        WHERE t.id = %s AND (t.usuario_id = %s OR t.publico = TRUE)
        """,
        (treino_id, uid), one=True
    )
    if not treino:
        flash("Treino não encontrado ou privado.", "error")
        return redirect(url_for("meus_treinos"))

    dias = _carregar_dias(treino_id)
    e_dono = (treino["usuario_id"] == uid)
    return render_template("ver_treino.html", treino=treino, dias=dias, e_dono=e_dono)


# Routes - Explorar

@app.route("/explorar")
@login_required
def explorar():
    uid = session["usuario_id"]
    busca = request.args.get("q", "").strip()

    if busca:
        treinos = query(
            """
            SELECT t.id, t.nome, t.descricao, t.criado_em, u.nome AS autor_nome,
                   COUNT(d.id) AS total_dias
            FROM treinos t
            JOIN usuarios u ON u.id = t.usuario_id
            LEFT JOIN dias_treino d ON d.treino_id = t.id
            WHERE t.publico = TRUE AND t.usuario_id != %s
              AND (t.nome ILIKE %s OR t.descricao ILIKE %s OR u.nome ILIKE %s)
            GROUP BY t.id, u.nome
            ORDER BY t.atualizado_em DESC
            """,
            (uid, f"%{busca}%", f"%{busca}%", f"%{busca}%")
        )
    else:
        treinos = query(
            """
            SELECT t.id, t.nome, t.descricao, t.criado_em, u.nome AS autor_nome,
                   COUNT(d.id) AS total_dias
            FROM treinos t
            JOIN usuarios u ON u.id = t.usuario_id
            LEFT JOIN dias_treino d ON d.treino_id = t.id
            WHERE t.publico = TRUE AND t.usuario_id != %s
            GROUP BY t.id, u.nome
            ORDER BY t.atualizado_em DESC
            """,
            (uid,)
        )

    return render_template("explorar.html", treinos=treinos, busca=busca)


@app.route("/treinos/<int:treino_id>/copiar", methods=["POST"])
@login_required
def copiar_treino(treino_id):
    uid = session["usuario_id"]

    original = query(
        "SELECT * FROM treinos WHERE id = %s AND publico = TRUE",
        (treino_id,), one=True
    )
    if not original:
        flash("Treino não disponível para cópia.", "error")
        return redirect(url_for("explorar"))

    row = query_returning(
        """
        INSERT INTO treinos (usuario_id, nome, descricao, publico, copiado_de)
        VALUES (%s, %s, %s, FALSE, %s) RETURNING id
        """,
        (uid, original["nome"] + " (cópia)", original["descricao"], treino_id)
    )
    novo_id = row["id"]

    dias = _carregar_dias(treino_id)
    _salvar_dias(novo_id, dias)

    flash("Treino copiado! Edite à vontade.", "success")
    return redirect(url_for("editar_treino", treino_id=novo_id))


# Helpers internos

def _salvar_dias(treino_id, dias):
    conn = get_db()
    cur = conn.cursor()
    for ordem_dia, dia in enumerate(dias):
        nome_dia = (dia.get("nome") or "").strip() or f"Dia {ordem_dia + 1}"
        cur.execute(
            "INSERT INTO dias_treino (treino_id, nome, ordem) VALUES (%s, %s, %s) RETURNING id",
            (treino_id, nome_dia, ordem_dia)
        )
        dia_id = cur.fetchone()["id"]
        for ordem_ex, ex in enumerate(dia.get("exercicios", [])):
            nome_ex = (ex.get("nome") or "").strip()
            if not nome_ex:
                continue
            series = int(ex.get("series") or 1)
            reps = (ex.get("repeticoes") or "").strip() or "0"
            cur.execute(
                "INSERT INTO exercicios (dia_id, nome, series, repeticoes, ordem) VALUES (%s,%s,%s,%s,%s)",
                (dia_id, nome_ex, series, reps, ordem_ex)
            )
    conn.commit()
    cur.close()


def _carregar_dias(treino_id):
    dias = query(
        "SELECT * FROM dias_treino WHERE treino_id = %s ORDER BY ordem",
        (treino_id,)
    )
    result = []
    for dia in dias:
        exercicios = query(
            "SELECT * FROM exercicios WHERE dia_id = %s ORDER BY ordem",
            (dia["id"],)
        )
        result.append({"dia": dict(dia), "exercicios": [dict(e) for e in exercicios]})
    return result



if __name__ == "__main__":
    app.run(debug=True)
