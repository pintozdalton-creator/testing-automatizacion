# Informe final — TecnoShop · Testing y Automatización de Pruebas Funcionales

**Estudiante:** Dalton Daniel Pinto Zapana · **Institución:** I.E.S.T.P. «Manuel Núñez Butrón», Juliaca
**Programa:** Desarrollo de Sistemas de Información · **Módulo formativo II** · **Periodo:** 2026-II
**Docente:** M.C. Ing. Dayvis Víctor Farfán Gavancho

## 1. Resumen ejecutivo

Se implementó **TecnoShop**, una aplicación web propia de tecnología y servicio técnico (`sut/app.py`), como sistema bajo prueba para cumplir los 17 contenidos de la unidad didáctica sin reutilizar el proyecto de otro estudiante. Sobre ella se construyeron todas las capas de prueba exigidas por el sílabo: diseño de casos (CP-01..CP-08), pruebas unitarias con JUnit 5 y cobertura JaCoCo, integración API con Postman/Newman, diseño Selenium IDE y automatización funcional con Selenium WebDriver 4, TestNG, Page Object Model y H2.

Todos los resultados consignados en este informe y en los documentos de `docs/semanas/` provienen de **ejecuciones reales** registradas por `server.py` en `evidence/`; ningún estado «aprobado» se escribió sin una ejecución verificable.

**Ejecución registrada:** `20261223_002242_fd37` · **Finalizada:** 2026-12-23T00:24:58-05:00 · **Totales:** 66 ejecutados / 66 aprobados / 0 fallidos

| Suite | Herramienta | Total | Aprobados | Fallidos |
|---|---|---:|---:|---:|
| semana2 | Selenium WebDriver 4 + Chrome headless | 8 | 8 | 0 |
| newman | Postman + Newman 6 (JSONPlaceholder + TecnoShop) | 8 | 8 | 0 |
| junit | JUnit 5 + Maven Surefire 3.2.5 + JaCoCo | 16 | 16 | 0 |
| selenium | Selenium 4 + TestNG + H2 (Maven) | 34 | 34 | 0 |


## 2. Aplicación bajo prueba: TecnoShop

| Funcionalidad | Ruta | Uso en las pruebas |
|---|---|---|
| Acceso de usuarios | `/sut/`, `/sut/login` | CP-01, CP-02, CP-03, TestNG DataProvider y H2 |
| Catálogo y ordenamiento | `/sut/productos` | CP-04, CP-05, CP-06, POM y localizadores |
| Carrito y checkout | `/sut/carrito`, `/sut/checkout` | CP-07, CP-08, `CompraTest` |
| Laboratorio de elementos | `/sut/locators` | Localizadores tradicionales, relativos e interacciones |
| Carga dinámica | `/sut/dynamic/1`, `/sut/dynamic/2` | Esperas y excepciones |
| Formulario de servicio | `/sut/servicio` | Validación de formularios |
| API REST | `/sut/api/productos`, `/sut/api/pedidos` | Colección Postman/Newman |

Credenciales de prueba: `standard_user / secret_sauce` (válido), `locked_out_user / secret_sauce` (bloqueado).

## 3. Estrategia y niveles de prueba

| Nivel | Tecnología | Artefacto | Alcance verificado |
|---|---|---|---|
| Unitarias | JUnit 5 + Maven + JaCoCo | `unitarias/` | `Calificador` (camino básico V(G)=5 y límites) e integridad de `casos.json` · Cobertura: 87.5 % de líneas (7/8) |
| Integración / API | Postman + Newman 6 | `postman/API-Posts.postman_collection.json` | 8 peticiones encadenadas (JSONPlaceholder + API de TecnoShop) |
| Diseño funcional | Selenium IDE 3.0 | `selenium-ide/login-carrito.side` | Login y agregado de Laptop Pro 14 (requiere extensión para ejecución interactiva) |
| Funcionales E2E | Selenium WebDriver 4 + Chrome headless | `runners/run_semana2.py` | CP-01..CP-08 con captura por caso |
| E2E + POM / TestNG / H2 | Selenium 4 + TestNG + H2 | `selenium/` | Localizadores, interacciones, relativos, esperas, excepciones, POM, ciclo de vida, DataProvider, H2 y compra final |

## 4. Mapa completo de las 17 semanas

