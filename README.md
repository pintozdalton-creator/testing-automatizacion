# TecnoShop · Testing y Automatización de Pruebas Funcionales (2026-II)

Proyecto formativo del módulo *Testing y Automatización de Pruebas Funcionales* (IESTP Manuel Núñez Butrón, Juliaca). **TecnoShop** es una tienda de tecnología y servicio técnico desarrollada como aplicación bajo prueba, independiente del proyecto de otro estudiante.

## Inicio rápido

```text
python server.py --port 8765
```

- Panel de control y evidencias: http://127.0.0.1:8765
- Aplicación bajo prueba (TecnoShop): http://127.0.0.1:8765/sut/
- El panel ejecuta las suites reales (`semana2`, `newman`, `junit`, `selenium`, `all`) con `shell=False` y lista blanca de comandos.

Credenciales de prueba TecnoShop: `standard_user / secret_sauce` (válido), `locked_out_user / secret_sauce` (bloqueado).

## Estructura

| Ruta | Contenido |
|---|---|
| `sut/` | Aplicación web bajo prueba TecnoShop (Python stdlib, sin dependencias externas) |
| `server.py`, `web/` | Servidor local seguro y panel web de ejecución real, historial y evidencias |
| `semana-02-casos-de-prueba/` | Catálogo `casos.json`, matriz `casos.md`, lista de cotejo y generador |
| `unitarias/` | JUnit 5 + JaCoCo: `Calificador` (camino básico V(G)=5) y validación del catálogo |
| `postman/` | Colección `API-Posts.postman_collection.json` (JSONPlaceholder + API de TecnoShop) |
| `selenium-ide/` | Diseño `login-carrito.side` (Selenium IDE 3.0) |
| `selenium/` | Maven + Selenium WebDriver 4 + TestNG + POM + H2 (semanas 8–17) |
| `runners/` | Ejecutores reales invocados por el servidor |
| `docs/semanas/` | Documentación de las semanas 1–17 con resultados de ejecuciones reales |
| `evidence/` | `latest.json`, `history.json` y `runs/<id>/` con capturas y reportes |
| `INFORME_FINAL.md` | Informe final completo |

## Estado de la última ejecución registrada

**Ejecución registrada:** `20261223_002242_fd37` · **Finalizada:** 2026-12-23T00:24:58-05:00 · **Totales:** 66 ejecutados / 66 aprobados / 0 fallidos

| Suite | Herramienta | Total | Aprobados | Fallidos |
|---|---|---:|---:|---:|
| semana2 | Selenium WebDriver 4 + Chrome headless | 8 | 8 | 0 |
| newman | Postman + Newman 6 (JSONPlaceholder + TecnoShop) | 8 | 8 | 0 |
| junit | JUnit 5 + Maven Surefire 3.2.5 + JaCoCo | 16 | 16 | 0 |
| selenium | Selenium 4 + TestNG + H2 (Maven) | 34 | 34 | 0 |


## Documentación

- [Informe final](INFORME_FINAL.md)
- [Índice de semanas](docs/indice.md)
- [Matriz de casos Semana 2](semana-02-casos-de-prueba/casos.md)
- [Lista de cotejo Semana 2](semana-02-casos-de-prueba/lista-cotejo.md)

## Seguridad

Por defecto el servidor solo escucha en localhost y no requiere token. Si se expone en una red (`--host 0.0.0.0`) exige `TESTING_DASHBOARD_TOKEN` de al menos 12 caracteres o `--generate-token`. `POST /api/run` usa lista blanca de suites, valida `case_ids` con `^CP-0[1-8]$`, nunca usa `shell=True` y confina todas las lecturas de archivos al directorio del proyecto.
