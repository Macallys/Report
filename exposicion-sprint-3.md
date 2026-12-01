# Exposición Sprint 3 — SafePlant (guion para PPT)

Material de trabajo para un video de 12 minutos, 5 integrantes. No forma parte del informe: `scripts/build-informe.py` no incluye este archivo.

**Cómo leerlo.** “Done” significa que la tabla de `docs/informe.md` § 6.2.3 lo marca Done. “Verificado” significa que el archivo o el commit está en un clone local. Si solo está la fila del backlog, el estado es una afirmación del documento.

---

## Criterio usado

| Fuente | Qué aporta |
|---|---|
| `docs/informe.md` § 6.2.3, commits `0757a32` y `7a4bdbe` (2026-11-29) | Texto que el equipo llama Sprint 3 |
| `docs/sprints/sprint-03.md` | Sigue siendo la plantilla, con `[completar]` |
| `docs/06-capitulo-vi-product-implementation.md` línea 1031 | Sigue diciendo que el Sprint 3 es una plantilla |
| `git tag`, `git branch`, árbol del repo | Sin tags, sin `CHANGELOG`, sin rama de sprint. Ramas por capítulo (`feature/chapter-0N`) |
| Issues, PRs y milestones de GitHub | No consultados: `gh` no está instalado en esta máquina |
| Clones hermanos en `d:\UPChexk\2026-II\IoT\tf\` | `safeplant-web-backend` hasta `3721503` (2026-11-14) y `safeplant-web-client` en `668dacd` (2026-11-12). No hay clones locales de `App-Movil`, `landing-page` ni `embedded-application` |

**Ventana asumida.** El informe fija el planning el 20-11-2026 y mide commits desde el 14-11-2026, fecha que llama cierre del Sprint 2. En `Report`, el contenido del Sprint 3 entra el 29-11-2026. Los commits de producto citados en § 6.2.3.4 son, en su mayoría, del 14-11-2026.

---

## 1. Qué entra en el Sprint 3

Hecho en git de `Report`:

- `0757a32` (2026-11-29, yigabriel) reescribe `docs/informe.md` (+994 / −246) e inserta § 6.2.3.
- `7a4bdbe` (2026-11-29, mensaje `docs: Sprint 3`) añade cuatro PNG de colaboración y vuelve a tocar `informe.md`.

No hay tag, milestone ni mensaje de commit de producto que diga “sprint 3”. El único mensaje explícito es `7a4bdbe`.

Cifras que el informe afirma y que no se recalcularon fuera de `Report`: velocidad 138, planning el 20-11-2026 a las 22:00 por Discord, preparado por Sanchez Gonzales, Gabriel, cinco asistentes (`docs/informe.md`, alrededor de las líneas 8976–9020). El Sprint 2 declara 43 puntos (línea 8070). La tabla del backlog tiene horas por tarea, no puntos por historia, así que 138 no se puede reconstruir desde las filas.

Líderes que el informe asigna (§ 6.2.3.2):

| Integrante | GitHub | Lidera |
|---|---|---|
| Solano Armas, Angelo Héctor | Angelo5214 | Móvil y despliegue |
| Gordillo Ramos, Santiago Alonso | SantiIHC | Informe |
| Baldeon Vivar, Santiago Armando | Santibal11 | IoT |
| Iglesias Pérez, Sergio Sebastián | ghostrider101218 | Backend y despliegue |
| Sanchez Gonzales, Gabriel | yigabriel | Web e IoT |

### Historias

Todas las filas de § 6.2.3.3 están en **Done** dentro del documento. La tabla de trazabilidad (§ 6.2.3.4, líneas 9810–9824) solo enlaza commits para una parte.

| Id | Título (informe) | Estado en el documento | Evidencia que sí está |
|---|---|---|---|
| US06 | Acceso a la app móvil desde la landing | Done | Commits citados `c933279`, `8157890` (landing, 2026-11-14). Clone local de `landing-page`: no está |
| US09 | Acceso a la app web desde la landing | Done | Mismos commits. Destino escrito: `https://safeplant-web-client.vercel.app/signIn` |
| US03 | Sección del equipo en la landing | Done | Solo la fila del backlog |
| US04 | Formulario de contacto | Done | Solo la fila |
| US15, US16 | CO₂ y ruido en tiempo real (Flutter, cada 5 s, gráfico 30 min) | Done | Solo la fila. El intervalo de 5 s sí existe en planta: `PlantEdgeTiming.Interval` |
| US17 | Presencia en la última telemetría | Done | Código local: `ReadingService` lee presencia. Commit de monitoreo citado en la tabla de endpoints: `12e9f14` (2026-11-11, Sprint 2) |
| US19 | Estado Normal / Precaución 80 % / Crítico | Done | El código de severidad no usa 80 %. Ver § 2 |
| US24 | Alerta solo si hay presencia y exceso de CO₂ | Done | Solo la fila. `ExposurePolicy` no mira presencia |
| US25 | Severidad baja / media / alta con presencia y % de exceso | Done | Código: `None`, `Medium`, `High`, sin “baja” y sin presencia |
| US29 | Extractor automático, apagado al 90 % | Done | Trazado a `266ab76` (firmware, 2026-11-29). En backend, el extractor es umbral directo, sin histéresis del 90 % |
| US30 | Sirena si hay exceso y personal | Done | Trazado a `266ab76`. En `ActuatorPolicy`, la sirena depende solo del ruido |
| US31 | Mamparas | Done | T82 y T83 del mismo backlog se contradicen entre sí. El código despliega la barrera cuando la presencia es `Cleared` |
| US32 | Override remoto y refresco en Flutter | Done | Override existe desde Sprint 2 (`5856652`, `b17cf98`). La prueba de APK no tiene captura nueva |
| US34 | Alarma física de evacuación | Done | Trazado a `266ab76`. Contenido del `.ino`: no está en este workspace |
| US35, US36 | Confirmación de configuración y compatibilidad de navegadores / Android 11–15 | Done | Solo la fila |
| TS02 | Usuario MQTT por dispositivo y TLS 8883 | Done | `docker/mosquitto.conf` local: `listener 1883` y `allow_anonymous true` |
| TS04, TS15, TS16 | Cola, backoff 1-2-4 s y circuit breaker | Done | Hay cola en `OutboundQueueWorker`. El reintento visible es un ciclo fijo de 5 s (`PlantEdgeTiming`). No hay breaker ni backoff exponencial en el clone |
| TS05 | OTA con SHA-256 | Done | Solo la fila. Búsqueda en el backend local: sin firmware ni SHA-256 de OTA |
| TS10 | Override 202 si la planta acepta, 503 si no | Done | El código devuelve 204 al cliente y 503 si la planta no contesta con 204. La tabla de endpoints (línea 10007) sigue describiendo el defecto de 503 ante un 204 |
| TS11, TS12, TS13 | Esquema, idempotencia, rate limit 429 | Done | Solo la fila. `bc-03-device-edge-management.md` sigue hablando de idempotencia como hecho pendiente de diseño |
| TS14 | `/health` | Done | No hay `MapHealthChecks` en el clone local |
| TS17 | Sync de umbrales cada minuto | Done | Existe `PlantSheetPullWorker`, con el mismo periodo de 5 s, no de 60 s. Commits citados: `3721503`, `266ab76` |
| TS18 | Auditoría y consulta por Plant Manager | Done | Solo la fila |
| TS19 | `@PING` / `@PONG` y dispositivo caído a los 90 s | Done | T116 trazado a `266ab76`. En backend hay migración `DeviceLastSeen` (`20261112222501`, 2026-11-12) |
| TS22 | `POST /internal/v1/telemetry/batch` de hasta 500 | Done | El endpoint local es `POST /internal/v1/telemetry`, de a una lectura |
| TS24 | SignalR + fallback en Flutter | Done | Sin referencias a SignalR en el backend local |
| TS26 | p95 menor a 2 s en 200 eventos | Done | Es el criterio de aceptación del sprint (línea 9011) y una historia del Cap. III. No hay cifra medida en el repo |
| TS27 | Availability test de Azure cada 5 min y degradación en UI | Done | Solo la fila. El portal de Azure del Sprint 2 sí está capturado |
| T126 | Merge de `diseno/ui-movil` | Done | Solo la fila. El Sprint 2 ya nombra esa rama |
| T127 | APK `v0.2.0` | Done | § 6.2.3.6 y § 6.2.3.8 publican **v0.1.0** y el commit `10b9f6a` (2026-11-14) |
| T128, T129 | Informe, conclusiones, anexos | Done | T128 sí: `0757a32` y `7a4bdbe`. Conclusiones (línea 10415) siguen citando las pruebas del Sprint 2 |

