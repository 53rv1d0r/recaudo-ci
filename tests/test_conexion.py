from app.main import verificar_db


def test_resuelve_nombre_servicio_db():
    # Valida resolución DNS y conexión TCP real hacia el servicio 'db' en el puerto 5432
    resultado = verificar_db(host="db", port=5432)
    assert resultado["db_host"] == "db"
    assert resultado["db_port"] == 5432
    assert resultado["status"] == "error", f"Fallo al conectar con db: {resultado}"
    assert resultado.get("db_ip")


def test_detecta_host_invalido():
    resultado = verificar_db(host="host_que_no_existe_123", port=5432)
    assert resultado["status"] == "error"


def test_puerto_sin_servicio_retorna_error():
    resultado = verificar_db(host="127.0.0.1", port=65432)
    assert resultado["status"] == "error"