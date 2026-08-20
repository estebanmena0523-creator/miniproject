# 🚀 Mi Laboratorio de Reservas (Reservation Testing Lab)

¡Hola! Este proyecto es como un **juego ordenado de fichas** que ayuda a una tiendita a organizar citas y reservas sin equivocarse ni chocar horarios.

---

## 🛠️ ¿Cómo se creó y ejecutó este proyecto?

Para armar este proyecto paso a paso en la computadora, usamos estos comandos:

1. **Crear y activar el entorno virtual (la caja secreta):**
   ```cmd
   python -m venv venv
   venv\Scripts\activate

2 **Instalar la herramienta de pruebas:**
pip install pytest

3 **Crear las carpetas y archivos necesarios:**
mkdir app 
mkdir tests
type nul > app\__init__.py
type nul > app\exceptions.py
type nul > app\validators.py
type nul > app\repositories.py
type nul > app\reservation_service.py
type nul > tests\conftest.py
type nul > tests\test_validators.py
type nul > tests\test_reservation_service.py
type nul > README.md

4**Ejecutar todas las pruebas:**
python -m pytest -v

5**Resultado prueba general**
tests/test_reservation_service.py::test_create_reservation_success PASSED                                        [  3%]
tests/test_reservation_service.py::test_duplicate_reservation_raises_error PASSED                                [  6%]
tests/test_reservation_service.py::test_validation_failure_does_not_persist PASSED                               [  9%]
tests/test_reservation_service.py::test_repository_independence PASSED                                           [ 12%]
tests/test_validators.py::test_validate_customer_name_valid[  Carlos P\xe9rez  -Carlos P\xe9rez] PASSED           [ 15%]
tests/test_validators.py::test_validate_customer_name_valid[Ana-Ana] PASSED                                      [ 18%]
tests/test_validators.py::test_validate_customer_name_valid[Valentina-Valentina] PASSED                          [ 21%]
tests/test_validators.py::test_validate_customer_name_invalid[Al] PASSED                                         [ 24%]
tests/test_validators.py::test_validate_customer_name_invalid[   ] PASSED                                        [ 27%]
tests/test_validators.py::test_validate_customer_name_invalid[Jo] PASSED                                         [ 30%]
tests/test_validators.py::test_validate_customer_name_invalid[] PASSED                                           [ 33%]
tests/test_validators.py::test_validate_service_valid[asesoria-asesoria] PASSED                                  [ 36%]
tests/test_validators.py::test_validate_service_valid[  SOPORTE  -soporte] PASSED                                [ 39%]
tests/test_validators.py::test_validate_service_valid[DEMOSTRACION-demostracion] PASSED                          [ 42%]
tests/test_validators.py::test_validate_service_invalid[consultoria] PASSED                                      [ 45%]
tests/test_validators.py::test_validate_service_invalid[auditoria] PASSED                                        [ 48%]
tests/test_validators.py::test_validate_service_invalid[   ] PASSED                                              [ 51%]
tests/test_validators.py::test_validate_duration_valid[30] PASSED                                                [ 54%]
tests/test_validators.py::test_validate_duration_valid[60] PASSED                                                [ 57%]
tests/test_validators.py::test_validate_duration_invalid[15] PASSED                                              [ 60%]
tests/test_validators.py::test_validate_duration_invalid[45] PASSED                                              [ 63%]
tests/test_validators.py::test_validate_duration_invalid[90] PASSED                                              [ 66%]
tests/test_validators.py::test_validate_duration_invalid[120] PASSED                                             [ 69%]
tests/test_validators.py::test_validate_reservation_date_valid PASSED                                            [ 72%]
tests/test_validators.py::test_validate_reservation_date_past PASSED                                             [ 75%]
tests/test_validators.py::test_validate_reservation_date_weekend[weekend_date0] PASSED                           [ 78%]
tests/test_validators.py::test_validate_reservation_date_weekend[weekend_date1] PASSED                           [ 81%]
tests/test_validators.py::test_validate_reservation_time_valid[res_time0-30] PASSED                              [ 84%]
tests/test_validators.py::test_validate_reservation_time_valid[res_time1-30] PASSED                              [ 87%]
tests/test_validators.py::test_validate_reservation_time_valid[res_time2-60] PASSED                              [ 90%]
tests/test_validators.py::test_validate_reservation_time_invalid[res_time0-30] PASSED                            [ 93%]
tests/test_validators.py::test_validate_reservation_time_invalid[res_time1-30] PASSED                            [ 96%]
tests/test_validators.py::test_validate_reservation_time_invalid[res_time2-30] PASSED                            [100%]

================================================= 33 passed in 0.45s ==================================================

6** Ejecutar código específico**
python -m pytest tests/test_validators.py -v
python -m pytest -k duration -v

7 **Resultados de las pruebas específicas**
tests/test_validators.py::test_validate_customer_name_valid[  Carlos P\xe9rez  -Carlos P\xe9rez] PASSED          [  3%]
tests/test_validators.py::test_validate_customer_name_valid[Ana-Ana] PASSED                                      [  6%]
tests/test_validators.py::test_validate_customer_name_valid[Valentina-Valentina] PASSED                          [ 10%]
tests/test_validators.py::test_validate_customer_name_invalid[Al] PASSED                                         [ 13%]
tests/test_validators.py::test_validate_customer_name_invalid[   ] PASSED                                        [ 17%]
tests/test_validators.py::test_validate_customer_name_invalid[Jo] PASSED                                         [ 20%]
tests/test_validators.py::test_validate_customer_name_invalid[] PASSED                                           [ 24%]
tests/test_validators.py::test_validate_service_valid[asesoria-asesoria] PASSED                                  [ 27%]
tests/test_validators.py::test_validate_service_valid[  SOPORTE  -soporte] PASSED                                [ 31%]
tests/test_validators.py::test_validate_service_valid[DEMOSTRACION-demostracion] PASSED                          [ 34%]
tests/test_validators.py::test_validate_service_invalid[consultoria] PASSED                                      [ 37%]
tests/test_validators.py::test_validate_service_invalid[auditoria] PASSED                                        [ 41%]
tests/test_validators.py::test_validate_service_invalid[   ] PASSED                                              [ 44%]
tests/test_validators.py::test_validate_duration_valid[30] PASSED                                                [ 48%]
tests/test_validators.py::test_validate_duration_valid[60] PASSED                                                [ 51%]
tests/test_validators.py::test_validate_duration_invalid[15] PASSED                                              [ 55%]
tests/test_validators.py::test_validate_duration_invalid[45] PASSED                                              [ 58%]
tests/test_validators.py::test_validate_duration_invalid[90] PASSED                                              [ 62%]
tests/test_validators.py::test_validate_duration_invalid[120] PASSED                                             [ 65%]
tests/test_validators.py::test_validate_reservation_date_valid PASSED                                            [ 68%]
tests/test_validators.py::test_validate_reservation_date_past PASSED                                             [ 72%]
tests/test_validators.py::test_validate_reservation_date_weekend[weekend_date0] PASSED                           [ 75%]
tests/test_validators.py::test_validate_reservation_date_weekend[weekend_date1] PASSED                           [ 79%]
tests/test_validators.py::test_validate_reservation_time_valid[res_time0-30] PASSED                              [ 82%]
tests/test_validators.py::test_validate_reservation_time_valid[res_time1-30] PASSED                              [ 86%]
tests/test_validators.py::test_validate_reservation_time_valid[res_time2-60] PASSED                              [ 89%]
tests/test_validators.py::test_validate_reservation_time_invalid[res_time0-30] PASSED                            [ 93%]
tests/test_validators.py::test_validate_reservation_time_invalid[res_time1-30] PASSED                            [ 96%]
tests/test_validators.py::test_validate_reservation_time_invalid[res_time2-30] PASSED                            [100%]

================================================= 29 passed in 0.11s ==================================================
tests/test_validators.py::test_validate_duration_valid[30] PASSED                                                [ 16%]
tests/test_validators.py::test_validate_duration_valid[60] PASSED                                                [ 33%]
tests/test_validators.py::test_validate_duration_invalid[15] PASSED                                              [ 50%]
tests/test_validators.py::test_validate_duration_invalid[45] PASSED                                              [ 66%]
tests/test_validators.py::test_validate_duration_invalid[90] PASSED                                              [ 83%]
tests/test_validators.py::test_validate_duration_invalid[120] PASSED                                             [100%]

========================================== 6 passed, 27 deselected in 0.06s ===========================================

8 **¿Qué hay dentro de las carpetas principales? **

app/ — Lógica principal de la aplicación
__init__.py: Indica que app es un paquete de Python y permite organizar e importar sus módulos.
exceptions.py: Define los errores personalizados, por ejemplo, cuando una reserva tiene datos inválidos o está duplicada.
validators.py: Valida los datos de entrada, como nombre, servicio, duración, fecha y horario.
repositories.py: Se encarga de almacenar y consultar las reservas. En este proyecto, funciona como una capa de acceso a los datos.
reservation_service.py: Contiene la lógica principal y coordina las validaciones, los errores y el almacenamiento para crear una reserva correctamente.

tests/ — Pruebas automatizadas
conftest.py: Configura elementos reutilizables para las pruebas, como fixtures, repositorios y servicios de prueba.
test_validators.py: Comprueba que las validaciones acepten datos correctos y rechacen datos inválidos.
test_reservation_service.py: Verifica el funcionamiento completo del servicio de reservas, incluyendo la creación y la detección de reservas duplicadas.

.gitignore — Archivos que Git debe ignorar
Indica a Git qué archivos y carpetas no deben subirse al repositorio, como:
__pycache__/
Archivos temporales de Python.
Entornos virtuales como .venv/.
Otros archivos que no forman parte del código principal.
Aquí tienes la explicación organizada en texto fluido y claro, sin tablas:

**app**: Contiene el código principal de la aplicación.
**tests/**: Contiene las pruebas automatizadas.
**venv/**: Contiene el entorno virtual y las librerías instaladas.
**__pycache__/**: Guarda archivos .pyc generados automáticamente por Python.
**.pytest_cache/**: Guarda información temporal generada por pytest.
**.gitignore**: Indica qué archivos o carpetas Git debe ignorar.
**requirements-dev.txt**: Lista las dependencias necesarias para desarrollo y pruebas.
**README.md**: Documenta y explica el proyecto.
**pyproject.toml**: Contiene la configuración del proyecto y de las herramientas de Python.

Conclusión
Hacer pruebas automáticas es como ponerle frenos seguros a una bicicleta antes de salir a rodar: nos permite atrapar los errores antes de que se conviertan en problemas grandes, asegurando que nuestro código funcione siempre a la primera y sin trampas.
