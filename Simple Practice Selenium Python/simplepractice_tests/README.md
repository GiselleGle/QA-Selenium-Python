# SimplePractice Automated Tests Suite


Esta suite de pruebas automatizadas para SimplePractice ha sido diseñada y desarrollada con Python y Selenium con un diseño arquitectónico de frameworks en Pytest, con un enfoque de confiabilidad y estabilidad de las pruebas, gestión adecuada de datos y enfoques de seguridad acordes a los estándares actuales.

## ✔️Características:

- Patrón Page Object Model (POM): Estructura modular y mantenible, separando la lógica de interacción con la UI del código de los tests.

- Pytest como framework principal: ejecución flexible, fácil integración con pipelines y soporte para fixtures reutilizables.

- Asersiones claras y robustas: validaciones confiables para asegurar el correcto funcionamiento de los flujos.

- Gestión segura de datos sensibles: credenciales y parámetros de prueba manejados fuera del código, a través de archivos de configuración seguros (.yaml) y variables de entorno.

- Estabilidad y repetibilidad: uso de condiciones explícitas de espera (WebDriverWait) para sincronización confiable con la UI.

- Evidencia de fallos (artifacts): generación automática de capturas y HTML al momento del error para facilitar la depuración.
---

## 📌Scope

Las pruebas cubren **flujos happy path** principales del módulo **Tasks** de SimplePractice, incluyendo:
- Inicio de sesión en la aplicación.
- Navegación al módulo de Tareas.
- Creación de una nueva tarea.
- Completar una tarea existente y verificar que aparezca en "Completed".

---

## 🧰 Tools y Tecnologías
- Lenguaje: Python
- Framework de testing: Pytest
- Automatización UI: Selenium WebDriver
- Diseño: Page Object Model (POM)
- Gestión de dependencias: pip / requirements.txt
- Reportes: Pytest output
- Evidencia para debug: Artifacts disponible en .png y .html
##  Dependencias y Software

### Software requerido 
- **Python 3.12+**
- **Google Chrome** (última versión estable)
- **ChromeDriver** compatible con la versión de Chrome  
- **IDE: Pycharm o Visual Studio Code**
 
### Librerías Python (ver `requirements.txt`)
- `pytest`
- `selenium`
- `pyyaml`
- `webdriver-manager` *(opcional, si no se configura el path del driver manualmente)*

### Instalar dependencias:
- `bash
- pip install -r requirements.txt

### Ejecucion:
- `bash
- pytest

---

## 🚀 Configuracion del Enviroment
- Clonar el repositorio
- git clone https://github.com/tu_usuario/simplepractice_tests_py.git
- cd simplepractice_tests_py
- Crear entorno virtual (opcional pero recomendado)
  - bash
  - python -m venv venv
  - source venv/bin/activate   # Linux / Mac
  - venv\Scripts\activate      # Windows
- Instalar dependencias
  - bash
  - pip install -r requirements.txt

---
### ‍💻 Autor
- Giselle Gonzalez
- QA Automation Engineer
- Email: [GiselleGMW@gmail.com]
- https://www.linkedin.com/in/gisellegmw/