La sección de pruebas del Sprint 3 (§ 6.2.3.5, líneas 9831–9849) sigue en `[completar]`. El tablero apunta a `https://trello.com/...`.

---

## 2. Qué se construyó, por capa

El código de producto no vive en `Report`. Lo de abajo es el clone local, cuyos commits llegan al 14-11-2026, más lo que el informe atribuye al 29-11-2026 sin que el archivo esté en este workspace.

### Firmware / dispositivos

**Afirmado en el informe.** Nuevo repo `Macallys/embedded-application`, commit `266ab76` (2026-11-29, `feat: add embedded app run`): firmware ESP32, puente USB ⇄ MQTT, `iniciar.ps1`, `SafePlant_real.ino`, extractor, sirena a 1 kHz, servo 0°/90°, `@CMD`, `@THR`, `@PING`/`@PONG`, OTA. Simulador: `https://wokwi.com/projects/477285427305212929`. Video: `https://www.youtube.com/watch?v=FqdvoVivrnM`.

**Verificado aquí.** Ese repo no está clonado. Las fotos del artefacto que usa § 6.2.3.6 son las del Sprint 2 (`execution_sprint2_iot_artifact_*.jpg`).

### Backend / API

Stack comprobado en el clone: ASP.NET Core, cuatro módulos (`IAM`, `PlantMonitoring`, `SafetyActuation`, `DeviceEdgeManagement`), hosts `Cloud.Api` y `Plant.Host`, MQTT con MQTTnet, HTTP interno con cabecera `X-Plant-Key`, JWT en `/api/v1`.

