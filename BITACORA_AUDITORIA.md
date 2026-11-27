# Bitácora de auditoría - ConectaSegura

## 1. Propósito

Esta bitácora documenta eventos relevantes del desarrollo y la
operación de prueba de ConectaSegura. Su finalidad es facilitar la
trazabilidad entre el código, el pipeline y el modelo generado.

## 2. Registro de cambios

| Fecha y hora | Commit | Cambio | Resultado |
|---|---|---|---|
| 2026-11-27 14:26:01 -0600 | `9da0822` | Se agregó el monitoreo de solicitudes a la API. | El cambio se subió a GitHub y la ejecución #8 del pipeline terminó correctamente. |

## 3. Evidencia de ejecución

- Pipeline: GitHub Actions, ejecución #8.
- Trabajo: **Pruebas y construcción Docker**.
- Resultado observado: ejecución exitosa.
- Actividades: generación del modelo de demostración, pruebas
  automatizadas, construcción de la imagen Docker, comprobación
  temporal de la API y almacenamiento del modelo como artefacto.
- Advertencia: `actions/upload-artifact@v4` mostró un aviso
  relacionado con la transición de Node.js 20 a Node.js 24; no
  impidió completar la ejecución.

## 4. Monitoreo de la API

En una prueba local con Docker se consultó `GET /health`. El registro
mostró el estado HTTP `200` y una duración de `0.90 ms`.

La API registra el método, la ruta reconocida o `/otra-ruta`, el
código de respuesta y la duración. El registro de monitoreo no
incluye el cuerpo de la solicitud.

La duración observada corresponde a una sola solicitud y no debe
interpretarse como una medición general de rendimiento.

## 5. Modelo y artefacto

- El modelo de demostración se entrena con datos sintéticos.
- El pipeline guarda el modelo como artefacto asociado a la ejecución.
- El nombre del artefacto incorpora el identificador del commit.
- La retención configurada es de 14 días; si se requiere conservarlo
  más tiempo, debe descargarse antes de que expire.

## 6. Alcance y limitaciones

Esta es una bitácora manual de trazabilidad básica. No constituye
un sistema automático de auditoría ni garantiza almacenamiento
persistente de registros o alertas.

La prueba de despliegue del pipeline es temporal. El modelo no ha
sido validado con llamadas reales y su uso es académico.

## 7. Prueba local de tiempos de respuesta

Se realizaron 10 solicitudes consecutivas al endpoint GET /health
desde el equipo local hacia un contenedor Docker.

- Respuestas HTTP 200: 10 de 10.
- Tiempo total promedio medido con curl: 3.354 ms.
- Tiempo mínimo: 1.730 ms.
- Tiempo máximo: 12.818 ms.

Los tiempos incluyen el recorrido local de la solicitud y la
respuesta. Esta prueba pequeña no evalúa carga concurrente ni
el rendimiento del endpoint de predicción.

## 8. Despliegue simulado independiente

Se actualizó el pipeline de GitHub Actions para separar las pruebas y la
construcción de la imagen Docker del despliegue simulado.

En la ejecución #11:

- El trabajo de pruebas y construcción finalizó correctamente.
- La imagen Docker se guardó como artefacto y se descargó en un segundo trabajo.
- El segundo trabajo cargó la imagen e inició temporalmente la API.
- La consulta al endpoint `GET /health` devolvió `"status":"ok"`.
- El despliegue simulado se verificó correctamente.
- El contenedor se detuvo al finalizar la verificación.

La ejecución completa duró 1 minuto y 20 segundos y generó dos artefactos:
el modelo y la imagen Docker. Se mostraron advertencias que no impidieron
finalizar el proceso.

Esta prueba se realizó en un entorno temporal de GitHub Actions. No
representa un despliegue permanente ni un entorno de producción.