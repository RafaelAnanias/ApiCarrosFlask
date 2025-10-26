from app import db

class Carro(db.Model):
    __tablename__ = 'carros' # Garante que o nome da tabela é 'carros'

    id = db.Column(db.Integer, primary_key=True)
    marca = db.Column(db.String(100))
    modelo = db.Column(db.String(100))
    ano = db.Column(db.Integer)

    def to_dict(self):
        """Converte o objeto Carro para um dicionário (útil para API JSON)."""
        return {
            'id': self.id,
            'marca': self.marca,
            'modelo': self.modelo,
            'ano': self.ano
        }

    def __repr__(self):
        return f'<Carro {self.marca} {self.modelo}>'