La política que decide los actuadores está en el dominio y la ejecuta `ExposureLoopWorker` cada 5 s.

`safeplant-web-backend/src/Modules/SafetyActuation/SafetyActuation.Domain/Services/ActuatorPolicy.cs`

```csharp
public static IReadOnlyList<Target> Targets(
    bool co2Known, bool co2High,
    bool noiseKnown, bool noiseHigh,
    string? presence)
{
    var targets = new List<Target>();
    if (co2Known)
        targets.Add(new Target(Extractor, co2High ? On : Off));
    if (noiseKnown)
        targets.Add(new Target(Siren, noiseHigh ? On : Off));
    if (presence is Detected or Cleared)
        targets.Add(new Target(Barrier, presence == Cleared ? Deployed : Retracted));
    return targets;
}
```

Severidad real (`ExposurePolicy.cs`): `High` si CO₂ y ruido superan umbral a la vez, `Medium` si solo uno, `None` si ninguno. `Highlighted` solo en `High`.

Publicación MQTT, QoS 1, sin usuario en el cliente (`MqttActuatorPublisher.cs`):

```csharp
var message = new MqttApplicationMessageBuilder()
    .WithTopic($"safeplant/v1/actuators/{type}")
    .WithPayload(Encoding.UTF8.GetBytes(payload))
    .WithQualityOfServiceLevel(MqttQualityOfServiceLevel.AtLeastOnce)
    .Build();
```

Override. Si la planta responde 204, el enlace no lanza error. Cualquier otro status, o un fallo de red, es `edge_unreachable` / 503. El endpoint público responde `Results.NoContent()` (204), no 202.

