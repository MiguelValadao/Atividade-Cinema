from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for

from models import Filme, Ingresso, Sala, Sessao, db

cinema_bp = Blueprint("cinema", __name__, url_prefix="/cinema")


@cinema_bp.route("/")
def index():
    sessoes = Sessao.listar_com_detalhes()
    return render_template("cinema/lista_sessoes.html", sessoes=sessoes)


@cinema_bp.route("/sessao/cadastrar", methods=["GET", "POST"])
def cadastrar_sessao():
    filmes = Filme.listar()
    salas = Sala.listar()

    if request.method == "POST":
        filme_id = request.form["filme_id"]
        sala_id = request.form["sala_id"]
        data_hora = datetime.fromisoformat(request.form["data_hora"])
        preco = float(request.form["preco"])
        Sessao.criar_sessao(filme_id, sala_id, data_hora, preco)
        return redirect(url_for("cinema.index"))

    return render_template(
        "cinema/formulario_sessao.html",
        filmes=filmes,
        salas=salas,
    )


@cinema_bp.route("/filme/cadastrar", methods=["GET", "POST"])
def cadastrar_filme():
    if request.method == "POST":
        titulo = request.form["titulo"]
        duracao_min = int(request.form["duracao_min"])
        classificacao = request.form["classificacao"]
        Filme.salvar(titulo, duracao_min, classificacao)
        return redirect(url_for("cinema.index"))

    return render_template("cinema/formulario_filme.html")


@cinema_bp.route("/sessao/<int:sessao_id>/comprar", methods=["GET", "POST"])
def comprar_ingresso(sessao_id):
    sessao = Sessao.query.get_or_404(sessao_id)

    if request.method == "POST":
        assento = request.form["assento"]
        nome_comprador = request.form["nome_comprador"]
        Ingresso.salvar(sessao_id, assento, nome_comprador)
        return redirect(url_for("cinema.index"))

    return render_template("cinema/formulario_ingresso.html", sessao=sessao)
