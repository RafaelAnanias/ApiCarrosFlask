from flask import (
    Blueprint, render_template, request, redirect, url_for, 
    jsonify, make_response, flash
)
from app import db
from app.models import Carro

# Criamos um Blueprint. É como um "mini-app" para organizar rotas.
bp = Blueprint('main', __name__)

# --- ROTAS DO FRONT-END (HTML) ---

@bp.route('/', methods=['GET'])
def index():
    """Página principal: Lista todos os carros."""
    carros = Carro.query.all()
    return render_template('index.html', carros=carros)

@bp.route('/novo', methods=['GET', 'POST'])
def novo_carro():
    """Página para adicionar um novo carro."""
    if request.method == 'POST':
        marca = request.form.get('marca')
        modelo = request.form.get('modelo')
        ano = request.form.get('ano')

        if not all([marca, modelo, ano]):
            flash('Todos os campos (marca, modelo, ano) são obrigatórios.', 'danger')
            return render_template('form_carro.html', title='Novo Carro', carro=None)
        
        try:
            ano_int = int(ano)
            novo_carro = Carro(marca=marca, modelo=modelo, ano=ano_int)
            db.session.add(novo_carro)
            db.session.commit()
            flash('Carro cadastrado com sucesso!', 'success')
            return redirect(url_for('main.index'))
        except ValueError:
            flash('O campo "ano" deve ser um número.', 'danger')
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao cadastrar carro: {e}', 'danger')

    return render_template('form_carro.html', title='Novo Carro', carro=None)

@bp.route('/editar/<int:carro_id>', methods=['GET', 'POST'])
def editar_carro(carro_id):
    """Página para editar um carro existente."""
    carro = Carro.query.get_or_404(carro_id)

    if request.method == 'POST':
        marca = request.form.get('marca')
        modelo = request.form.get('modelo')
        ano = request.form.get('ano')

        if not all([marca, modelo, ano]):
            flash('Todos os campos (marca, modelo, ano) são obrigatórios.', 'danger')
            return render_template('form_carro.html', title='Editar Carro', carro=carro)

        try:
            carro.marca = marca
            carro.modelo = modelo
            carro.ano = int(ano)
            db.session.commit()
            flash('Carro atualizado com sucesso!', 'success')
            return redirect(url_for('main.index'))
        except ValueError:
            flash('O campo "ano" deve ser um número.', 'danger')
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao atualizar carro: {e}', 'danger')
    
    return render_template('form_carro.html', title='Editar Carro', carro=carro)

@bp.route('/deletar/<int:carro_id>', methods=['POST'])
def deletar_carro_post(carro_id):
    """Ação de deletar um carro (usada pelo formulário na index)."""
    carro = Carro.query.get_or_404(carro_id)
    try:
        db.session.delete(carro)
        db.session.commit()
        flash('Carro deletado com sucesso!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Erro ao deletar carro: {e}', 'danger')
    
    return redirect(url_for('main.index'))


# --- ROTAS DA API (JSON) ---
# (Mantive sua API original, mas agora usando o ORM e prefixada com /api)

@bp.route('/api/carros', methods=['GET'])
def get_carros():
    carros_obj = Carro.query.all()
    carros_json = [carro.to_dict() for carro in carros_obj]
    return make_response(
        jsonify(
            mensagem='Lista de Carros',
            dados=carros_json
        ), 200
    )

@bp.route('/api/carros', methods=['POST'])
def create_carro():
    novo_carro_data = request.json or {}
    marca = novo_carro_data.get('marca')
    modelo = novo_carro_data.get('modelo')
    ano = novo_carro_data.get('ano')

    if not all([marca, modelo, ano]):
        return make_response(
            jsonify(mensagem='Campos marca, modelo e ano são obrigatórios.'), 400
        )
    
    try:
        novo_carro_obj = Carro(marca=marca, modelo=modelo, ano=int(ano))
        db.session.add(novo_carro_obj)
        db.session.commit()
        
        return make_response(
            jsonify(
                mensagem='Carro cadastrado com sucesso.',
                carro=novo_carro_obj.to_dict()
            ), 201
        )
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify(mensagem=f'Erro ao cadastrar: {e}'), 500)


@bp.route('/api/carros/<int:carro_id>', methods=['PUT'])
def update_carro(carro_id):
    carro = Carro.query.get_or_404(carro_id)
    dados = request.json or {}

    marca = dados.get('marca')
    modelo = dados.get('modelo')
    ano = dados.get('ano')

    if marca is None and modelo is None and ano is None:
        return make_response(jsonify(mensagem='Informe ao menos um campo: marca, modelo ou ano.'), 400)

    try:
        if marca is not None:
            carro.marca = marca
        if modelo is not None:
            carro.modelo = modelo
        if ano is not None:
            carro.ano = int(ano)
            
        db.session.commit()
        return make_response(jsonify(mensagem='Carro atualizado com sucesso.', carro=carro.to_dict()), 200)
    
    except ValueError:
        return make_response(jsonify(mensagem='Campo "ano" deve ser um número inteiro.'), 400)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify(mensagem=f'Erro ao atualizar: {e}'), 500)


@bp.route('/api/carros/<int:carro_id>', methods=['DELETE'])
def remove_carro(carro_id):
    carro = Carro.query.get_or_404(carro_id)
    try:
        db.session.delete(carro)
        db.session.commit()
        return make_response(jsonify(mensagem='Carro deletado com sucesso.', id=carro_id), 200)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify(mensagem=f'Erro ao deletar: {e}'), 500)