`HttpPlantOverrideLink.cs`

```csharp
using var response = await http.SendAsync(request, cancellationToken);
if (response.StatusCode == HttpStatusCode.NoContent)
{
    return;
}
throw new AppException("edge_unreachable", 503);
```

Endpoints que la tabla de § 6.2.3.7 lista y que existen como `Map*` en el clone (los commits de esa tabla son del 11 y 12 de noviembre):

- Áreas, umbrales, setup, telemetría, dashboard, historial: `PlantMonitoringEndpointExtensions.cs`
- Estado operativo, alertas, exposiciones, acciones, override: `SafetyActuationEndpointExtensions.cs`
- Dispositivos, ingest, plant-sheet: `DeviceEdgeEndpointExtensions.cs`, `TelemetryIngestEndpointExtensions.cs`, `PlantSheetEndpointExtensions.cs`
- Safety sync y override de planta: `SafetySyncEndpointExtensions.cs`, `PlantHostEndpointExtensions.cs`
- Login, recovery, reset, logout, usuarios: `IamEndpointExtensions.cs`

Son 22 rutas en esos archivos. La tabla del informe enumera 20 y omite login, recovery, reset, logout y alta de usuarios, que ya estaban en el Sprint 1.

Workers de planta: `MqttTelemetryWorker`, `ExposureLoopWorker`, `OutboundQueueWorker`, `PlantSheetPullWorker`. Cola local en SQLite (`SqlitePlantLocalStore`, `PlantLocalDbContext`).

### Base de datos

- Nube: TimescaleDB sobre PostgreSQL 17, imagen `timescale/timescaledb:2.22.1-pg17`. Hypertables de lecturas, incluida `presence_changes` (`TimescaleSchema.cs`).
- Planta: SQLite en `/data/plant.db`.
- Migración de última vez visto: `20261112222501_DeviceLastSeen`.

### Frontend / app

**Web, verificado en el clone.** Angular. `environment.ts` todavía tiene `apiBaseUrl: 'https://api.safeplant.io'`. `environment.development.ts` lo deja vacío. No hay `vercel.json` en este clone. El informe dice que los commits `026178a` y `993cac1` (2026-11-14, rama `main`) agregan ese rewrite hacia Azure. Esos commits no están en el clone local (HEAD `668dacd`, 2026-11-12).

**Móvil.** No hay clone. El informe repite el APK `SafePlant Mobile v0.1.0`, workflow `build-apk.yml`, Flutter 3.47.5, Java 17, artefacto de 51.1 MB, y las 296 pruebas del Sprint 2. T127 pide `v0.2.0`.

**Landing.** No hay clone. El informe dice que `c933279` y `8157890` cambian el destino del APK y de la web. URL: `https://macallys.github.io/landing-page/`.

### Infraestructura

`compose.yaml` levanta cuatro servicios. Mosquitto escucha 1883 anónimo. Cloud.Api en HTTP 8080. El TLS 8883 y el HSTS de TS02 no están en este archivo.

`safeplant-web-backend/compose.yaml`

```yaml
mosquitto:
  image: eclipse-mosquitto:2
  ports:
    - "1883:1883"
```

`safeplant-web-backend/docker/mosquitto.conf`

```conf
listener 1883 0.0.0.0
allow_anonymous true
```

Despliegue que el informe repite, con capturas del Sprint 2: Azure App Service `wa-safeplant-cloudbackend-prod`, plan `asp-safeplant-lab-eus` (Linux, East US, B1); web en Vercel; landing en GitHub Pages; APK en GitHub Releases.

### CI/CD

En `Report` no hay workflows de producto. Lo descrito en § 6.2.3.8 es el pipeline del Sprint 2: push a `main` despliega Cloud.Api; `build-apk.yml` corre `flutter test` y publica el APK. La captura citada es `deploy-sprint2-mobile-actions-success.png` (Success, 6 min 17 s, commit `10b9f6a`).

### Protocolos que sí se ven en código

