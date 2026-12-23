# Correspondencia entre el s?labo y las entregas (TecnoShop)

Unidad did?ctica: **Testing y Automatizaci?n de Pruebas Funcionales** (2026-II)  
Capacidad: UC3.C5. *Programar scripts automatizados de pruebas de software en funci?n de la evaluaci?n en la calidad de software.*

Aplicaci?n bajo prueba: **TecnoShop** (tienda de tecnolog?a y servicio t?cnico), SUT propio en `sut/app.py` servido en `/sut/`.

| Semana | Sesi?n / indicador | Contenido del s?labo | Entregable en este repo (TecnoShop) | Evidencia real |
|---:|---|---|---|---|
| 01 | Socializaci?n | Socializaci?n del s?labo, indicadores y cronograma | `docs/semanas/semana-01.md` (acta) | ? |
| 02 | C5.IL1 | QA/QC/Testing, tipos de pruebas, dise?o de casos | `semana-02-casos-de-prueba/` (`casos.json`, `casos.md`, lista de cotejo) | suite `semana2` (CP-01..CP-08) |
| 03 | C5.IL1 | M?todo del camino b?sico, cobertura | `unitarias/src/main/java/.../Calificador.java` + doc semana 3 | JaCoCo (`evidence/runs/<id>/jacoco/`) |
| 04 | C5.IL1 | Pruebas unitarias (AAA), JUnit 5 | `unitarias/src/test/java/.../CalificadorTest.java`, `CasosSemana2Test.java` | suite `junit` |
| 05 | C5.IL1 | Pruebas de integraci?n / API con Postman | `postman/API-Posts.postman_collection.json` (JSONPlaceholder + API TecnoShop) | suite `newman` |
| 06 | C5.IL1 | Automatizaci?n API con Newman | `runners/run_newman.py`, `package.json` (`npm run test:api`) | `postman/reporte-api.html` |
| 07 | C5.IL2 | Pruebas funcionales, Selenium IDE | `selenium-ide/login-carrito.side` (login + carrito TecnoShop) | dise?o `.side` (requiere extensi?n IDE) |
| 08 | C5.IL2 | Selenium WebDriver, configuraci?n, primer script | `selenium/` (Maven + Selenium 4 + TestNG), `LoginTest` | suite `selenium` |
| 09 | C5.IL2 | Localizadores tradicionales (id/name/css/xpath/...) | `tests/LocalizadoresTest.java`, `/sut/locators` | suite `selenium` |
| 10 | C5.IL2 | Interacciones DOM (clic, escribir, select, hover) | `tests/InteraccionesTest.java` | suite `selenium` |
| 11 | C5.IL2 | Localizadores relativos / avanzados (XPath/CSS) | `tests/LocalizadoresAvanzadosTest.java` | suite `selenium` |
| 12 | C5.IL2 | Esperas impl?citas, expl?citas y fluidas | `tests/EsperasTest.java`, `EsperaImplicitaTest.java` | suite `selenium` |
| 13 | C5.IL2 | Excepciones (NoSuchElement, Timeout, ElementNotInteractable, Stale) | `tests/ExcepcionesTest.java` | suite `selenium` |
| 14 | C5.IL3 | Page Object Model (POM) | `pages/*Page.java`, `tests/LoginPomTest.java` | suite `selenium` |
| 15 | C5.IL3 | Ciclo de vida TestNG + DataProvider | `tests/LoginDataTest.java`, `BaseTest` | suite `selenium` |
| 16 | C5.IL3 | Aislamiento y pruebas con BD H2 | `utils/DbUtil.java`, `tests/LoginDbTest.java` | suite `selenium` |
| 17 | C5.IL3 | Proyecto final (automatizaci?n integral) | `tests/CompraTest.java` (E2E compra), informe y panel | suite `all` (66/66 PASS) |

## Organizaci?n del trabajo

| Parte | Semanas | Contenido |
|---|---:|---|
| Parte 1 | 01?04 | Fundamentos, casos de prueba, camino b?sico/cobertura, JUnit 5 |
| Parte 2 | 05?08 | Postman/Newman, Selenium IDE, WebDriver y entorno |
| Parte 3 | 09?13 | Localizadores, interacciones, localizadores avanzados, esperas y excepciones |
| Parte 4 | 14?17 | POM, TestNG/DataProvider, H2 y proyecto final |

## Nota sobre evidencias

Los resultados "aprobado/fallido" se registran solo cuando provienen de una ejecuci?n real en `evidence/` (ver `evidence/latest.json`). El panel `server.py` ejecuta las suites con lista blanca y `shell=False`.
