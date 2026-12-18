from app import app


def test_health_endpoint():
    # Cria um cliente de teste Flask
    client = app.test_client()

    # Consulta o endpoint de saúde da API
    resp = client.get("/health")

    # Verifica o código HTTP e o conteúdo JSON
    assert resp.status_code == 200
    dados = resp.get_json()
    assert dados["status"] == "ok"

    # Falha proposital para demonstrar a CI
    assert dados["aluno_id"] == "aluno-2191"
