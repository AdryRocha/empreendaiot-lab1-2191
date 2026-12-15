# ============================================================
# EmpreendAIoT - Módulo 4.2
# Lab 1 - API REST no Google Cloud Shell
# Identificador: aluno-2191
# ============================================================

# Importa as funcionalidades necessárias do Flask.
from flask import Flask, jsonify, request

# Cria a aplicação Flask.
app = Flask(__name__)

# Identificador acadêmico.
ALUNO_ID = "aluno-2191"

# Dicionário utilizado para armazenar itens em memória.
ITENS = {}


# ============================================================
# ENDPOINT 1 - Verificação da disponibilidade da API
# ============================================================

@app.route("/health", methods=["GET"])
def health():

    # Retorna o estado da aplicação e o identificador do aluno.
    return jsonify({
        "status": "ok",
        "aluno_id": ALUNO_ID
    }), 200


# ============================================================
# ENDPOINT 2 - Criação ou substituição de um item
# ============================================================

@app.route("/itens/<item_id>", methods=["PUT"])
def upsert_item(item_id):

    # Recebe o conteúdo JSON enviado pelo cliente.
    dados = request.get_json(silent=True) or {}

    # Verifica se os dados possuem o campo obrigatório "nome".
    if not isinstance(dados, dict) or "nome" not in dados:

        # Retorna HTTP 400 quando a requisição é inválida.
        return jsonify({
            "erro": "campo 'nome' obrigatorio",
            "aluno_id": ALUNO_ID
        }), 400

    # Cria ou substitui o item no dicionário.
    ITENS[item_id] = {
        "id": item_id,
        "nome": dados["nome"]
    }

    # Retorna o item armazenado com HTTP 200.
    return jsonify(ITENS[item_id]), 200


# ============================================================
# INICIALIZAÇÃO DA APLICAÇÃO
# ============================================================

if __name__ == "__main__":

    # Inicia o servidor Flask na porta 8080.
    app.run(host="0.0.0.0", port=8080)