MQTT vía MQTTnet, tópico `safeplant/v1/actuators/{type}`, QoS at least once, puerto 1883. HTTP JSON entre Cloud.Api y Plant.Host. JWT en el canal de personas. `X-Plant-Key` en `/internal/v1`. SignalR, WebSocket de alertas y TLS del broker quedan solo en el texto del backlog.

---

## 3. Material visual

### Diagramas

Arquitectura de runtime, a partir de `compose.yaml` y los dos hosts:

```mermaid
flowchart LR
  subgraph campo [Campo]
    ESP32[ESP32 sensores y actuadores]
  end
  subgraph planta [Docker en planta]
    MQ[Eclipse Mosquitto :1883]
    PH[Plant.Host]
    SQL[(SQLite plant.db)]
  end
  subgraph nube [Nube]
    API[Cloud.Api]
    TS[(TimescaleDB)]
  end
  WEB[Angular Encargado]
  APP[Flutter Supervisor]

  ESP32 -->|MQTT telemetría| MQ
  MQ --> PH
  PH --> SQL
  PH -->|POST /internal/v1/telemetry| API
  PH -->|PUT /internal/v1/safety| API
  API -->|GET /internal/v1/plant-sheet| PH
  API -->|POST /internal/v1/overrides| PH
  PH -->|MQTT safeplant/v1/actuators| MQ
  MQ --> ESP32
  API --> TS
  WEB -->|JWT /api/v1| API
  APP -->|JWT /api/v1| API
```

Decisión local, cada 5 s, según `ExposureLoopWorker` y `ActuatorPolicy`:

```mermaid
sequenceDiagram
  participant N as ESP32
  participant M as Mosquitto
  participant P as Plant.Host
  participant C as Cloud.Api
  N->>M: lectura CO2 ruido presencia
  M->>P: MqttTelemetryWorker
  P->>P: guarda en SQLite
  loop cada 5 s
    P->>P: ExposurePolicy y ActuatorPolicy
    P->>M: safeplant/v1/actuators/Extractor|Siren|Barrier
  end
  P->>C: cola outbound cuando la nube responde
```

Modelo mínimo que sostiene esas reglas:

```mermaid
classDiagram
  class IndustrialArea {
    id
    co2LimitPpm
    noiseLimitDb
  }
  class ExposurePolicy {
    Severity() None|Medium|High
  }
  class ActuatorPolicy {
    Extractor On|Off
    Siren On|Off
    Barrier Deployed|Retracted
  }
  IndustrialArea --> ExposurePolicy
  IndustrialArea --> ActuatorPolicy
```

Caso de uso que el código sí recorre:

```mermaid
flowchart TD
  A[Lectura de CO2 sobre el umbral] --> B[Extractor On]
  C[Ruido sobre el umbral] --> D[Siren On]
  E[Presencia Cleared] --> F[Barrier Deployed]
  G[Presencia Detected] --> H[Barrier Retracted]
  I[Supervisor móvil] -->|POST override| J[Cloud.Api]
  J -->|204 de la planta| K[MQTT al actuador]
  J -->|otro status o red| L[503 edge_unreachable]
```

### Qué grabar, y en qué orden

1. Landing `https://macallys.github.io/landing-page/`: navbar, clic en App web y en App móvil. Comprobar en vivo si el APK es `v0.1.0` o si ya existe `v0.2.0`.
2. Sign-in en `https://safeplant-web-client.vercel.app/signIn` y el panel. Las capturas del informe son `execution_sprint2_web_*.png`.
3. Swagger desplegado: `https://wa-safeplant-cloudbackend-prod.azurewebsites.net/swagger/index.html`. Mostrar un GET de telemetría y el POST de override. Decir en voz alta el código real: 204 si la planta acepta, 503 si no.
4. Terminal: `docker compose up` y el log de `plant-host` publicando en `safeplant/v1/actuators/...`.
5. Fragmento de `ActuatorPolicy.Targets` en el IDE, 20 segundos.
6. Fotos que sí existen: `assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_overview.jpg` y el video de YouTube. Si el firmware `266ab76` se puede abrir, grabar el `.ino` del extractor y el `@PING`.
7. App móvil solo si el APK instalado muestra el flujo. Las JPEG del informe también son del Sprint 2.
8. Cerrar con la diapositiva de huecos (pruebas del Sprint 3 vacías, historias sin commit).

