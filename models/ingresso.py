from . import db
from .base import ModeloBase


class Ingresso(ModeloBase):
    """Opcional — vale ponto extra se implementar compra de ingresso."""

    __tablename__ = "ingressos"

    # FK sessao_id → sessoes.id
    sessao_id = db.Column(db.Integer, db.ForeignKey("sessoes.id"), nullable=False)
    assento = db.Column(db.String(10), nullable=False)
    nome_comprador = db.Column(db.String(120), nullable=False)

    # Relationship: um ingresso pertence a uma sessão
    sessao = db.relationship("Sessao", back_populates="ingressos")

    @classmethod
    def salvar(cls, sessao_id, assento, nome_comprador):
        ingresso = cls(
            sessao_id=sessao_id,
            assento=assento,
            nome_comprador=nome_comprador,
        )
        db.session.add(ingresso)
        db.session.commit()
        return ingresso