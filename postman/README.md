# API-Posts.postman_collection.json ? gu?a de uso (Semanas 5 y 6)

Colecci?n de integraci?n real (Newman): 5 peticiones encadenadas a la API p?blica **JSONPlaceholder** + 3 peticiones a la API local de **TecnoShop** (`/sut/api`).

## Requisitos
- Node.js + npm.
- Newman: `npm install -g newman` (o `npm install` en la ra?z y usar `npx newman`).

## Ejecutar

Levantar primero el SUT (para las 3 peticiones de TecnoShop):

```powershell
python server.py --port 8765
```

Ejecutar la colecci?n (desde la ra?z del repo):

```powershell
npx newman run postman/API-Posts.postman_collection.json -r cli,html --reporter-html-export postman/reporte-api.html
```

O v?a el script:

```powershell
npm run test:api
```

El runner del panel tambi?n la ejecuta y genera evidencia real en `evidence/runs/<id>/reporte-api.html` (ver `evidence/latest.json`).

## Notas
- Variable `baseUrl`: `https://jsonplaceholder.typicode.com` (p?blica, sin credenciales).
- Variable `sutApi`: `http://127.0.0.1:8765/sut/api` (TecnoShop local).
- Las aserciones validan c?digo HTTP, contrato de respuesta y tiempo (< 2500 ms); los ids se encadenan entre peticiones.