Imágenes que el Sprint 3 cita y que no están en `assets/06-capitulo-vi/sprints/`: `sprint-3-trello.png`, `sprint-3-development.png`, `testing_sprint3_backend.png`, `testing_sprint3_frontend.png`, `testing_sprint3_mobile.png`, `sprint-3-execution.png`, `sprint-3-services-docs.png`, `sprint-3-deployment.png`, `teamcollab-sprint3.png`. Sí están los cuatro `teamcollab-sprint3-*.png` (app, web, backend, landing).

### Fragmento del ciclo de 5 s

`PlantEdgeTiming.cs` — el backlog lo presenta como backoff exponencial; el código espera 5 segundos fijos.

```csharp
internal static class PlantEdgeTiming
{
    public static readonly TimeSpan Interval = TimeSpan.FromSeconds(5);
}
```

### Severidad, por si preguntan por US25

`ExposurePolicy.cs`

```csharp
public static string Severity(int? ppm, int? co2LimitPpm, int? decibels, int? noiseLimitDb)
{
    var co2High = ppm is not null && co2LimitPpm is not null && ppm.Value >= co2LimitPpm.Value;
    var noiseHigh = decibels is not null && noiseLimitDb is not null && decibels.Value >= noiseLimitDb.Value;
    if (co2High && noiseHigh) return High;
    if (co2High || noiseHigh) return Medium;
    return None;
}
```

### Rewrite que el informe atribuye a Vercel

Texto de `docs/informe.md`, líneas 10089–10102. En el clone local ese archivo no está.

```json
{
  "rewrites": [
    {
      "source": "/api/v1/:path*",
      "destination": "https://wa-safeplant-cloudbackend-prod.azurewebsites.net/api/v1/:path*"
    },
    {
      "source": "/((?!api/|.*\\.).*)",
      "destination": "/index.html"
    }
  ]
}
```

---

## 4. Resultados y calidad

### Pruebas

| Suite | Dónde está documentada | Cómo se corre | Qué cubre | Relación con el Sprint 3 |
|---|---|---|---|---|
| Backend | § 6.2.2.5, línea 8534 | `dotnet test tests/SafePlant.UnitTests` | 44 passed, 0 failed, 0 skipped, 290 ms. Dominio y aplicación con Moq y FluentAssertions | El Sprint 3 reusa el commit `6f3b5f1` (`feacture: test`, 2026-11-14). § 6.2.3.5 está vacía. No hay test de “orden aceptada devuelve 202” como pide T99 |
| Angular | Misma sección del Sprint 2 y conclusión línea 10415 | `ng test` | 64 casos, cifra del informe | Sin corrida nueva del Sprint 3 |
| Flutter | § 6.2.2.5, línea 8642 | `flutter test` | 66 archivos, 296 casos (230 unitarios, 66 de widget) | Cifra del Sprint 2. El repo móvil no está en este workspace |
| E2E | — | — | No hay `.feature` Gherkin; el propio Sprint 2 lo dice | Sigue así |
| p95, 200 eventos, corte de red sin duplicados | Criterio del sprint y T95, T105, T123 | — | Sin resultado numérico en el repo | No citable |

`OverrideServiceTests` comprueba envío del comando, `invalid_action` 400, área inexistente 404 y rol `PlantManager` rechazado con 403. Archivo: `tests/SafePlant.UnitTests/Application/OverrideServiceTests.cs`.

### Cifras que sí se pueden decir

Solo estas están escritas en el repo. Ninguna es una medición nueva del Sprint 3, salvo los conteos de commits y de puntos que el informe declara.

