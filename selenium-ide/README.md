# Selenium IDE ? Semana 7 (TecnoShop)

Archivo: `login-carrito.side` (formato Selenium IDE 3.0).

## Qu? cubre
- Login v?lido en TecnoShop (`standard_user` / `secret_sauce`).
- Verificaci?n del cat?logo y agregado de **Laptop Pro 14** al carrito (badge = 1).

## C?mo ejecutarlo (interactivo)
1. Levantar el SUT: `python server.py --port 8765` (SUT en `http://127.0.0.1:8765/sut/`).
2. Abrir la extensi?n **Selenium IDE** en el navegador (Chrome/Firefox).
3. `Open an existing project` ? seleccionar `login-carrito.side`.
4. Verificar la Base URL (`http://127.0.0.1:8765/sut`) y ejecutar la suite/prueba.

> Nota: el `.side` es un entregable de **dise?o** (Selenium IDE). La ejecuci?n automatizada equivalente y repetible se realiza con Selenium WebDriver/TestNG en `../selenium/` y en la suite `semana2` (evidencia real en `evidence/`).
