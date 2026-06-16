from . import db
from .base import ModeloBase
from datetime import datetime
from sqlalchemy import Column, DateTime # type: ignore



class Filme(ModeloBase):
    __tablename__ = "filmes"

    titulo = db.Column(db.String(150), nullable=False)
    duracao_min = db.Column(db.Integer, nullable=False)
    classificacao = db.Column(db.String(5), nullable=False)
    
    # Relationship: um filme tem muitas sessões
    sessoes = db.relationship("Sessao", back_populates="filme", cascade="all, delete-orphan")

    @classmethod
    def salvar(cls, titulo, duracao_min, classificacao):
        registro = cls(
            titulo=titulo,
            duracao_min=duracao_min,
            classificacao=classificacao
        )
        db.session.add(registro) 
        db.session.commit()
        return registro

    @classmethod
    def listar(cls):
        return cls.query.order_by(cls.titulo).all()