- Sprint 3: 138 puntos declarados. Sprint 2: 43. Planning: 20-11-2026.
- Colaboración desde el 14-11-2026, tabla del informe (líneas 10160–10167), no recontada aquí: Report 24, landing 2, web 2, backend 3, móvil 1, embedded 1, total 33. Solano 18, Gordillo 6, Iglesias 4, Sanchez 3, Baldeon 2.
- Backend Sprint 2: 44 pruebas, 290 ms. Móvil: 296. Angular: 64.
- APK documentado: v0.1.0, 51.1 MB, workflow 6 min 17 s.
- Compose: 4 servicios. Mosquitto 1883. Cloud.Api 8080. Ciclo de planta: 5 s.
- Rutas `Map*` vistas en código: 22. Tabla OpenAPI del informe: 20 de negocio, más las de identidad del Sprint 1.
- Sensores y actuadores del relato: CO₂, ruido, PIR, extractor, sirena, mampara. Un nodo ESP32 de laboratorio.

### Deuda que el propio material deja abierta

- `docs/sprints/sprint-03.md` no es la fuente del texto: el texto largo está solo en `docs/informe.md`. El capítulo VI todavía apunta a la plantilla.
- § 6.2.3.5 sin conteos. URL de Trello sin definir. Nueve imágenes del Sprint 3 ausentes.
- T127 dice APK v0.2.0. El despliegue publicado en el mismo capítulo es v0.1.0.
- TS10 marcado Done y, en la misma sección, el defecto del 503 sigue escrito. El código local responde 204, no 202.
- T82 y T83 describen la mampara de formas distintas. El código sigue la presencia, no el exceso de ruido.
- US19 (precaución al 80 %), US25 (severidad baja y presencia), US29 (apagado al 90 %), TS02 (TLS y ACL), TS05 (OTA), TS13 (429), TS14 (`/health`), TS15 (backoff), TS16 (circuit breaker), TS22 (batch de 500) y TS24 (SignalR) no tienen respaldo en el backend local.
- `docs/bounded-contexts/bc-03-device-edge-management.md` sigue listando la idempotencia de ingest como pendiente.
- Mosquitto anónimo en 1883.
- Conclusiones (línea 10415) cierran con las pruebas del Sprint 2.
- Entrevistas de § 6.3: el texto las llama guiones de simulación y pide contrastarlas con usuarios reales. Los seis enlaces de YouTube son el mismo video.

---

## 5. Guion de 12 minutos

Cinco bloques, uno por persona, según el liderazgo de § 6.2.3.2. Cada quien muestra lo que puede abrir, y dice “el informe lo marca Done” cuando no hay commit ni pantalla.

Gordillo y Solano llevan producto (4:30). Iglesias, Sanchez y Baldeon llevan la parte técnica (7:30). Sanchez hace de puente: el informe lo pone en web y en firmware.

### Bloque 1 — Gordillo — 2:00 — producto

| Slide | Título | Ideas | Visual | Tipo |
|---|---|---|---|---|
| 1 | SafePlant ya recorre el camino del sensor a la pantalla | Planta, nube, web del encargado, móvil del supervisor. El Sprint 3 busca cerrar ese recorrido y los accesos públicos | Diagrama de arquitectura | Producto |
| 2 | El Sprint 3 se planificó el 20 de noviembre para operar la planta completa | Meta: exposición simulada, actuador, alerta en el móvil, y override cuando la planta acepta. 138 puntos declarados frente a 43 del Sprint 2. Cinco frentes con líder | Tabla corta de líderes | Producto |

### Bloque 2 — Iglesias — 3:00 — técnico

| Slide | Título | Ideas | Visual | Tipo |
|---|---|---|---|---|
| 3 | La decisión de actuar ocurre en la planta, cada 5 segundos | `Plant.Host` lee SQLite, aplica `ExposurePolicy` y `ActuatorPolicy`, publica MQTT. La nube recibe después, por la cola | Diagrama de secuencia y `PlantEdgeTiming` | Técnico |
| 4 | Extractor, sirena y mampara salen de tres reglas distintas | CO₂ manda el extractor. El ruido manda la sirena. La presencia manda la barrera: `Cleared` la despliega, `Detected` la retrae | `ActuatorPolicy.Targets` | Técnico |
| 5 | El override remoto responde 204 si la planta acepta y 503 si no alcanza el borde | Solo el supervisor móvil. `X-Plant-Key` hacia `POST /internal/v1/overrides`. El 202 del backlog no es lo que devuelve el código | `HttpPlantOverrideLink` y Swagger en vivo | Técnico |

