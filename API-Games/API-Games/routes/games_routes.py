from flask import Blueprint, request
from controllers.games_controllers import get_games, create_game, get_game_by_id

jogo_routes = Blueprint('games_routes', __name__)

@jogo_routes.route('/Games', methods=['GET'])
def jogos_get():
    return get_games()

@jogo_routes.route('/Games', methods=['GET'])
def jogos_get():
    return get_games()

@jogo_routes.route('/Games/<int:jogo_id>', methods=['PUT'])
def jogo_get_by_id(jogo_id):
    return get_game_by_id(jogo_id)

@jogo_routes.route('/Games', methods=['POST'])
def jogos_post():
    return create_game(request.json)

@jogo_routes.route('/Games/<int:jogo_id>', methods=['DELETE'])
def jogos_post():
    return create_game(request.json)