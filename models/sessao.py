from . import db
from .base import ModeloBase


class Sessao(ModeloBase):
    __tablename__ = "sessoes"

    # FKs
    filme_id = db.Column(db.Integer, db.ForeignKey("filmes.id"), nullable=False)
    sala_id = db.Column(db.Integer, db.ForeignKey("salas.id"), nullable=False)
    data_hora = db.Column(db.DateTime, nullable=False)
    preco = db.Column(db.Float, nullable=False)

    # Relationships
    filme = db.relationship("Filme", back_populates="sessoes")
    sala = db.relationship("Sala", back_populates="sessoes")
    ingressos = db.relationship("Ingresso", back_populates="sessao", cascade="all, delete-orphan")

    @classmethod
    def listar_com_detalhes(cls):
        return cls.query.options(
            db.joinedload(cls.filme),
            db.joinedload(cls.sala)
        ).order_by(cls.data_hora.desc()).all()
    
    @classmethod
    def criar_sessao(cls, filme_id, sala_id, data_hora, preco):
        """Método auxiliar para criar uma nova sessão"""
        sessao = cls(
            filme_id=filme_id,
            sala_id=sala_id,
            data_hora=data_hora,
            preco=preco
        )
        db.session.add(sessao)
        db.session.commit()
        return sessao
    
    def ingressos_disponiveis(self):
        """Retorna quantos ingressos ainda estão disponíveis"""
        if not self.sala:
            return 0
        return self.sala.capacidade - len(self.ingressos)