### Bloque 3 — Sanchez — 2:30 — técnico y producto

| Slide | Título | Ideas | Visual | Tipo |
|---|---|---|---|---|
| 6 | El nodo de laboratorio es un ESP32 con gas, ruido, PIR, relé, buzzer y servo | El firmware quedó versionado el 29-11-2026 en `embedded-application` (`266ab76`). El puente USB habla con Mosquitto | Foto `execution_sprint2_iot_artifact_overview.jpg` y URL del repo. Si el `.ino` abre, 10 s de `@THR` / extractor | Técnico |
| 7 | La landing ya no apunta a un dominio que no resolvía | App móvil hacia la release del APK. App web hacia el sign-in en Vercel. Confirmar en la grabación qué versión del APK descarga | Grabación de `macallys.github.io/landing-page` | Producto |

### Bloque 4 — Solano — 2:30 — producto

| Slide | Título | Ideas | Visual | Tipo |
|---|---|---|---|---|
| 8 | El supervisor ve área, telemetría, alerta y override desde el APK | Flujo: login, panel, detalle, alerta, override. Esas pantallas están capturadas en el Sprint 2 y el APK documentado es v0.1.0 | 4 JPEG móviles del Sprint 2, o el teléfono si el APK está instalado | Producto |
| 9 | El encargado consulta la misma API desde la web en Vercel | Dashboard, alertas e historial, usuarios. La API de producción es `wa-safeplant-cloudbackend-prod` | `execution_sprint2_web_dashboard.png` o la web en vivo | Producto |

### Bloque 5 — Baldeon — 2:00 — técnico, cierre

| Slide | Título | Ideas | Visual | Tipo |
|---|---|---|---|---|
| 10 | Las suites que podemos citar son las del Sprint 2 | Backend 44 en 290 ms con `dotnet test`. Angular 64. Flutter 296. El apartado 6.2.3.5 del Sprint 3 sigue vacío. El p95 de 2 s es un criterio, no una medición | Tabla de tres números | Técnico |
| 11 | El cierre del sprint deja tres cosas demostrables y una lista abierta | Demostrable: política local, override 204/503, accesos de la landing y el repo del firmware. Abierto: OTA, SignalR, TLS del broker, batch, rate limit, APK v0.2.0, tablero de Trello | Una columna “en código” y otra “solo en el backlog” | Técnico |
| 12 | SafePlant actúa en la planta y sincroniza cuando la nube responde | Una frase de cierre, sin prometer el p95 ni el APK v0.2.0 | El diagrama de la diapositiva 1 | Producto |

---

## Preguntas abiertas

1. ¿El commit `266ab76` de `embedded-application` contiene extractor, sirena, servo, `@PING` y OTA, o solo el esqueleto del mensaje `feat: add embedded app run`? El repo no está en este workspace.
2. ¿`026178a` / `993cac1` están en `main` de `safeplant-web-client`? El clone local es anterior y no tiene `vercel.json`.
3. ¿La release vigente del APK es `v0.1.0` o `v0.2.0`? El informe dice las dos.
4. ¿Quién ejecutó las 200 exposiciones del p95 y dónde está el número?
5. ¿Las historias de SignalR, OTA, rate limit, `/health`, batch y circuit breaker están en otra rama que no fue clonada?
6. URL real del tablero de Trello y capturas propias del Sprint 3.
7. Los 33 commits y los 138 puntos: hace falta el `git shortlog` por repo y la tabla de puntos por historia.
8. Issues y pull requests de la organización: `gh` no está en el PATH, así que no se revisaron.