| Sem. | Tema | Indicador | Instrumento | Documento |
|---:|---|---|---|---|
| 1 | Socialización del sílabo y acta | Socialización del sílabo | Acta de socialización | `docs/semanas/semana-01.md` |
| 2 | Fundamentos de QA/QC y diseño de casos de prueba | C5.IL1 | Lista de cotejo | `docs/semanas/semana-02.md` |
| 3 | Método del camino básico y cobertura de código | C5.IL1 | Rúbrica | `docs/semanas/semana-03.md` |
| 4 | Pruebas unitarias con JUnit 5 | C5.IL1 | Rúbrica | `docs/semanas/semana-04.md` |
| 5 | Diseño de pruebas de integración con Postman | C5.IL1 | Rúbrica | `docs/semanas/semana-05.md` |
| 6 | Automatización de pruebas de integración con Newman | C5.IL1 | Rúbrica | `docs/semanas/semana-06.md` |
| 7 | Pruebas funcionales con Selenium IDE y GitHub | C5.IL2 | Rúbrica | `docs/semanas/semana-07.md` |
| 8 | Selenium WebDriver: entorno y primer script | C5.IL2 | Lista de cotejo | `docs/semanas/semana-08.md` |
| 9 | Localizadores tradicionales en Selenium | C5.IL2 | Rúbrica | `docs/semanas/semana-09.md` |
| 10 | Interacción con elementos del DOM | C5.IL2 | Rúbrica | `docs/semanas/semana-10.md` |
| 11 | Localizadores relativos y selectores avanzados | C5.IL2 | Rúbrica | `docs/semanas/semana-11.md` |
| 12 | Sincronización y esperas en Selenium WebDriver | C5.IL2 | Rúbrica | `docs/semanas/semana-12.md` |
| 13 | Manejo de excepciones en Selenium WebDriver | C5.IL2 | Rúbrica | `docs/semanas/semana-13.md` |
| 14 | Page Object Model (POM) | C5.IL3 | Rúbrica | `docs/semanas/semana-14.md` |
| 15 | Ciclo de vida y manejo de datos con TestNG | C5.IL3 | Rúbrica | `docs/semanas/semana-15.md` |
| 16 | Aislamiento de datos y pruebas con base de datos H2 | C5.IL3 | Rúbrica | `docs/semanas/semana-16.md` |
| 17 | Proyecto final: automatización integral de TecnoShop | C5.IL3 | Proyecto final | `docs/semanas/semana-17.md` |

## 5. Camino básico y complejidad ciclomática (Semana 3)

### Grafo de flujo de `Calificador.clasificar(int nota)`

```text
Nodos: 1 nota<0 | 2 nota>20 | 3 throw | 4 nota>=13 | 5 nota>=18
       6 Excelente | 7 Aprobado | 8 Desaprobado | 9 fin
Aristas: 1→3, 1→2, 2→3, 2→4, 4→5, 4→8, 5→6, 5→7, 3→9, 6→9, 7→9, 8→9
E = 12, N = 9  ⇒  V(G) = E − N + 2 = 12 − 9 + 2 = 5 (4 decisiones + 1)
```

| Camino | Ruta | Entrada | Resultado esperado |
|---|---|---|---|
| C1 | 1-3-9 | -1 | `IllegalArgumentException` |
| C2 | 1-2-3-9 | 21 | `IllegalArgumentException` |
| C3 | 1-2-4-5-6-9 | 19 | `Excelente` |
| C4 | 1-2-4-5-7-9 | 15 | `Aprobado` |
| C5 | 1-2-4-8-9 | 10 | `Desaprobado` |


## 6. Seguridad y buenas prácticas del panel

- El servidor escucha por defecto únicamente en `127.0.0.1:8765`. Para exponerlo fuera de localhost exige `TESTING_DASHBOARD_TOKEN` (mínimo 12 caracteres) o `--generate-token`.
- `POST /api/run` solo acepta nombres de suite de una lista blanca (`semana2`, `newman`, `junit`, `selenium`, `all`) y `case_ids` con formato `^CP-0[1-8]$`.
- Los ejecutores se invocan con `shell=False` y lista fija de argumentos; no se ejecutan comandos arbitrarios recibidos desde el navegador.
- Las rutas de evidencias se resolverán dentro del directorio del proyecto y se rechazan intentos de path traversal (HTTP 403/404).

## 7. Comandos de reproducción

```text
python server.py --port 8765
# En el panel http://127.0.0.1:8765 → "Ejecutar todas las suites" (POST /api/run {"suite":"all"})
python semana-02-casos-de-prueba/generar_documentacion.py
python docs/generar_semanas.py
python runners/run_semana2.py --run-dir evidence/runs/<id>
python runners/run_newman.py --run-dir evidence/runs/<id>
python runners/run_junit.py --run-dir evidence/runs/<id>
python runners/run_selenium_maven.py --run-dir evidence/runs/<id>
```

## 8. Conclusión

El proyecto cumple la totalidad de los contenidos programados para las semanas 1 a 17 sobre una aplicación propia, con documentación por semana, scripts ejecutables, reportes HTML/XML y capturas generadas por ejecuciones reales. La matriz de casos, los reportes de JUnit/JaCoCo, Newman y Selenium/TestNG y el historial del panel permiten verificar cada resultado de forma independiente.
