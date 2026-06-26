# Urban Routes - Sprint 9

## Descripción del proyecto

Este proyecto contiene pruebas automatizadas para la aplicación Urban Routes utilizando Selenium WebDriver y Python.

Las pruebas verifican el flujo completo de solicitud de un taxi, incluyendo:

* Configuración de ruta.
* Selección de la tarifa Comfort.
* Ingreso del número telefónico.
* Agregar un método de pago.
* Agregar un mensaje para el conductor.
* Activar la opción de manta y pañuelos.
* Agregar helados al pedido.
* Reserva de un taxi.

## Tecnologías y técnicas utilizadas

### Tecnologías

* Python 3
* Selenium WebDriver
* Pytest
* ChromeDriver
* Git
* GitHub

### Técnicas

* Automatización de pruebas UI.
* Localizadores Selenium (ID, XPath, CSS Selector y Class Name).
* Esperas explícitas (WebDriverWait).
* Patrón de diseño Page Object Model (POM).
* Control de versiones con Git.

## Ejecución de las pruebas

1. Clonar el repositorio:

```bash
git clone <https://github.com/manuelchamputiz/qa-project-Urban-Routes-es.git>
```

2. Acceder al proyecto:

```bash
cd qa-project-Urban-Routes-es
```

3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

4. Ejecutar las pruebas:

```bash
pytest main.py -v
```

## Autor

Manuel Champutiz
