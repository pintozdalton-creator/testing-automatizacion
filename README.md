# TecnoShop ? Testing y Automatizaci?n de Pruebas Funcionales (2026-II)

Proyecto formativo del m?dulo *Testing y Automatizaci?n de Pruebas Funcionales* (IESTP Manuel N??ez Butr?n, Juliaca). **TecnoShop** es una tienda de tecnolog?a y servicio t?cnico desarrollada como aplicaci?n bajo prueba, independiente del proyecto de otro estudiante.

> Informe general completo: [`INFORME_FINAL.md`](INFORME_FINAL.md)

## C?mo ejecutar

```powershell
python server.py --port 8765
```

- Panel de control y evidencias: http://127.0.0.1:8765
- Aplicaci?n bajo prueba (TecnoShop): http://127.0.0.1:8765/sut/
- El panel ejecuta las suites reales (`semana2`, `newman`, `junit`, `selenium`, `all`) con `shell=False` y lista blanca de comandos.

Credenciales de prueba TecnoShop: `standard_user / secret_sauce` (v?lido), `locked_out_user / secret_sauce` (bloqueado).

Pruebas por l?nea de comandos (con el servidor arriba para las suites web/API):

```powershell
python runners/run_semana2.py --run-dir evidence/runs/manual
python runners/run_newman.py --run-dir evidence/runs/manual
python runners/run_junit.py --run-dir evidence/runs/manual
python runners/run_selenium_maven.py --run-dir evidence/runs/manual
npm run test:api
```

## Estructura

| Ruta | Contenido |
|---|---|
| `sut/` | Aplicaci?n web bajo prueba TecnoShop (Python stdlib, sin dependencias externas) |
| `server.py`, `web/` | Servidor local seguro y panel web de ejecuci?n real, historial y evidencias |
| `semana-02-casos-de-prueba/` | Cat?logo `casos.json`, matriz `casos.md`, lista de cotejo y generador |
| `unitarias/` | JUnit 5 + JaCoCo: `Calificador` (camino b?sico V(G)=5) y validaci?n del cat?logo |
| `postman/` | Colecci?n `API-Posts.postman_collection.json` (JSONPlaceholder + API de TecnoShop) y reporte |
| `selenium-ide/` | Dise?o `login-carrito.side` (Selenium IDE 3.0) |
| `selenium/` | Maven + Selenium WebDriver 4 + TestNG + POM + H2 (semanas 8?17) |
| `runners/` | Ejecutores reales invocados por el servidor |
| `docs/semanas/` | Documentaci?n de las semanas 1?17 con resultados de ejecuciones reales |
| `evidence/` | `latest.json`, `history.json` y `runs/<id>/` con capturas y reportes |
| `INFORME_FINAL.md` | Informe final completo |

## Estado de la ?ltima ejecuci?n registrada

**Ejecución registrada:** `20261223_002242_fd37` · **Finalizada:** 2026-12-23T00:24:58-05:00 · **Totales:** 66 ejecutados / 66 aprobados / 0 fallidos

| Suite | Herramienta | Total | Aprobados | Fallidos |
|---|---|---:|---:|---:|
| semana2 | Selenium WebDriver 4 + Chrome headless | 8 | 8 | 0 |
| newman | Postman + Newman 6 (JSONPlaceholder + TecnoShop) | 8 | 8 | 0 |
| junit | JUnit 5 + Maven Surefire 3.2.5 + JaCoCo | 16 | 16 | 0 |
| selenium | Selenium 4 + TestNG + H2 (Maven) | 34 | 34 | 0 |


## Documentaci?n

- [Informe final](INFORME_FINAL.md)
- [?ndice de semanas](docs/indice.md)
- [Correspondencia s?labo ? entregas](docs/silabo/README.md)
- [Matriz de casos Semana 2](semana-02-casos-de-prueba/casos.md)
- [Lista de cotejo Semana 2](semana-02-casos-de-prueba/lista-cotejo.md)
- [Gu?a Selenium](selenium/README.md) ? [Gu?a Postman/Newman](postman/README.md) ? [Gu?a Selenium IDE](selenium-ide/README.md)

## Seguridad

Por defecto el servidor solo escucha en localhost y no requiere token. Si se expone en una red (`--host 0.0.0.0`) exige `TESTING_DASHBOARD_TOKEN` de al menos 12 caracteres o `--generate-token`. `POST /api/run` usa lista blanca de suites, valida `case_ids` con `^CP-0[1-8]$`, nunca usa `shell=True` y confina todas las lecturas de archivos al directorio del proyecto.
