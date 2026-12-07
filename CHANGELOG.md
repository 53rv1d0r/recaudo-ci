# Changelog

Todos los cambios relevantes del proyecto `recaudo-ci` se documentan en este archivo.
El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y este repositorio adopta [Versionado Semántico](https://semver.org/lang/es/).

## [3.0.0] - 2026-12-06

### Added
- Workflow de integración continua en **GitHub Actions** (`.github/workflows/ci.yml`) disparado automáticamente en `push` y `pull_request` sobre `main`.
- Pipeline de integración y entrega continua en **CircleCI** (`.circleci/config.yml`) con creación de red aislada, base de datos efímera `recaudo_test`, pruebas automatizadas y publicación en **GitHub Container Registry (`ghcr.io`)**.
- Publicación automática de la imagen `ghcr.io/53rv1d0r/recaudo-ci-api` con etiquetas `latest` y el *SHA* corto del *commit* tras superar las pruebas en `main`.
- Archivo `CHANGELOG.md` para trazabilidad de versiones y hitos del repositorio.

### Changed
- Parametrización de credenciales en `Dockerfile.db` mediante instrucciones `ARG`, documentando explícitamente que el valor por defecto es solo de respaldo para pruebas locales y efímeras.
- Aclaración técnica del alcance de `recaudo-ci` como entorno aislado de pruebas de integración frente a la base de datos empresarial `db_etl_recaudo` de `etl_recaudo`.

### Fixed
- Robustecimiento de `tests/test_conexion.py` para exigir `status == "ok"` y resolución DNS/TCP real hacia el alias `db` en el puerto `5432`, evitando falsos positivos.
- Inclusión de `PYTHONPATH=.` y ejecución con `python -m pytest -v` en CircleCI para resolver `ModuleNotFoundError: No module named 'app'` durante la recolección de pruebas.

## [2.0.0] - 2026-11-22

### Added
- Pipeline declarativo de **Jenkins** (`Jenkinsfile`) con disparo automático mediante `Poll SCM` (`H/2 * * * *`).
- Etapas automatizadas de `Checkout SCM`, `Build`, `Test` y limpieza garantizada en `post { always { ... } }`.
- Inyección segura de credenciales de base de datos en tiempo de ejecución mediante `withCredentials` (`recaudo-db-credentials`).

## [1.0.0] - 2026-11-08

### Added
- Estructura inicial del repositorio `recaudo-ci` con arquitectura desacoplada de dos servicios en contenedores Docker (`api` en Python y `db` en PostgreSQL).
- Definición de `Dockerfile`, `Dockerfile.db` y pruebas iniciales de conectividad en `tests/test_conexion.py`.