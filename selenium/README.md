# Pruebas Selenium de TecnoShop

Este directorio contiene la automatizaci?n funcional de **TecnoShop** (SUT propio) con **Selenium WebDriver 4 + TestNG + Maven** (semanas 8-17).

- Proyecto Maven: `pom.xml` (Java 17, Selenium 4, TestNG, H2, Surefire).
- Suite TestNG: `testng.xml` (paquete `tests` en Chrome; `LoginPomTest` tambi?n en Edge).
- C?digo: `src/test/java/` (`base/`, `pages/` POM, `tests/`, `utils/DbUtil`).
- Dise?o Selenium IDE (Semana 7): `../selenium-ide/login-carrito.side`.

## Ejecutar

Levantar primero el SUT (panel/servidor):

```powershell
python server.py --port 8765
# SUT: http://127.0.0.1:8765/sut/
```

Ejecutar la suite (desde la ra?z del repo):

```powershell
mvn -f selenium/pom.xml test
```

Ejecutar una clase o un navegador concreto:

```powershell
mvn -f selenium/pom.xml test "-Dtest=CompraTest" "-Dbrowser=chrome"
mvn -f selenium/pom.xml test "-Dtest=LoginPomTest" "-Dbrowser=edge"
```

Variables: `SUT_BASE_URL` (por defecto `http://127.0.0.1:8765/sut`) y `BROWSER` (`chrome`/`edge`). Los navegadores se ejecutan en modo headless.

## Excepciones frecuentes y c?mo se manejan

| Excepci?n | Causa t?pica | Manejo aplicado |
|---|---|---|
| `NoSuchElementException` | Localizador inexistente o DOM a?n no cargado | Localizadores estables (`id`/`data-test`/CSS) y esperas expl?citas/fluidas (`EsperasTest`, POM). |
| `StaleElementReferenceException` | El DOM se recarg? tras un POST/navegaci?n | Re-localizar y esperar carga (`LoginPage`/`DriverFactory.esperarCarga`, reintento controlado). |
| `ElementNotInteractableException` | Elemento oculto o no habilitado | Esperar visibilidad/habilitaci?n; demo controlada en `ExcepcionesTest` (`/sut/dynamic/1`). |
| `TimeoutException` | La condici?n no se cumpli? a tiempo | `WebDriverWait` con condici?n observable; diagn?stico por captura/log (evidence). |

Evidencia real de ejecuci?n: `evidence/latest.json` y `evidence/runs/<id>/` (reporte Surefire/TestNG y `reporte-selenium.html`).
