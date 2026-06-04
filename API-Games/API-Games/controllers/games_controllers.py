from models.games_models import game
from db import db
import json
from flask import make_response, request

def get_games():
    games = games.query.all()
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de Games.',
            'dados': [game.json() for game in games]
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response

def get_game_by_id(game_id):
    games = game.query.get(game_id)

    if game:
        response = make_response(
            json.dumps({
                'mensagem': 'Game encontrado.',
                'dados': game.json()
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    else:
        response = make_response(
            json.dumps({'mensagem': 'Game não encontrado.', 'dados': {}}, ensure_ascii=False),
            404
        )
        response.headers['Content-Type'] = 'application/json'
        return response

def create_game(game_data):
    if not all(key in game_data for key in ['titulo', 'genero', 'desenvolvedor', 'plataforma']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos, Título, gênero, desenvolvedor e plataforma são obrigatórios.'}, ensure_ascii=False),
            400
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    
    novo_game = game(
        titulo=game_data['titulo'],
        genero=game_data['genero'],
        desenvolvedor=game_data['desenvolvedor'],
        plataforma=game_data['plataforma']
    )
    
    db.session.add(novo_game)
    db.session.commit()

    response = make_response(
        json.dumps({
            'mensagem': 'Jogo cadastrado com sucesso.',
            'jogo': novo_game.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response