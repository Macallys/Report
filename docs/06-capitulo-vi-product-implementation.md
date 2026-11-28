**Navegación:** [Índice](./00-student-outcome.md#s-tabla-contenidos) · Anterior: [Capítulo V](./05-capitulo-v-solution-ui-ux-design.md) · Siguiente: [Conclusiones](./07-conclusiones.md)

---

<a id="s-cap-vi"></a>
# Capítulo VI: Product Implementation, Validation & Deployment

<a id="s-6-1"></a>
## 6.1. Software Configuration Management

La configuración del software en SafePlant establece las herramientas que permiten al equipo mantener el control sobre los cambios en el código fuente, asegurar la calidad y organizar el despliegue hacia los entornos de producción (Cloud y Edge).

<a id="s-6-1-1"></a>
### 6.1.1. Software Development Environment Configuration

Para el desarrollo colaborativo del ecosistema SafePlant, el equipo utiliza las siguientes herramientas y entornos de desarrollo, alineados con la arquitectura del proyecto:

*   **Figma:** Herramienta colaborativa en la nube utilizada para el diseño de wireframes, wireflows, mock-ups y prototipado de las interfaces web y móvil.
*   **Visual Studio / VS Code:** Principales para la construcción del Web Monolithic Backend y la Edge Application en ASP.NET Core, así como para el desarrollo del frontend en Angular.
*   **Android Studio / VS Code:** Entornos configurados con los SDKs necesarios para la programación de la aplicación móvil multiplataforma utilizando Flutter.
*   **Arduino IDE / PlatformIO:** Entornos utilizados para escribir, compilar y cargar el firmware en C++ hacia los microcontroladores ESP32.
*   **GitHub:** Plataforma en la nube utilizada como repositorio central para el control de versiones y el trabajo colaborativo del código fuente.
*   **pgAdmin / DBeaver:** Gestores de bases de datos utilizados para modelar y administrar la Cloud Database en PostgreSQL localmente antes de su despliegue.

<a id="s-6-1-2"></a>
### 6.1.2. Source Code Management

El código fuente y la documentación del proyecto se gestionan centralizadamente utilizando **GitHub** bajo la organización `Macallys`. Actualmente, la organización alberga los siguientes repositorios principales:

*   **[`Report`](https://github.com/Macallys/Report):** Repositorio central que contiene la documentación y el informe del proyecto.
*   **[`safeplant-web-backend`](https://github.com/Macallys/safeplant-web-backend):** Contiene el código fuente del Web Monolithic Backend y la Edge Application desarrollados en ASP.NET Core.
*   **[`safeplant-web-client`](https://github.com/Macallys/safeplant-web-client):** Contiene el código fuente de la aplicación web frontend en Angular.
*   **[`landing-page`](https://github.com/Macallys/landing-page):** Repositorio dedicado al sitio web informativo estático.
*   **[`App-Movil`](https://github.com/Macallys/App-Movil):** Contiene el código fuente de la aplicación móvil del Supervisor de Seguridad en Flutter.

**Estrategia de Ramas**
El equipo ha adaptado su flujo de trabajo para agilizar la integración continua. Inicialmente, se implementó un enfoque basado en ramas de características específicas para segmentar el trabajo. Sin embargo, la estrategia actual se ha simplificado: los miembros del equipo ahora integran sus aportes y actualizaciones de forma directa en la rama `develop` para acelerar el ciclo de desarrollo y consolidación. 

La estructura base del flujo de trabajo se compone de:
*   **`main`:** Contiene el código en estado de producción, asegurando que siempre sea estable y desplegable.
*   **`develop`:** Rama por defecto y principal vía de integración activa, donde se encuentran todas las modificaciones directas del equipo antes de un pase a producción.
*   **`feature/*`:** Ramas temporales utilizadas históricamente para la división de tareas específicas.

**Estándares de Commits**
Para mantener un historial de cambios legible y auditable, el equipo aplica la convención de *Conventional Commits* con la estructura:
*   `feat`: Una nueva funcionalidad.
*   `fix`: Corrección de un error.
*   `docs`: Cambios en la documentación.
*   `style`: Cambios de formato que no afectan la lógica.
*   `refactor`: Cambio en el código que no corrige errores ni añade funciones.
*   `test`: Añadir o corregir pruebas

<a id="s-6-1-3"></a>
### 6.1.3. Source Code Style Guide & Conventions

Para mantener la legibilidad y consistencia del código entre los  miembros del equipo, se siguen las convenciones oficiales de cada tecnología utilizada en SafePlant:

**C# (ASP.NET Core - Backend & Edge)**
La estructura del repositorio backend refleja fielmente el diseño estratégico (DDD), imponiendo las siguientes reglas a nivel de solución:
*   **Separación de Hosts:** Los puntos de entrada de la aplicación se mantienen aislados en la carpeta `src/Hosts`, diferenciando el proyecto `Cloud.Api` del proyecto `Plant.Host` (para ejecución en el servidor Edge local).
*   **Aislamiento Modular:** El código se organiza en la carpeta `src/Modules` según los Bounded Contexts definidos: `DeviceEdgeManagement`, `IAM`, `PlantMonitoring` y `SafetyActuation`, además de un `SharedKernel` para lógica transversal.
*   **Capas Tácticas:** Cada uno implementa estrictamente tres capas: `Application`, `Domain` e `Infrastructure`.

**TypeScript (Angular - Web Client)**
El desarrollo del cliente web se estructura mediante una arquitectura modular orientada a funcionalidades:
*   **Estructura por Features:** El código se organiza en la carpeta `src/app/features`, dividiendo la aplicación en módulos funcionales como `accounts`, `metrics` y `recovery`. La lógica se ubica en `core` y `shared`.
*   **Separación de Responsabilidades:** Se separan las responsabilidades en archivos específicos utilizando sufijos descriptivos: `.api.ts` para llamadas HTTP, `.models.ts` para interfaces de datos, y `.store.ts` para la gestión de estado local.
  
**Dart (Flutter - Mobile App)**
*   Utilizar *UpperCamelCase* para nombrar clases, enumeraciones y extensiones.
*   Utilizar *lowerCamelCase* para nombrar variables, constantes y métodos.
*   Nombrar los archivos y carpetas utilizando *snake_case*.

**C++ (Arduino/ESP32 - Firmware)**
*   Utilizar letras mayúsculas separadas por guiones bajos para definir constantes y pines.
*   Implementar código que garantice que el dispositivo no pierda la conexión con el broker Eclipse Mosquitto.
*   Comentar la lógica detrás de la lectura de sensores y activación de relés para facilitar el mantenimiento del hardware de campo.

<a id="s-6-1-4"></a>
### 6.1.4. Software Deployment Configuration

La arquitectura de despliegue se divide en tres niveles operativos, tal como se especifica en el Diagrama de Despliegue del sistema:

**1. Despliegue en la Nube (Cloud - Azure)**
Se utiliza la plataforma Microsoft Azure para hospedar los componentes centrales:
*   **Azure Static Web Apps:** Para la landing page y el cliente Angular para la aplicación web.
*   **Azure App Service:** Hospeda el monolito ASP.NET Core que gestiona la lógica en la nube.
*   **Azure Database for PostgreSQL:** Actúa como el sistema de registro central en la nube.

**2. Despliegue en Planta (Edge On-Premise)**
Para garantizar la operación continua sin dependencia de internet, se despliega infraestructura local en la planta:
*   **Servidor On-Premise:** Ejecuta la Edge Application que contiene el loop de seguridad vivo (Safety & Actuation).
*   **Base de Datos Local:** Utiliza SQLite en planta para mantener el estado y la contingencia offline.
*   **Broker de Mensajería:** Eclipse Mosquitto opera localmente como intermediario entre el firmware y la aplicación Edge.

**3. Despliegue de Clientes y Hardware**
*   **App Móvil:** La aplicación Flutter se ejecuta en el dispositivo móvil del supervisor.
*   **Hardware de Campo:** El firmware Arduino/ESP32 se despliega directamente en los dispositivos conectados a sensores y actuadores físicos.
*   **Servicios Externos:** Se utiliza un servicio SMTP externo para el envío de correos, mientras que la identidad es propia del sistema.

  **Estado del despliegue**

| Componente | Plataforma objetivo | Plataforma actual (Sprint 1) | Estado |
| --- | --- | --- | --- |
| Landing page | Azure Static Web Apps | GitHub Pages | Desplegado |
| Aplicación web | Azure Static Web Apps | Vercel | Desplegado |
| Backend (Cloud.Api) | Azure App Service | Azure App Service | Desplegado |

<a id="s-6-2"></a>
## 6.2. Landing Page, Services & Applications Implementation

**URL de la landing page desplegada:** https://macallys.github.io/landing-page/

<!-- sprint-insert -->

<a id="s-6-2-2"></a>
### 6.2.2. Sprint 2

En esta sección se registra y explica el avance en términos de producto y trabajo colaborativo del Sprint 2 de SafePlant. El sprint se centró en el backend, que pasó de tener solo Identity & Access a cubrir los cuatro bounded contexts: Plant Monitoring (áreas, umbrales, dispositivos, dashboard e historial), Safety & Actuation (estado operativo, alertas, exposiciones, acciones de actuadores y override) y Device & Edge Management (credenciales de dispositivos, recepción de telemetría por MQTT y persistencia local en planta). En paralelo avanzaron la aplicación móvil del Supervisor en Flutter, el nodo IoT con ESP32 y la integración de la aplicación web con el backend.

<a id="s-6-2-2-1"></a>
#### 6.2.2.1. Sprint Planning 2

El Sprint Planning Meeting del Sprint 2 tuvo como propósito construir los contextos de monitoreo, seguridad y dispositivos del backend, conectar la aplicación web con la API y avanzar con la app móvil del Supervisor y el nodo de campo. Se partió de lo que dejó pendiente el Sprint 1: la integración entre la aplicación web y el backend, las pruebas automatizadas y el comportamiento de los accesos de la landing hacia las aplicaciones.

<table>
  <thead>
    <tr>
      <th align="left" colspan="2">Sprint # - Sprint 2</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left" colspan="2"><strong>Sprint Planning Background</strong></td>
    </tr>
    <tr>
      <td align="left">Date</td>
      <td align="left">13-11-2026</td>
    </tr>
    <tr>
      <td align="left">Time</td>
      <td align="left">22:00</td>
    </tr>
    <tr>
      <td align="left">Location</td>
      <td align="left">Reunión virtual vía Discord</td>
    </tr>
    <tr>
      <td align="left">Prepared By</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
    </tr>
    <tr>
      <td align="left">Attendees (to planning meeting)</td>
      <td align="left">Solano Armas, Angelo Héctor / Gordillo Ramos, Santiago Alonso  / Baldeon Vivar, Santiago Armando / Iglesias Pérez, Sergio Sebastián / Sanchez Gonzales, Gabriel</td>
    </tr>
    <tr>
      <td align="left">Sprint 1 Review Summary</td>
      <td align="left">Se entregó la landing page desplegada, las vistas de la aplicación web del Encargado de Planta con datos de muestra y el módulo Identity &amp; Access del backend, desplegado en Azure App Service. Los accesos de la landing hacia las aplicaciones (US06, US09) quedaron en To-Review porque el dominio de destino aún no resuelve. La aplicación web no estaba integrada con el backend.</td>
    </tr>
    <tr>
      <td align="left">Sprint 1 Retrospective Summary</td>
      <td align="left">La implementación se concentró en dos integrantes y la documentación en otros tres. Se acordó que cada User Story tenga su rama <code>feature/*</code> integrada por Pull Request revisado por otro integrante, que todos tengan commits propios en al menos un repositorio de producto y que el trabajo en pareja se registre con <code>Co-authored-by</code>. Se asumió además el compromiso de incorporar pruebas automatizadas en el backend.</td>
    </tr>
    <tr>
      <td align="left" colspan="2"><strong>Sprint Goal &amp; User Stories</strong></td>
    </tr>
    <tr>
      <td align="left">Sprint 2 Goal</td>
      <td align="left">
        <strong>Our focus is on</strong> completar en el backend los contextos de monitoreo de planta, seguridad y actuación, y gestión de dispositivos y borde, con recepción de telemetría por MQTT, y conectar la aplicación web con la API, mientras avanzan la app móvil del Supervisor y el nodo ESP32.<br><br>
        <strong>We believe it delivers</strong> la primera ruta completa del dato en SafePlant, desde el sensor hasta las pantallas de gobierno y operación, con decisión y actuación local en planta incluso sin internet <strong>to</strong> los Supervisores de Seguridad y los Encargados de Planta.<br><br>
        <strong>This will be confirmed when</strong> una lectura publicada por MQTT quede guardada en la planta y sincronizada a la nube, el dashboard y el historial la muestren en la aplicación web, y el estado operativo y las alertas del área respondan a los umbrales configurados.
      </td>
    </tr>
    <tr>
      <td align="left">Sprint 2 Velocity</td>
      <td align="left">43</td>
    </tr>
    <tr>
      <td align="left">Sum of Story Points</td>
      <td align="left">43 Story Points</td>
    </tr>
  </tbody>
</table>

<a id="s-6-2-2-2"></a>
#### 6.2.2.2. Aspect Leaders and Collaborators

Los aspectos del Sprint 2 son los productos trabajados en la iteración: el backend, la integración de la aplicación web, la aplicación móvil, el dispositivo IoT, el despliegue y la documentación en el informe. Cada aspecto tiene un líder (L) y colaboradores (C).

<table>
  <thead>
    <tr>
      <th align="left">Team Member (Last Name, First Name)</th>
      <th align="left">GitHub Username</th>
      <th align="left">Backend</th>
      <th align="left">Web Integration</th>
      <th align="left">Mobile App (Flutter)</th>
      <th align="left">IoT Device</th>
      <th align="left">Deployment</th>
      <th align="left">Report</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Angelo5214</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">C</td>
    </tr>
    <tr>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">SantiIHC</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">L</td>
    </tr>
    <tr>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Santibal11</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">L</td>
    </tr>
    <tr>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">ghostrider101218</td>
      <td align="left">L</td>
      <td align="left">L</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">C</td>
    </tr>
    <tr>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">yigabriel</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">L</td>
      <td align="left">C</td>
    </tr>
  </tbody>
</table>


<a id="s-6-2-2-3"></a>
#### 6.2.2.3. Sprint Backlog 2

El objetivo del Sprint 2 fue completar la ruta del dato en el backend y conectar con ella las aplicaciones. El tablero se gestionó en Trello con los estados To-do, In-Process, To-Review y Done.

**Tablero del Sprint 2:** https://trello.com/invite/b/6af8014efa2b04f1705811d9/ATTI36694e92f42020e7d35239dbb6bbed77E5BFE9A3/sprint-backlog-2

![Tablero del Sprint 2 en Trello: To-do, In-Process, To-Review y Done](../assets/06-capitulo-vi/sprints/sprint-2-trello.png)

Las user stories asignadas suman 63 story points:

<table>
  <thead>
    <tr>
      <th align="left">Sprint #</th>
      <th align="left" colspan="7">Sprint 2</th>
    </tr>
    <tr>
      <th align="left" colspan="2">User Story</th>
      <th align="left" colspan="6">Work-Item / Task</th>
    </tr>
    <tr>
      <th align="left">Story Id</th>
      <th align="left">Story Title</th>
      <th align="left">Task Id</th>
      <th align="left">Task Title</th>
      <th align="left">Task Description</th>
      <th align="left">Estimation (Hours)</th>
      <th align="left">Assigned To</th>
      <th align="left">Status (To-do / In-Process / To-Review / Done)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">US20</td>
      <td align="left">Register and manage industrial areas</td>
      <td align="left">T29</td>
      <td align="left">Registro y edición de áreas</td>
      <td align="left">Implementar <code>POST /api/v1/areas</code> y <code>PUT /api/v1/areas/{areaId}</code> con nombre y ubicación, y el rechazo de nombres duplicados.</td>
      <td align="left">5</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">US21</td>
      <td align="left">Configure environmental thresholds by area</td>
      <td align="left">T30</td>
      <td align="left">Umbrales por área</td>
      <td align="left">Implementar <code>PUT /api/v1/areas/{areaId}/thresholds</code> con el límite de CO₂ en ppm y el de ruido en dB.</td>
      <td align="left">4</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US22</td>
      <td align="left" rowspan="2">Register IoT devices by area</td>
      <td align="left">T31</td>
      <td align="left">Emisión de credenciales de dispositivo</td>
      <td align="left">Implementar <code>POST /api/v1/devices</code>, el listado y la revocación de credenciales de sensores y actuadores.</td>
      <td align="left">6</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T32</td>
      <td align="left">Asociación de dispositivos al área</td>
      <td align="left">Implementar <code>POST /api/v1/areas/{areaId}/devices</code> y <code>GET /api/v1/areas/{areaId}/setup</code>.</td>
      <td align="left">4</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="3">TS01 / TS09</td>
      <td align="left" rowspan="3">API endpoints for telemetry ingestion and query by area</td>
      <td align="left">T33</td>
      <td align="left">Recepción de telemetría por MQTT</td>
      <td align="left">Implementar el worker que se suscribe al tópico <code>safeplant/v1/+/telemetry</code> del broker Mosquitto en la planta y entrega cada lectura al servicio de admisión.</td>
      <td align="left">6</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T34</td>
      <td align="left">Ingestión de telemetría en la nube</td>
      <td align="left">Implementar <code>POST /internal/v1/telemetry</code>, protegido con la cabecera <code>X-Plant-Key</code>, que valida la credencial del dispositivo y el formato de la lectura.</td>
      <td align="left">5</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T35</td>
      <td align="left">Consulta de telemetría por área</td>
      <td align="left">Implementar <code>GET /api/v1/areas/{areaId}/telemetry/latest</code>, <code>GET /api/v1/metrics/dashboard</code> y <code>GET /api/v1/areas/{areaId}/history</code>.</td>
      <td align="left">5</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US14</td>
      <td align="left" rowspan="2">Consolidated operational dashboard of plant areas</td>
      <td align="left">T36</td>
      <td align="left">Estado operativo por área (backend)</td>
      <td align="left">Implementar <code>GET /api/v1/areas/operational-status</code> y <code>GET /api/v1/areas/{areaId}/operational-status</code>.</td>
      <td align="left">5</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T37</td>
      <td align="left">Panel de seguridad móvil (Flutter)</td>
      <td align="left">Implementar el panel con el estado operativo de las áreas y el detalle por área con su última telemetría, consumiendo <code>/api/v1/areas/operational-status</code> y <code>/api/v1/areas/{areaId}/telemetry/latest</code>.</td>
      <td align="left">8</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US18 / TS10</td>
      <td align="left" rowspan="2">View active alerts / API endpoint for remote actuator override</td>
      <td align="left">T38</td>
      <td align="left">Alertas, exposiciones y acciones</td>
      <td align="left">Implementar <code>GET /api/v1/alerts/active</code>, <code>GET /api/v1/areas/{areaId}/exposures</code> y <code>GET /api/v1/areas/{areaId}/actuator-actions</code>.</td>
      <td align="left">6</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T39</td>
      <td align="left">Override remoto de actuadores</td>
      <td align="left">Implementar <code>POST /api/v1/areas/{areaId}/actuators/override</code>, que valida el par actuador-estado, reenvía la orden al host de la planta mediante <code>/internal/v1/overrides</code> y exige rol Supervisor desde el canal móvil. Defecto conocido: el endpoint termina devolviendo <code>503</code> aun cuando la planta acepta la orden.</td>
      <td align="left">5</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">To-Review</td>
    </tr>
    <tr>
      <td align="left" rowspan="3">US27 / US28</td>
      <td align="left" rowspan="3">Detect CO₂ excess / Detect excessive noise</td>
      <td align="left">T40</td>
      <td align="left">Evaluación de exposición y política de actuadores</td>
      <td align="left">Implementar en el contexto Safety &amp; Actuation las políticas de exposición y de actuadores (presencia con exceso de CO₂ o ruido) y su sincronización con la planta.</td>
      <td align="left">8</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T41</td>
      <td align="left">Persistencia local y contingencia en planta</td>
      <td align="left">Persistir en SQLite local las lecturas y los eventos de la planta, y publicar las órdenes a los actuadores en <code>safeplant/v1/actuators/{type}</code>.</td>
      <td align="left">8</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T42</td>
      <td align="left">Contrato MQTT del nodo ESP32</td>
      <td align="left">Definir el mensaje que el nodo publica en <code>safeplant/v1/{deviceId}/telemetry</code> (<code>secret</code>, <code>measure</code>, <code>ppm</code>, <code>db</code>, <code>state</code>, <code>recordedAt</code>) y los comandos que recibe en <code>safeplant/v1/actuators/{type}</code>. El circuito se probó en Wokwi (sección 5.6); en los repositorios visibles de la organización no hay código de firmware.</td>
      <td align="left">4</td>
      <td align="left">>Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US07 / US10 / US13</td>
      <td align="left" rowspan="2">Safety Supervisor sign-in, sign-out and credential recovery on the mobile app</td>
      <td align="left">T43</td>
      <td align="left">Sesión en la app móvil (Flutter)</td>
      <td align="left">Implementar inicio de sesión con <code>channel</code> igual a <code>Mobile</code>, restauración y cierre de sesión, recuperación y restablecimiento de credenciales. El token y el rol se guardan en <code>flutter_secure_storage</code> y un rol distinto de supervisor no entra a la aplicación.</td>
      <td align="left">10</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T47</td>
      <td align="left">Unión de la app móvil con el backend</td>
      <td align="left">Alinear los contratos de la app con <code>Cloud.Api</code> (sobre <code>items</code> en alertas, exposiciones y acciones; umbrales enteros; secreto del dispositivo mostrado una sola vez) y configurar la URL de la API con <code>--dart-define=API_BASE_URL</code>.</td>
      <td align="left">8</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US18 / US26 / US33</td>
      <td align="left" rowspan="2">View active alerts, short exposure history and short log of automatic actions</td>
      <td align="left">T48</td>
      <td align="left">Alertas activas (Flutter)</td>
      <td align="left">Implementar la pantalla de alertas activas con actualización periódica (<code>/api/v1/alerts/active</code>).</td>
      <td align="left">5</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T49</td>
      <td align="left">Historial de exposición y acciones de actuadores (Flutter)</td>
      <td align="left">Implementar las pantallas de historial corto de exposiciones y de acciones ejecutadas por los actuadores.</td>
      <td align="left">6</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">US32</td>
      <td align="left">Remote manual actuator override in emergency</td>
      <td align="left">T50</td>
      <td align="left">Override de actuadores (Flutter)</td>
      <td align="left">Implementar la pantalla de override manual de extractor, sirena y mamparas, que llama a <code>/api/v1/areas/{areaId}/actuators/override</code>.</td>
      <td align="left">6</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">To-Review</td>
    </tr>
    <tr>
      <td align="left" rowspan="1">US20 / US21 / US22</td>
      <td align="left">Manage areas, thresholds and devices from the mobile app</td>
      <td align="left">T51</td>
      <td align="left">Configuración de planta (Flutter)</td>
      <td align="left">Implementar el alta y la edición de áreas, la configuración de umbrales, el registro, el inventario y la revocación de dispositivos, y la vista de configuración del área.</td>
      <td align="left">12</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">—</td>
      <td align="left">Diseño visual de la app móvil</td>
      <td align="left">T52</td>
      <td align="left">Diseño de las pantallas existentes</td>
      <td align="left">Aplicar el tema, la tipografía y el diseño visual a las pantallas de sesión, seguridad y configuración de planta. Está en la rama <code>diseno/ui-movil</code> y falta integrarlo a <code>main</code>.</td>
      <td align="left">8</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">To-Review</td>
    </tr>
    <tr>
      <td align="left">—</td>
      <td align="left">Pruebas de la app móvil</td>
      <td align="left">T53</td>
      <td align="left">Suite de pruebas Flutter</td>
      <td align="left">Escribir pruebas de casos de uso, DTO, mappers, controladores y páginas de sesión, seguridad y configuración de planta, y actualizarlas al contrato de <code>Cloud.Api</code>.</td>
      <td align="left">10</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">—</td>
      <td align="left">Integración de la aplicación web con la API</td>
      <td align="left">T44</td>
      <td align="left">Integración de la aplicación web</td>
      <td align="left">Reemplazar los datos de muestra por la API en el inicio de sesión, el dashboard y el historial, con interceptor de autenticación, guard de sesión y proxy de desarrollo.</td>
      <td align="left">8</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">—</td>
      <td align="left">Entorno local de pruebas</td>
      <td align="left">T45</td>
      <td align="left">Docker Compose</td>
      <td align="left">Definir <code>compose.yaml</code> con TimescaleDB, Eclipse Mosquitto, <code>Cloud.Api</code> y <code>Plant.Host</code> para probar el flujo completo en local.</td>
      <td align="left">3</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">—</td>
      <td align="left">Documentación del informe</td>
      <td align="left">T46</td>
      <td align="left">Sprint 2 en el informe</td>
      <td align="left">Documentar el Sprint 2: planning, backlog, evidencias de desarrollo, pruebas, ejecución, servicios, despliegue y colaboración.</td>
      <td align="left">5</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
  </tbody>
</table>

<a id="s-6-2-2-4"></a>
#### 6.2.2.4. Development Evidence for Sprint Review

Durante el Sprint 2 se implementaron en "safeplant-web-backend" los contextos Plant Monitoring, Safety & Actuation y Device & Edge Management, con el host de planta además de la API en la nube, se integró "safeplant-web-client" con la API y se construyó la aplicación móvil, con arquitectura por capas. En el backend, cada contexto se desarrolló en su rama "feature/*" y se integró en "develop".

**Repositorios de producto** 

| Repository | Branch | Commit Id | Commit Message | Commit Message Body | Committed on (Date) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Macallys/safeplant-web-backend | develop | [616b0e0](https://github.com/Macallys/safeplant-web-backend/commit/616b0e0f9f4b7cdfa1ea0065389e75388e0ed751) | feat: area functionality | - | 2026-10-23 |
| Macallys/safeplant-web-backend | develop | [698f09a](https://github.com/Macallys/safeplant-web-backend/commit/698f09adb679f72b42570e7d76fc101d1eecf3f0) | feat: threshold definition | - | 2026-10-23 |
| Macallys/safeplant-web-backend | develop | [12e9f14](https://github.com/Macallys/safeplant-web-backend/commit/12e9f144cd8e2cab1b83044b3ccc26a23f760562) | feat: plant monitoring - dashboard | - | 2026-11-11 |
| Macallys/safeplant-web-backend | develop | [e8ef621](https://github.com/Macallys/safeplant-web-backend/commit/e8ef62198e4046b78a9513b02871f2a82996588d) | feat: safety infrastructure and domain | - | 2026-11-11 |
| Macallys/safeplant-web-backend | develop | [0250c31](https://github.com/Macallys/safeplant-web-backend/commit/0250c3148cd9c17147fa3e1169db1a8645e433cb) | feat: operative status | - | 2026-11-11 |
| Macallys/safeplant-web-backend | develop | [5856652](https://github.com/Macallys/safeplant-web-backend/commit/58566526893fc238c64c980d7f4ad74c9c89cd55) | feat: logs, alerts and override | - | 2026-11-11 |
| Macallys/safeplant-web-backend | develop | [2d2b742](https://github.com/Macallys/safeplant-web-backend/commit/2d2b7425259edc7638ce70673acc36e013aabeba) | feat: device and edge contxt | - | 2026-11-11 |
| Macallys/safeplant-web-backend | develop | [574ea14](https://github.com/Macallys/safeplant-web-backend/commit/574ea14935f6d32ee0c00ecf2296090583ebdb4f) | chore: docker file for local testing | - | 2026-11-11 |
| Macallys/safeplant-web-backend | develop | [b17cf98](https://github.com/Macallys/safeplant-web-backend/commit/b17cf98e1f51c0006092f2b47e907b438a0a1a04) | feat: local persistence on plant and mqtt implementation | - | 2026-11-12 |
| Macallys/safeplant-web-backend | develop | [58b3bf4](https://github.com/Macallys/safeplant-web-backend/commit/58b3bf410b5f1240fee3a82b445614e74dbd26c1) | fix: actuators policy for presence | - | 2026-11-12 |
| Macallys/safeplant-web-client | main | [668dacd](https://github.com/Macallys/safeplant-web-client/commit/668dacd) | chore: api integration | - | 2026-11-12 |
| Macallys/App-Movil | main | [8ba1ba6](https://github.com/Macallys/App-Movil/commit/8ba1ba60deb4adaeaec1a0f6c112c391793d5039) | app safe primera version | - | 2026-10-29 |
| Macallys/App-Movil | diseno/ui-movil | [44f92e7](https://github.com/Macallys/App-Movil/commit/44f92e7a8ab93aa97cb65949e92e4a4be96c0ba7) | Diseño visual de las pantallas existentes | - | 2026-11-05 |
| Macallys/App-Movil | main | [8d352a2](https://github.com/Macallys/App-Movil/commit/8d352a223d89c6838f5dd72cda4c112ce651d3eb) | Align area setup with Cloud.Api GET /areas/{id}/setup | - | 2026-11-12 |
| Macallys/App-Movil | main | [351ecbc](https://github.com/Macallys/App-Movil/commit/351ecbca42af9a1e0941033e4a0aa7a43187606d) | Show device secret once and keep lastSeenAt on inventory | - | 2026-11-12 |
| Macallys/App-Movil | main | [845ebe0](https://github.com/Macallys/App-Movil/commit/845ebe077c714e92b64b6a96d3d474cddeed3d55) | Add PUT area edit flow from setup screen | - | 2026-11-12 |
| Macallys/App-Movil | main | [aec1652](https://github.com/Macallys/App-Movil/commit/aec165230ac5177de730717158a275ab67d28d78) | Update plant setup UI for integer thresholds and device secret | - | 2026-11-12 |
| Macallys/App-Movil | main | [0204f31](https://github.com/Macallys/App-Movil/commit/0204f31f06421693a08dba96d78cced071dec35d) | Update plant setup UI for integer thresholds and device secret | - | 2026-11-12 |
| Macallys/App-Movil | main | [83a3b4b](https://github.com/Macallys/App-Movil/commit/83a3b4b12c5b1be3e811da1475c61c43a802dd13) | Align alerts exposures and actions with items envelope contract | - | 2026-11-12 |
| Macallys/App-Movil | main | [afd1f26](https://github.com/Macallys/App-Movil/commit/afd1f264869fbb5f8d2776d0953d0d798b859098) | Update plant setup tests for signed Cloud.Api contract | - | 2026-11-12 |
| Macallys/App-Movil | main | [c81a22c](https://github.com/Macallys/App-Movil/commit/c81a22c4d44835929abe3b2b3fe5729078b99aa6) | Update safety tests for telemetry alerts and override contract | - | 2026-11-12 |
| Macallys/App-Movil | main | [2b40542](https://github.com/Macallys/App-Movil/commit/2b405424a6f337d978beb27fad4c364268fefde5) | feature: Union con el backend version 1 | - | 2026-11-12 |

**Repositorio del informe (Reporte)**

| Repository | Branch | Commit Id | Commit Message | Commit Message Body | Committed on (Date) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Macallys/Report | develop | [65f4dfe](https://github.com/Macallys/Report/commit/65f4dfe5e6e3d542af8fe03b7376f95f289e069a) | docs: add sprint 2 skeleton | - | 2026-10-23 |
| Macallys/Report | develop | [e090609](https://github.com/Macallys/Report/commit/e0906091213c2d0a2cc7835f354e9f2eaec62821) | Documentar avance del Sprint 2 de SafePlant | - | 2026-11-13 |
| Macallys/Report | develop | [49a892a](https://github.com/Macallys/Report/commit/49a892ab3f9978f169bb1f20552e1f3ff03bd258) | Update Sprint 2 documentation in informe.md | - | 2026-11-13 |
| Macallys/Report | develop | [16104c5](https://github.com/Macallys/Report/commit/16104c5349c7a3db13f410e715231a41859cff84) | Revise documentation  Sprint 2 | - | 2026-11-13 |
| Macallys/Report | develop | [9fc76fa](https://github.com/Macallys/Report/commit/9fc76fa39d990aa094ed0ef74be030c011d4a353) | Update informe.md | - | 2026-11-13 |
| Macallys/Report | develop | [50b7f41](https://github.com/Macallys/Report/commit/50b7f41d15bb4600a42e6af9f7945f231385e2b7) | Update commit history and documentation in informe.md | - | 2026-11-13 |
| Macallys/Report | develop | [6beac4a](https://github.com/Macallys/Report/commit/6beac4a40f18da9e755bb2d160ac1655a1cdeff1) | Document mobile testing suite and execution evidence | - | 2026-11-13 |
| Macallys/Report | develop | [f0c71a5](https://github.com/Macallys/Report/commit/f0c71a56f98f72193a765672fd0f2f8df7a73ce8) | Update Sprint 2 velocity and task assignments | - | 2026-11-14 |

**Trazabilidad por User Story**

| User Story | Tarea | Commits | Estado |
| :--- | :--- | :--- | :---: |
| US20 Register and manage industrial areas | T29 | `616b0e0` | Done |
| US21 Configure environmental thresholds by area | T30 | `698f09a` | Done |
| US22 Register IoT devices by area | T31, T32 | `2d2b742` | Done |
| TS01 / TS09 Telemetry ingestion and query by area | T33, T34, T35 | `2d2b742`, `b17cf98`, `12e9f14` | Done |
| US14 Consolidated operational dashboard of plant areas | T36, T37 | `0250c31` (backend), `8ba1ba6`, `2b40542` (móvil) | Done |
| US18 / TS10 View active alerts / Remote actuator override | T38, T39 | `5856652` | Done / To-Review |
| US27 / US28 Detect CO₂ excess / Detect excessive noise | T40, T41, T42 | `e8ef621`, `b17cf98`, `58b3bf4` | Done |
| US07 / US10 / US13 Sesión en la app móvil | T43, T47 | `8ba1ba6`, `2b40542` | Done |
| US18 / US26 / US33 Alertas, exposiciones y acciones (móvil) | T48, T49 | `8ba1ba6`, `83a3b4b`, `2b40542` | Done |
| US32 Remote manual actuator override (móvil) | T50 | `8ba1ba6`, `2b40542` | To-Review |
| US20 / US21 / US22 Configuración de planta (móvil) | T51 | `8ba1ba6`, `8d352a2`, `845ebe0`, `351ecbc`, `aec1652`, `0204f31` | Done |
| — Diseño visual de la app móvil | T52 | `44f92e7` (rama `diseno/ui-movil`) | To-Review |
| — Pruebas de la app móvil | T53 | `afd1f26`, `c81a22c` | Done |
| — Integración de la aplicación web con la API | T44 | `668dacd` | Done |
| — Entorno local de pruebas | T45 | `574ea14` | Done |

![Development Evidence](../assets/06-capitulo-vi/sprints/development_sprint2.png)

<a id="s-6-2-2-5"></a>
#### 6.2.2.5. Testing Suite Evidence for Sprint Review

<a id="s-pruebas-de-backend-realizadas"></a>
#### Pruebas de Backend realizadas

**Repository:** https://github.com/Macallys/safeplant-web-backend.git

Los Unit Tests del backend se implementaron en el proyecto `tests/SafePlant.UnitTests` con .NET, Visual Studio Test Explorer y FluentAssertions. Validan la lógica de Application (servicios de Identity & Access, Plant Monitoring y Safety & Actuation) y de Domain (políticas de actuadores, exposición, sesión y cuentas). Para no depender de Azure ni de TimescaleDB, los servicios de Application usan dobles de los repositorios e interfaces del dominio. La suite se ejecuta desde el Explorador de pruebas de Visual Studio o con:

```bash
dotnet test tests/SafePlant.UnitTests
```

Resultado de la corrida documentada: 44 pruebas superadas, 0 con error, 0 omitidas (290 ms).

**Unit Tests — Application**

| Test File | Test Type | Related User Story | Description | Result |
| :--- | :--- | :--- | :--- | :---: |
| `AreaServiceTests.cs` | Unit Test | US20 — Register and manage industrial areas | Valida el alta de áreas: rechaza nombre vacío o duplicado, deniega el canal web del Plant Manager y acepta la creación desde el Supervisor. | Passed (4) |
| `ThresholdServiceTests.cs` | Unit Test | US21 — Configure environmental thresholds by area | Valida la configuración de umbrales de CO₂ y ruido por área en el servicio de aplicación. | Passed (4) |
| `SignInServiceTests.cs` | Unit Test | TS21 / US07 / US08 — Autenticación móvil y web | Valida el inicio de sesión: rechaza contraseña incorrecta y cuenta deshabilitada; entrega token para Supervisor y para el canal autorizado. | Passed (4) |
| `OverrideServiceTests.cs` | Unit Test | US32 / TS10 — Remote manual actuator override | Valida el override remoto: propaga indisponibilidad del edge, rechaza estados Failed y envía el comando cuando el actuador está operativo. | Passed (5) |

![Testing Backend Application](../assets/06-capitulo-vi/sprints/testing_sprint2_backend_application.png)

**Unit Tests — Domain**

| Test File | Test Type | Related User Story | Description | Result |
| :--- | :--- | :--- | :--- | :---: |
| `ActuatorPolicyTests.cs` | Unit Test | US27 / US28 / US33 — Detección de exceso y acciones automáticas | Valida la política de actuadores: despliegue o repliegue de mampara, encendido o apagado de extractor y sirena según CO₂, ruido y presencia. | Passed (13) |
| `ExposurePolicyTests.cs` | Unit Test | US26 / US27 / US28 — Exposición de personal | Valida la severidad de exposición (None, Medium, High) al correlacionar lecturas ambientales con presencia. | Passed (8) |
| `SessionTests.cs` | Unit Test | TS21 / US07 / US08 — Sesión autenticada | Valida el ciclo de vida de la sesión: cierre explícito y expiración. | Passed (3) |
| `UserAccountTests.cs` | Unit Test | US11 / US12 — Cuentas y roles | Valida normalización de correo y restricción de canal por rol (Plant Manager solo Web; Supervisor solo Mobile). | Passed (3) |

![Testing Backend Domain](../assets/06-capitulo-vi/sprints/testing_sprint2_backend_domain.png)

**Test Execution Evidence (Backend)**

La corrida completa en Visual Studio reportó 44 pruebas superadas en Application (17) y Domain (27).

![Testing Backend Execution](../assets/06-capitulo-vi/sprints/testing_sprint2_backend_execution.png)

| Capa | Archivos de prueba | Casos de prueba | Cobertura |
| :--- | ---: | ---: | :--- |
| Application | 4 | 17 | Áreas, umbrales, sign-in y override |
| Domain | 4 | 27 | Políticas de actuadores y exposición, sesión y cuentas |
| **Total** | **8** | **44** | |

<a id="s-pruebas-de-frontend-realizadas"></a>
#### Pruebas de Frontend realizadas

**Repository:** https://github.com/Macallys/safeplant-web-client.git

Los Unit Tests y Component Tests del frontend se implementaron con Angular (`ng test` / Vitest) sobre archivos `.spec.ts` en `src/app`. Cubren el núcleo de sesión y autenticación, el módulo de cuentas (Identity & Access en web) y el módulo de métricas (dashboard, historial y telemetría). Para no depender de Cloud.Api en Azure, las pruebas usan servicios mockeados (`accounts.mock.api` y dobles de la API de métricas). La suite se ejecuta con:

```bash
npx ng test --watch=false
```

Resultado de la corrida documentada: 64 pruebas superadas (2.58 s).

**Unit Tests**

Los Unit Tests validan utilidades, stores, guards, interceptores y clientes API de forma aislada.

| Test File | Test Type | Related User Story | Description | Result |
| :--- | :--- | :--- | :--- | :---: |
| `session.spec.ts` | Unit Test | US08 / TS21 — Sesión del Encargado de Planta | Valida el ciclo de vida de la sesión en el cliente web. | Passed (6) |
| `session.guard.spec.ts` | Unit Test | US08 — Acceso protegido a rutas web | Valida el guard de sesión antes de entrar al panel y al historial. | Passed (3) |
| `auth.interceptor.spec.ts` | Unit Test | TS21 — JWT en peticiones a Cloud.Api | Valida que el interceptor adjunta el token y reacciona a respuestas no autorizadas. | Passed (6) |
| `auth.store.spec.ts` | Unit Test | US08 — Sign-in web | Valida el estado de autenticación del store tras iniciar o cerrar sesión. | Passed (5) |
| `auth.api.spec.ts` | Unit Test | US08 / TS21 — Cliente de autenticación | Valida el contrato del cliente HTTP de autenticación con respuestas mockeadas. | Passed |
| `accounts.api.spec.ts` | Unit Test | US11 / US12 — Directorio de cuentas | Valida el cliente API de cuentas y roles con `accounts.mock.api`. | Passed (3) |
| `metrics.api.spec.ts` | Unit Test | US14 / US23 — Plant metrics dashboard and full history | Valida el cliente API de métricas (dashboard e historial) con datos mockeados. | Passed (3) |
| `safety-rules.spec.ts` | Unit Test | US14 / US18 — Reglas de estado operativo | Valida la evaluación de reglas de seguridad usadas en el panel web. | Passed |
| `app.routes.spec.ts` | Unit Test | US08 / US11 / US14 — Enrutamiento web | Valida las rutas del Encargado de Planta (sign-in, dashboard, historial, cuentas). | Passed (3) |
| `app.spec.ts` | Unit Test | — Arranque de la aplicación | Valida la creación del componente raíz. | Passed (2) |

**Component / Integration Tests**

Los Component Tests e Integration Tests frontend validan la interacción entre vistas del canal web y servicios mockeados. Simulan respuestas de autenticación, telemetría, historial y directorio de cuentas para comprobar que la interfaz reacciona correctamente.

| Test File | Test Type | Related User Story | Description | Result |
| :--- | :--- | :--- | :--- | :---: |
| `sign-in.spec.ts` | Component Test | US08 — Plant Manager sign-in on the web application | Valida el formulario de inicio de sesión y el flujo hacia la sesión autenticada. | Passed (4) |
| `dashboard.spec.ts` | Component Test / Integration Test | US14 — Consolidated operational dashboard of plant areas | Valida el panel de control con telemetría ambiental mockeada. | Passed (7) |
| `history.spec.ts` | Component Test / Integration Test | US23 — Plant metrics dashboard and full history | Valida la carga del historial ambiental y el filtrado con datos mockeados. | Passed (8) |
| `telemetry-chart.spec.ts` | Component Test | US23 — Plant metrics dashboard and full history | Valida el renderizado del gráfico de telemetría a partir de series mockeadas. | Passed (5) |
| `accounts.spec.ts` | Component Test / Integration Test | US11 / US12 — Create user accounts / Assign roles | Valida el directorio de cuentas y la administración de roles con API mockeada. | Passed |

![Testing Frontend Execution](../assets/06-capitulo-vi/sprints/testing_sprint2_frontend_execution.png)

**Test Execution Evidence (Frontend)**

La corrida completa con `npx ng test --watch=false` reportó 64 pruebas superadas en 2.58 s. Las capturas siguientes muestran la cola de archivos `.spec.ts` y el avance de la suite hasta el resumen final.

![Testing Frontend Queue](../assets/06-capitulo-vi/sprints/testing_sprint2_frontend_queue.png)

![Testing Frontend Running](../assets/06-capitulo-vi/sprints/testing_sprint2_frontend_running.png)

| Módulo | Cobertura | Resultado |
| :--- | :--- | :---: |
| Core / Auth / App | Sesión, guard, interceptor, store, rutas y arranque | Passed |
| Accounts | API de cuentas y directorio / roles | Passed |
| Metrics | Dashboard, historial, gráfico de telemetría, API y reglas de seguridad | Passed |
| **Total (corrida)** | Suite Angular `ng test --watch=false` | **64 Passed** |

<a id="s-pruebas-de-mobile-realizadas"></a>
#### Pruebas de Mobile realizadas

**Mobile Testing Suite Evidence**

Para la aplicación móvil se implementó una suite de pruebas automatizadas que valida las funcionalidades de sesión, seguridad y configuración de planta incluidas en el Sprint Backlog 2. Las pruebas están en la carpeta test/ del repositorio App-Movil, en la rama `main`, y se ejecutan con el comando:

```bash
flutter test
```

**Repository:** https://github.com/Macallys/App-Movil.git

La suite incluye 66 archivos de prueba con 296 casos: 230 pruebas unitarias y 66 pruebas de widget. Las pruebas unitarias cubren los casos de uso, los DTO, los mappers, los repositorios y los controladores; las de widget validan las páginas; y las pruebas de contrat verifican que la app interpreta las respuestas de Cloud.Api. Para no depender del backend desplegado, las pruebas usan dobles del datasource remoto. No hay archivos `.feature` en Gherkin.

| Módulo | Archivos de prueba | Casos de prueba | Cobertura |
| :--- | ---: | ---: | :--- |
| `session` | 12 | 36 | Inicio, restauración y cierre de sesión, recuperación y restablecimiento de credenciales, interceptor de autenticación |
| `safety` | 26 | 139 | Estado operativo, última telemetría, alertas activas, historial de exposiciones, acciones de actuadores y override |
| `plant_setup` | 21 | 102 | Áreas, umbrales, registro, inventario y revocación de dispositivos |
| `app`, `core` y raíz | 7 | 19 | Router, shell de la aplicación, tema, configuración del cliente HTTP y manifiesto de Android |
| **Total** | **66** | **296** | |

![Testing_Mobile](../assets/06-capitulo-vi/sprints/testing_sprint2_mobile.png)

**Tabla de commits relacionados al mobile testing**

| Repository | Branch | Commit Id | Commit Message | Archivos de prueba modificados | Committed on (Date) |
| :--- | :--- | :--- | :--- | ---: | :--- |
| Macallys/App-Movil | main | [8ba1ba6](https://github.com/Macallys/App-Movil/commit/8ba1ba60deb4adaeaec1a0f6c112c391793d5039) | app safe primera version | 31 | 2026-10-29 |
| Macallys/App-Movil | main | [afd1f26](https://github.com/Macallys/App-Movil/commit/afd1f264869fbb5f8d2776d0953d0d798b859098) | Update plant setup tests for signed Cloud.Api contract | 3 | 2026-11-12 |
| Macallys/App-Movil | main | [c81a22c](https://github.com/Macallys/App-Movil/commit/c81a22c4d44835929abe3b2b3fe5729078b99aa6) | Update safety tests for telemetry alerts and override contract | 7 | 2026-11-12 |

<a id="s-6-2-2-6"></a>
#### 6.2.2.6. Execution Evidence for Sprint Review

Al cierre del Sprint 2 se verificó la ejecución de los tres productos del incremento ya desplegados y del artefacto IoT de laboratorio. La aplicación móvil del Supervisor se publica como APK (SafePlant Mobile v0.1.0). El backend Cloud.Api corre en Azure App Service (wa-safeplant-cloudbackend-prod). La aplicación web del Encargado de Planta está en Vercel y consume esa API con sesión autenticada. El recorrido del dato queda así: el nodo físico publica la lectura por MQTT, Plant.Host la recibe y la guarda en la planta, la nube la sincroniza y la web o el móvil la muestran en telemetría, alertas e historial.

Backend: Cloud.Api desplegado y verificación con Docker Compose

La evidencia principal de ejecución del backend es el servicio publicado en Azure. Cloud.Api responde en https://wa-safeplant-cloudbackend-prod.azurewebsites.net y su Swagger UI desplegado permite probar los endpoints documentados en la sección 6.2.2.7. La web en Vercel y la app móvil apuntan a esa misma API.

Además, el equipo mantiene un compose.yaml para reproducir el stack completo en laboratorio: TimescaleDB, Eclipse Mosquitto, Cloud.Api y Plant.Host. Esa configuración local no sustituye al despliegue; sirve para validar MQTT, la persistencia en planta y la sincronización hacia la nube antes de publicar. Las capturas siguientes muestran ese entorno de verificación y Swagger UI de Cloud.Api con los módulos de áreas, telemetría, alertas y dispositivos.

![Backend: servicios levantados con Docker Compose](../assets/06-capitulo-vi/sprints/execution_sprint2_compose.png)

![Backend: documentación Swagger UI de Cloud.Api](../assets/06-capitulo-vi/sprints/execution_sprint2_swagger.png)

Web: aplicación del Encargado de Planta integrada con la API

La aplicación web deja de usar datos de muestra y consume Cloud.Api mediante autenticación JWT. Desde Vercel se verifican tres vistas del Encargado de Planta: telemetría ambiental en el Panel de Control, el registro de alertas con historial de telemetría, y el Control de Usuarios para la gobernanza de cuentas y roles.

Web: telemetría ambiental (Panel de Control)

![Web: telemetría ambiental — Panel de Control](../assets/06-capitulo-vi/sprints/execution_sprint2_web_dashboard.png)

Web: Alertas e historial de telemetría

![Web: Alertas e historial de telemetría](../assets/06-capitulo-vi/sprints/execution_sprint2_web_alerts.png)

Web: Control de Usuarios

![Web: Control de Usuarios — Gobernanza de Cuentas](../assets/06-capitulo-vi/sprints/execution_sprint2_web_users.png)

Mobile: aplicación del Supervisor de Seguridad

La aplicación móvil arranca en una pantalla de inicio que restaura la sesión guardada. Desde el inicio de sesión el supervisor accede a dos módulos: Seguridad, con el panel de áreas, y Configuración de planta.

Mobile: inicio de sesión

![Mobile: inicio de sesión](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_signin.jpeg)

Mobile: recuperación y restablecimiento de credenciales

![Mobile: recuperación y restablecimiento de credenciales](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_recovery.jpeg)

Mobile: panel de seguridad con el estado operativo de las áreas

![Mobile: panel de seguridad con el estado operativo de las áreas](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_home.jpeg)

Mobile: detalle del área con su última telemetría

![Mobile: detalle del área con su última telemetría](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_area_detail.jpeg)

Mobile: alertas activas

![Mobile: alertas activas](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_alerts.jpeg)

Mobile: historial corto de exposiciones

![Mobile: historial corto de exposiciones](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_exposures.jpeg)

Mobile: override manual de actuadores

![Mobile: override manual de actuadores](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_override.jpeg)

Mobile: configuración de planta y alta de áreas

![Mobile: configuración de planta y alta de áreas](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_setup.jpeg)

Mobile: configuración de umbrales

![Mobile: configuración de umbrales](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_thresholds.jpeg)

Mobile: registro e inventario de dispositivos

![Mobile: registro e inventario de dispositivos](../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_devices.jpeg)

IoT: artefacto físico de área industrial

Además de Wokwi, el equipo construyó un artefacto físico de laboratorio que representa un área industrial monitoreada. El modelo incluye tanques y tuberías de maqueta, sensor de presencia PIR, sensor de gas (CO₂), actuador tipo servo (mampara o barrera), cableado hacia el nodo y breadboard con ESP32, LED y buzzer (sirena). Ese hardware es la punta de campo del recorrido MQTT → Plant.Host → Cloud.Api → web/móvil documentado arriba.

IoT: vista general del área con tanques y sensores

![IoT: vista general del área con tanques y sensores](../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_area.jpg)

IoT: detalle de sensores PIR, gas y actuador servo

![IoT: detalle de sensores PIR, gas y actuador servo](../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_sensors.jpg)

IoT: ensamblaje del área monitoreada

![IoT: ensamblaje del área monitoreada](../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_assembly.jpg)

IoT: vista de conjunto del artefacto en mesa de trabajo

![IoT: vista de conjunto del artefacto en mesa de trabajo](../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_overview.jpg)

IoT: cableado del panel hacia el nodo

![IoT: cableado del panel hacia el nodo](../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_wiring.jpg)

IoT: nodo ESP32 en breadboard con LED y buzzer

![IoT: nodo ESP32 en breadboard con LED y buzzer](../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_node.jpg)

IoT: video del prototipo físico

La demostración en video del artefacto muestra el área de maqueta, los sensores, el actuador (servo / mampara), el nodo en breadboard y la conexión al entorno de desarrollo. Complementa las fotos anteriores y el diseño en Wokwi del Capítulo V.

**URL del video:** [SafePlant Prototipo](https://www.youtube.com/watch?v=FqdvoVivrnM)

![IoT: video SafePlant Prototipo](../assets/06-capitulo-vi/sprints/execution_sprint2_iot_prototype_video.png)


<a id="s-6-2-2-7"></a>
#### 6.2.2.7. Services Documentation Evidence for Sprint Review

Durante el Sprint 2 se documentaron los Web Services de SafePlant mediante OpenAPI y Swagger UI. Esta documentación permitió visualizar los endpoints de los bounded contexts Plant Monitoring, Safety and Actuation y Device and Edge Management, incluyendo sus métodos HTTP, rutas, parámetros, cuerpos de solicitud, códigos de respuesta y ejemplos de ejecución. Los servicios fueron validados en el entorno desplegado: el backend Cloud.Api se encuentra alojado en Azure App Service (wa-safeplant-cloudbackend-prod) y utiliza TimescaleDB sobre PostgreSQL para el registro en la nube, además del entorno local con Docker Compose (TimescaleDB, Eclipse Mosquitto, Cloud.Api y Plant.Host).

La documentación generada permite comprobar que los endpoints del Sprint 2 se encuentran disponibles y organizados por módulos funcionales. Entre ellos se incluyen los servicios de áreas y umbrales de CO₂ y ruido, telemetría y dashboard, estado operativo, alertas, exposiciones, acciones de actuadores, override remoto y credenciales de dispositivos. Desde Swagger UI se realizaron pruebas sobre las rutas expuestas, verificando la disponibilidad del API, el uso de autenticación mediante JWT en /api/v1, la clave de planta X-Plant-Key en /internal/v1 y la persistencia de información en la base desplegada. Los errores conservan el formato uniforme del Sprint 1.

URL de Swagger UI desplegado: https://wa-safeplant-cloudbackend-prod.azurewebsites.net/swagger/index.html

URL de documentación OpenAPI: https://wa-safeplant-cloudbackend-prod.azurewebsites.net/openapi/v1.json

Repositorio de Web Services: https://github.com/Macallys/safeplant-web-backend

Roles: S = Supervisor desde el canal móvil; M = Plant Manager desde el canal web.

| Endpoint | Verbo HTTP | Sintaxis de llamada | Parámetros | Response | Commit |
| :--- | :---: | :--- | :--- | :--- | :---: |
| Create area (S) | POST | `/api/v1/areas` | Header `Authorization`; Body JSON: `name`, `location` | `201 Created` con `id`, `name`, `location`. `422` `invalid_area`; `409` `area_name_duplicate`. | `616b0e0` |
| Update area (S) | PUT | `/api/v1/areas/{areaId}` | Header `Authorization`; path `areaId`; Body JSON: `name`, `location` | `200 OK` con `id`, `name`, `location`. `404` `area_not_found`; `422` `invalid_area`; `409` `area_name_duplicate`. | `616b0e0` |
| Set thresholds (S, M) | PUT | `/api/v1/areas/{areaId}/thresholds` | Header `Authorization`; path `areaId`; Body JSON: `co2LimitPpm` (entero, 1 a 50 000), `noiseLimitDb` (entero, 1 a 140) | `200 OK` con `areaId`, `co2LimitPpm`, `noiseLimitDb`. `404` `area_not_found`; `422` `co2_limit_out_of_range` o `noise_limit_out_of_range`. | `698f09a` |
| Associate device to area (S) | POST | `/api/v1/areas/{areaId}/devices` | Header `Authorization`; path `areaId`; Body JSON: `deviceId`, `kind` | `201 Created` con `id`, `areaId`, `deviceId`, `kind`. `404` `area_not_found`; `422` `invalid_device`. | `2d2b742` |
| Area setup | GET | `/api/v1/areas/{areaId}/setup` | Header `Authorization`; path `areaId` | `200 OK` con `id`, `name`, `location`, `co2LimitPpm`, `noiseLimitDb` y `devices`. `404` `area_not_found`. | `2d2b742` |
| Latest telemetry by area (S) | GET | `/api/v1/areas/{areaId}/telemetry/latest` | Header `Authorization`; path `areaId` | `200 OK` con `areaId` y las últimas lecturas `carbonDioxide`, `noise` y `presence`. `404` `area_not_found`. | `12e9f14` |
| Metrics dashboard (M) | GET | `/api/v1/metrics/dashboard` | Header `Authorization` | `200 OK` con `items`: por área, `areaId`, `name`, `co2Ppm`, `noiseDb`, `presenceState`, `severity`, `alertActive`, `highlighted`, `co2LimitPpm`, `noiseLimitDb`. | `12e9f14` |
| Area history (M) | GET | `/api/v1/areas/{areaId}/history` | Header `Authorization`; path `areaId`; query `from`, `to` (fechas ISO 8601) | `200 OK` con `carbonDioxideReadings`, `noiseReadings`, `presenceChanges`, `alerts` y `actions`. `422` `invalid_period` si `from` no es anterior a `to` o el rango supera 31 días; `404` `area_not_found`. | `12e9f14` |
| Operational status (S, M) | GET | `/api/v1/areas/operational-status` | Header `Authorization` | `200 OK` con `items`: `areaId`, `name`, `co2Ppm`, `noiseDb`, `presenceState`, `severity`, `alertActive`, `highlighted` y `actuators`. | `0250c31` |
| Operational status by area (S, M) | GET | `/api/v1/areas/{areaId}/operational-status` | Header `Authorization`; path `areaId` | `200 OK` con el estado del área. `404` `area_not_found`. | `0250c31` |
| Active alerts (S, M) | GET | `/api/v1/alerts/active` | Header `Authorization` | `200 OK` con `items`: `id`, `areaId`, `raisedAt`, `withdrawnAt`. | `5856652` |
| Area exposures (S, M) | GET | `/api/v1/areas/{areaId}/exposures` | Header `Authorization`; path `areaId` | `200 OK` con `items` de alerta. `404` `area_not_found`. | `5856652` |
| Actuator actions (S, M) | GET | `/api/v1/areas/{areaId}/actuator-actions` | Header `Authorization`; path `areaId` | `200 OK` con `items`: `id`, `areaId`, `type`, `succeeded`, `recordedAt`. `404` `area_not_found`. | `5856652` |
| Actuator override (S) | POST | `/api/v1/areas/{areaId}/actuators/override` | Header `Authorization`; path `areaId`; Body JSON: `actuatorType` y `runState` (`Extractor` o `Siren` con `On` u `Off`; `Barrier` con `Deployed` o `Retracted`) | `400` `invalid_action`; `404` `area_not_found`; `503` `edge_unreachable` si la planta no acepta la orden. Defecto: el endpoint devuelve `503` también cuando la planta responde `204`. | `5856652`, `b17cf98` |
| Issue device credential (S) | POST | `/api/v1/devices` | Header `Authorization`; Body JSON: `deviceId`, `areaId`, `kind` | `201 Created` con `deviceId`, `issuedAt`, `expiresAt`, `secret` (se entrega una sola vez). `409` `device_already_exists`; `422` `invalid_device`. | `2d2b742` |
| List devices (S) | GET | `/api/v1/devices` | Header `Authorization` | `200 OK` con `items`: `deviceId`, `areaId`, `kind`, `issuedAt`, `expiresAt`, `revokedAt`, `lastSeenAt`. | `2d2b742` |
| Revoke device (S) | POST | `/api/v1/devices/{deviceId}/revoke` | Header `Authorization`; path `deviceId` | `200 OK` con `deviceId` y `revokedAt`. `404` `device_not_found`. | `2d2b742` |
| Ingest telemetry (interno) | POST | `/internal/v1/telemetry` | Header `X-Plant-Key`; Body JSON: `deviceId`, `secret`, `measure` (`carbonDioxide`, `noise` o `presence`), `ppm`, `db`, `state`, `recordedAt` | `204 No Content`. `422` `invalid_reading`; `403` `credential_revoked` o `credential_expired`. | `2d2b742`, `b17cf98` |
| Plant sheet (interno) | GET | `/internal/v1/plant-sheet` | Header `X-Plant-Key` | `200 OK` con áreas, umbrales, dispositivos y credenciales que la planta replica. | `2d2b742` |
| Safety sync (interno) | PUT | `/internal/v1/safety` | Header `X-Plant-Key` | `204 No Content` cuando la planta sincroniza sus registros de seguridad. `422` `invalid_safety`. | `e8ef621`, `b17cf98` |
| Plant override (interno, `Plant.Host`) | POST | `/internal/v1/overrides` | Header `X-Plant-Key`; Body JSON: `areaId`, `actuatorType`, `runState` | `204 No Content` cuando la planta acepta la orden. | `b17cf98` |

Además de HTTP, la planta recibe la telemetría de los nodos por MQTT: el nodo publica en `safeplant/v1/{deviceId}/telemetry` (QoS configurado en el broker Mosquitto) y `Plant.Host` publica las órdenes a los actuadores en `safeplant/v1/actuators/{type}` con QoS 1 y el cuerpo `areaId`, `runState` y `mode` (`Auto` u `Overridden`).

**Ejemplo de interacción (Ingest telemetry, lectura de CO₂):**

```http
POST /internal/v1/telemetry
X-Plant-Key: <clave-de-la-planta>
Content-Type: application/json

{
  "deviceId": "co2-sensor-01",
  "secret": "********",
  "measure": "carbonDioxide",
  "ppm": 1200,
  "recordedAt": "2026-11-12T15:30:00Z"
}
```

```http
HTTP/1.1 204 No Content
```

Documentación OpenAPI de los servicios de SafePlant:

![Documentación OpenAPI (Swagger) de Cloud.Api — nuevos contextos](../assets/06-capitulo-vi/sprints/sprint-2-services-docs.png)

![Documentación OpenAPI (Swagger) de Cloud.Api — áreas, telemetría, alertas y dispositivos](../assets/06-capitulo-vi/sprints/sprint-2-services-docs-2.png)


<a id="s-6-2-2-8"></a>
#### 6.2.2.8. Software Deployment Evidence for Sprint Review

El despliegue en producción del backend se hace con un workflow de GitHub Actions que se dispara con cada push a main. La aplicación web App Service wa-safeplant-cloudbackend-prod corre en Azure (East US) sobre el plan asp-safeplant-lab-eus. En el entorno local, Docker Compose levanta los cuatro servicios del flujo completo. La aplicación móvil se construye y publica con el workflow build-apk.yml de App-Movil: en cada push a main se ejecutan las pruebas Flutter, se genera el APK release apuntando a Cloud.Api y se publica el release SafePlant Mobile v0.1.0 con el artefacto app-release.apk.

| Producto | Repositorio | Plataforma | URL / ubicación | Mecanismo |
| :--- | :--- | :--- | :--- | :--- |
| Backend (Cloud API) | `safeplant-web-backend` | Azure App Service (`wa-safeplant-cloudbackend-prod`) | [https://wa-safeplant-cloudbackend-prod.azurewebsites.net](https://wa-safeplant-cloudbackend-prod.azurewebsites.net) | Workflow de GitHub Actions en cada push a `main` |
| Host de planta (Plant.Host) | `safeplant-web-backend` | Docker Compose (local) | `compose.yaml` | `docker compose up` |
| Aplicación web | `safeplant-web-client` | Vercel | [https://safeplant-web-client.vercel.app](https://safeplant-web-client.vercel.app) | Despliegue automático en cada push |
| Landing page | `landing-page` | GitHub Pages | [https://macallys.github.io/landing-page/](https://macallys.github.io/landing-page/) | Publicación desde la rama `main` |
| Aplicación móvil | `App-Movil` | APK Android (`SafePlant Mobile v0.1.0`) | [Release v0.1.0 — `app-release.apk`](https://github.com/Macallys/App-Movil/releases/tag/v0.1.0) | GitHub Actions (`build-apk.yml`) en push a `main` + Release |
| Nodo IoT | Sin repositorio de firmware visible en la organización | Simulador Wokwi (sección 5.6) | [Wokwi — nodo SafePlant](https://wokwi.com/projects/477285427305212929) | Ejecución en el simulador |

![Despliegue y entorno local del Sprint 2](../assets/06-capitulo-vi/sprints/deploy-sprint2.png)

Configuración del workflow de build y release del APK

Para automatizar el despliegue móvil, se configuró el workflow Build and Release APK dentro del repositorio App-Movil de la organización Macallys. Este flujo se ejecuta ante cambios en la rama main o de forma manual mediante workflow_dispatch. La configuración prepara el entorno con Java 17 y Flutter 3.47.5, instala dependencias con flutter pub get, ejecuta la suite de pruebas, genera el APK en modo release con dart-define API_BASE_URL apuntando a Cloud.Api en Azure y publica el artefacto en GitHub Releases.

La imagen evidencia la definición del archivo build-apk.yml, donde se especifican el checkout del código, la instalación de Flutter, la ejecución de flutter test, la construcción del APK mediante flutter build apk --release y la carga del archivo app-release.apk como artefacto safeplant-android-release.

![Workflow build-apk.yml — Build and Release APK](../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-workflow.png)

Ejecución del workflow en GitHub Actions

Una vez configurado el flujo, se ejecutó el workflow desde GitHub Actions para validar que el pipeline de construcción y publicación pudiera completarse correctamente desde el repositorio móvil. Esta ejecución permite comprobar que el despliegue no depende de acciones manuales locales y que el APK puede generarse en un entorno controlado.

La imagen muestra el inicio del check asociado al workflow Build and Release APK, confirmando que GitHub detectó la ejecución del proceso de despliegue móvil sobre el commit 10b9f6a de la rama main.

![GitHub Actions — ejecución del workflow de APK](../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-actions-running.png)

Durante la ejecución se observa la preparación del entorno, la descarga de Flutter, la instalación de dependencias del proyecto y el avance del job de build. Esto evidencia que la aplicación móvil del Supervisor de Seguridad fue construida dentro de GitHub Actions y no únicamente desde un entorno local de desarrollo.

Validación del build del APK

Finalizada la ejecución, GitHub Actions reportó el estado exitoso del job de construcción. Esta validación confirma que el código fuente de la aplicación móvil compila correctamente y que el workflow puede generar el artefacto de despliegue esperado.

La imagen evidencia que el workflow build-apk.yml terminó con estado Success (6 m 17 s), después de ejecutar el job de build. Con ello se valida que el proceso automatizado queda disponible para futuras versiones de SafePlant Mobile y que el artefacto safeplant-android-release (51.1 MB) quedó disponible para descarga.

![GitHub Actions — workflow exitoso y artefacto safeplant-android-release](../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-actions-success.png)

Publicación del APK en GitHub Releases

Como resultado del workflow, se generó una release del proyecto móvil con el APK listo para descarga. Esta publicación permite distribuir la aplicación Android del Supervisor generada durante el Sprint 2 y contar con una versión identificable para revisión, instalación y pruebas académicas.

La evidencia muestra la release SafePlant Mobile v0.1.0 marcada como Latest, junto con el archivo app-release.apk como asset descargable. De esta manera, el Sprint 2 incorpora una evidencia de despliegue móvil equivalente al deployment evidence del Sprint 1, pero orientada a la generación y publicación de la aplicación Android.

Página de releases del APK: https://github.com/Macallys/App-Movil/releases

![GitHub Release — SafePlant Mobile v0.1.0 con app-release.apk](../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-release.png)

Backend — Azure App Service en ejecución

El backend Cloud.Api permanece desplegado en Azure App Service. El plan asp-safeplant-lab-eus (Linux, East US, B1) sostiene la aplicación web wa-safeplant-cloudbackend-prod, cuyo estado en el portal aparece como En ejecución y cuyo último despliegue figura como Correcto. Las métricas de CPU, memoria y datos de entrada confirman que el servicio está activo y recibe tráfico.

![Azure App Service Plan asp-safeplant-lab-eus](../assets/06-capitulo-vi/sprints/deploy-sprint2-azure-plan.png)

![Azure Web App wa-safeplant-cloudbackend-prod en ejecución](../assets/06-capitulo-vi/sprints/deploy-sprint2-azure-backend.png)

<a id="s-6-2-2-9"></a>
#### 6.2.2.9. Team Collaboration Insights during Sprint

La colaboración del Sprint 2 se midió sobre los repositorios de la organización con commits desde el 9 de octubre de 2026. Cada integrante asumió un frente de producto y un bloque del informe, de modo que el incremento —backend, web integrada, app móvil e IoT— quedó trazable en Git y en la documentación.

<table>
  <thead>
    <tr>
      <th align="left">Alumno</th>
      <th align="left">Actividad</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Encargado del desarrollo de la aplicación móvil del Supervisor de Seguridad. Implementó la sesión (inicio, cierre y recuperación de credenciales), el panel de seguridad, alertas, exposiciones, acciones, override y la configuración de planta (áreas, umbrales y dispositivos), alineando la app con el contrato de Cloud.Api. Ejecutó y documentó la suite de 296 pruebas Flutter. En el informe se encargó de 6.2.2.4 Development Evidence (móvil), 6.2.2.5 Testing Suite Evidence, 6.2.2.6 Execution Evidence (flujos móviles) y 6.2.2.8 Software Deployment Evidence (conexión del móvil con la API en Azure), además de la demo móvil del Video About-the-Product, el Final Project Keynote, el APK y las evidencias móviles del ZIP.</td>
    </tr>
    <tr>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Lideró la consolidación del Final Project Documentation Report para AV2. Actualizó el Registro de Versiones 3.x, Project Report Collaboration Insights y Student Outcome; corrigió artefactos previos y el diseño visual de la aplicación móvil (rama diseno/ui-movil). En el informe se encargó de 6.2.2.1 Sprint Planning 2, 6.2.2.2 Aspect Leaders and Collaborators, 6.2.2.3 Sprint Backlog 2, 6.2.2.9 Team Collaboration Insights during Sprint y aportó a 6.3.3 Evaluaciones según heurísticas con la revisión de diseño y hallazgos de interfaz.</td>
    </tr>
    <tr>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Encargado de la validación con usuarios. Organizó y realizó las entrevistas de validación, preparó el guion y las preguntas, y registró respuestas, hallazgos y enlaces a las grabaciones. Definió el contrato MQTT del nodo ESP32 y documentó la evidencia del circuito IoT en Wokwi. En el informe se encargó de 6.3 Validation Interviews (6.3.1 Diseño de Entrevistas, 6.3.2 Registro de Entrevistas y aporte a 6.3.3 Evaluaciones según heurísticas) y de la sección de validación del Final Project Keynote.</td>
    </tr>
    <tr>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Encargado del backend y de la integración de la aplicación web. Implementó los bounded contexts Plant Monitoring, Safety &amp; Actuation y Device &amp; Edge Management, con recepción de telemetría por MQTT, persistencia local en planta, Docker Compose y la API publicada en Azure App Service. Reemplazó los datos de muestra de la web por el consumo real de Cloud.Api. En el informe se encargó de 6.2.2.4 Development Evidence (backend), 6.2.2.6 Execution Evidence (Docker Compose), 6.2.2.7 Services Documentation Evidence (Swagger/OpenAPI) y 6.2.2.8 Software Deployment Evidence (API en Azure), además de la demo del backend en el Video About-the-Product y el Final Project Keynote.</td>
    </tr>
    <tr>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Encargado del componente IoT y del nodo de campo. Actualizó 5.1 Style Guidelines y documentó el flujo de telemetría por MQTT desde el ESP32 hacia Plant.Host y la nube. Preparó la evidencia del componente IoT en su entorno de prueba y los archivos del ZIP. En el informe se encargó de 6.2.2.4 Development Evidence (nodo y MQTT), 6.2.2.6 Execution Evidence (IoT) y de la demostración del componente IoT en el Video About-the-Product y el Final Project Keynote.</td>
    </tr>
  </tbody>
</table>

Las cifras de commits son reproducibles con `git shortlog -sn --since="2026-10-09" --all` y agrupan las identidades de Git de un mismo integrante.

| Integrante | `Report` | `landing-page` | `safeplant-web-client` | `safeplant-web-backend` | `App-Movil` | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Iglesias Pérez, Sergio Sebastián | 0 | 5 | 1 | 10 | 0 | 16 |
| Solano Armas, Angelo Héctor | 0 | 0 | 4 | 0 | 10 | 14 |
| Sanchez Gonzales, Gabriel | 1 | 0 | 5 | 0 | 7 | 13 |
| Gordillo Ramos, Santiago Alonso | 5 | 0 | 5 | 0 | 1 | 11 |
| Baldeon Vivar, Santiago Armando | 0 | 0 | 7 | 0 | 2 | 9 |
| **Total** | **6** | **5** | **22** | **10** | **20** | **63** |

Los tres compromisos propuestos en el Sprint 1 se cumplieron correctamente. El backend usa una rama feature/* por contexto y la app móvil tiene la rama diseno/ui-movil para el diseño visual. El de commits propios de todos los integrantes se cumplió.

**Repositorio Report**

![Team Collaboration Insights — Report](../assets/06-capitulo-vi/sprints/teamcollab-sprint2-report.png)

<a id="s-6-2-3"></a>
### 6.2.3. Sprint 3

Plantilla del Sprint 3: ver [`docs/sprints/sprint-03.md`](./sprints/sprint-03.md) y la sección equivalente en `informe.md`.

<a id="s-6-3"></a>
### 6.3. Validation Interviews

<a id="s-6-3-1"></a>
#### 6.3.1. Diseño de Entrevistas

En esta sección se presenta el diseño de las entrevistas de validación dirigidas a los dos segmentos objetivo de SAFEPLANT. El propósito de estas entrevistas es evaluar la experiencia de los usuarios al interactuar con las aplicaciones móvil y web, considerando la facilidad de navegación, comprensión de la información ambiental, gestión de parámetros de seguridad y utilidad de las funcionalidades implementadas.

Para ello, se establecieron preguntas de contextualización que permiten conocer el perfil de los participantes, sus responsabilidades y los procedimientos que utilizan actualmente en sus actividades. Asimismo, se definieron preguntas de validación orientadas a recoger sus percepciones sobre la solución e identificar posibles oportunidades de mejora.

Las entrevistas se organizaron en dos segmentos:

**Segmento #1: Supervisores de Seguridad Industrial**

*(Funciones: Aplicación móvil, monitoreo de condiciones ambientales, consulta de niveles de CO₂ y ruido, visualización de alertas y supervisión de zonas de riesgo).*

Este segmento está dirigido a profesionales responsables de supervisar las condiciones de seguridad dentro de las instalaciones industriales. La validación busca conocer si la aplicación móvil facilita el acceso a la información ambiental, permite comprender los indicadores presentados y ayuda a identificar oportunamente situaciones de riesgo.

**Preguntas de contextualización**

1. ¿Cuál es su cargo actual y cuántos años de experiencia tiene en el área de seguridad industrial?
2. ¿Qué herramientas o sistemas utiliza actualmente para supervisar las condiciones ambientales de una planta?
3. ¿Con qué frecuencia necesita consultar información relacionada con niveles de ruido, CO₂ u otros riesgos ambientales?

**Preguntas de validación**

1. ¿Qué tan sencillo le resultó encontrar la información de las condiciones ambientales de la planta?
2. ¿Los valores e indicadores de CO₂ y ruido fueron fáciles de comprender?
3. ¿Considera que las alertas presentadas permiten identificar rápidamente una situación de riesgo?
4. ¿La organización de las pantallas le permitió navegar sin dificultades?
5. ¿Qué información adicional necesitaría para tomar decisiones durante una emergencia?
6. ¿Considera que esta aplicación podría facilitar sus actividades de supervisión en comparación con los procedimientos que utiliza actualmente?
7. ¿Qué funcionalidades modificaría o incorporaría para mejorar su experiencia?

**Segmento #2: Encargados de Planta**

*(Funciones: Aplicación web, panel de administración, monitoreo ambiental, configuración de límites de CO₂ y ruido, consulta de registros históricos y supervisión general de las condiciones ambientales).*

Este segmento está dirigido a profesionales responsables de gestionar las operaciones y supervisar el funcionamiento de las instalaciones industriales. La validación busca evaluar si el panel web permite comprender el estado general de la planta, configurar adecuadamente los parámetros de seguridad y consultar información histórica que facilite la toma de decisiones.

**Preguntas de contextualización**

1. ¿Cuál es su cargo actual y cuántos años de experiencia tiene en la gestión de operaciones industriales?
2. ¿Qué herramientas utiliza para supervisar el funcionamiento de las instalaciones y sus condiciones ambientales?
3. ¿Cómo se realiza actualmente la configuración de parámetros de seguridad y el seguimiento de los registros ambientales?

**Preguntas de validación**

1. ¿Qué tan intuitiva le resultó la navegación por el panel de administración?
2. ¿La información presentada le permite comprender el estado general de las condiciones ambientales de la planta?
3. ¿Considera adecuada la organización de las opciones para configurar los límites de CO₂ y ruido?
4. ¿Los registros históricos resultan comprensibles y útiles para el seguimiento de las condiciones ambientales?
5. ¿La información disponible facilitaría la elaboración de reportes o la preparación de auditorías?
6. ¿Considera que SAFEPLANT podría contribuir a mejorar la gestión de seguridad ambiental de una planta industrial?
7. ¿Qué aspectos de la interfaz o de las funcionalidades considera necesario mejorar?

<a id="s-6-3-2"></a>
#### 6.3.2. Registro de Entrevistas

Para organizar la información obtenida durante las sesiones de validación, se estableció un registro individual para cada participante, considerando su cargo, experiencia laboral, sector industrial y principales observaciones sobre la solución.

Se contemplaron tres participantes por cada segmento, con perfiles diferenciados para representar distintos niveles de experiencia y responsabilidades dentro de una planta industrial.

**Entrevistas a Supervisores de Seguridad Industrial**

**Entrevistado 1: Carlos Mendoza – Supervisor de Seguridad Industrial**

Cuenta con 6 años de experiencia en el sector manufacturero. Durante la simulación, presentó una percepción positiva de la aplicación móvil, destacando que la información de CO₂ y ruido resulta sencilla de consultar y comprender. Consideró que las alertas facilitan la identificación de condiciones que requieren atención y que la centralización de las mediciones representa una ventaja frente al uso de registros manuales. Como oportunidad de mejora, propuso incorporar reportes de incidentes y un historial de alertas para facilitar el seguimiento de situaciones anteriores.

[Video de entrevistas de validación de SAFEPLANT](https://youtu.be/1rzV-8ed_O8)

**Entrevistado 2: Andrea Vilcapaza – Prevencionista de Riesgos**

Cuenta con 4 años de experiencia en el sector minero. Durante la simulación, valoró la posibilidad de consultar las condiciones ambientales por zonas y recibir alertas cuando se presentan situaciones de riesgo. Consideró que la aplicación puede facilitar las actividades de supervisión, aunque señaló la importancia de mostrar información adicional en las alertas, como la ubicación exacta del evento y recomendaciones de actuación. También sugirió mejorar la diferenciación visual de las alertas según el nivel de riesgo.

[Video de entrevistas de validación de SAFEPLANT](https://youtu.be/1rzV-8ed_O8)

**Entrevistado 3: Roberto Salazar – Supervisor HSE**

Cuenta con 12 años de experiencia en el sector de producción industrial. Durante la simulación, destacó la utilidad de disponer de indicadores ambientales y alertas desde un dispositivo móvil, especialmente para realizar supervisiones sin depender de registros físicos. Consideró que la organización de las pantallas facilita la navegación y permite acceder a la información necesaria. Como mejora, propuso incorporar reportes históricos, filtros por zonas y notificaciones más detalladas para facilitar la toma de decisiones durante una emergencia.

[Video de entrevistas de validación de SAFEPLANT](https://youtu.be/1rzV-8ed_O8)

**Entrevistas a Encargados de Planta**

**Entrevistado 4: Celine Tapia – Jefe de Planta**

Cuenta con 5 años de experiencia en la fabricación de productos plásticos. Durante la simulación, destacó que el panel de administración presenta una navegación sencilla y permite consultar los valores de CO₂ y ruido de manera organizada. Consideró que los registros históricos son útiles para identificar cambios en las condiciones ambientales y que centralizar esta información facilitaría la preparación de reportes. Como mejora, sugirió incorporar la descarga de información en formatos Excel o PDF y permitir comparaciones entre diferentes periodos.

[Video de entrevistas de validación de SAFEPLANT](https://youtu.be/1rzV-8ed_O8)

**Entrevistado 5: Ariana Curipaco – Encargada de Operaciones**

Cuenta con 5 años de experiencia en una planta de procesamiento minero. Durante la simulación, valoró la organización del panel web y la posibilidad de consultar las mediciones ambientales por zonas. Consideró que la configuración de los límites de CO₂ y ruido resulta comprensible, aunque recomendó mostrar claramente los valores establecidos y solicitar una confirmación antes de guardar modificaciones. También destacó la utilidad de incorporar filtros por fechas y zonas para facilitar la revisión de los registros históricos.

[Video de entrevistas de validación de SAFEPLANT](https://youtu.be/1rzV-8ed_O8)

**Entrevistado 6: Roberto Salazar – Gerente de Operaciones**

Cuenta con 15 años de experiencia en el sector industrial. Durante la simulación, destacó que el panel permite centralizar información importante para supervisar las condiciones ambientales de la planta. Consideró que los registros históricos pueden facilitar las evaluaciones internas y la preparación de auditorías. Como oportunidades de mejora, propuso incorporar indicadores generales por zona, reportes personalizados y diferentes niveles de acceso para los responsables de la administración del sistema.

[Video de entrevistas de validación de SAFEPLANT](https://youtu.be/1rzV-8ed_O8)

**Síntesis de las entrevistas**

A partir de las respuestas representadas en los seis guiones de simulación, se identificaron oportunidades de mejora comunes para ambas aplicaciones. En el segmento de Supervisores de Seguridad, se destacó la importancia de mejorar la información presentada en las alertas, facilitar el acceso al historial de eventos y proporcionar información adicional para la atención de emergencias.

Por otro lado, en el segmento de Encargados de Planta, se identificó la necesidad de fortalecer las funcionalidades de consulta histórica, incorporar filtros de búsqueda y facilitar la generación y exportación de reportes.

En general, las respuestas de los perfiles simulados reflejan una percepción favorable sobre la utilidad potencial de SAFEPLANT, principalmente por la centralización de las mediciones ambientales y la posibilidad de consultar información relacionada con las condiciones de seguridad de la planta. Estas observaciones constituyen insumos para orientar futuras mejoras de la solución y deberán contrastarse con entrevistas realizadas a usuarios reales.

<a id="s-6-3-3"></a>
#### 6.3.3. Evaluaciones según heurísticas

La evaluación heurística tiene como finalidad identificar posibles problemas de usabilidad en las interfaces de SAFEPLANT, considerando principios reconocidos de diseño e interacción. Para esta evaluación se toman como referencia las diez heurísticas de usabilidad de Jakob Nielsen, las cuales permiten analizar aspectos como la visibilidad del estado del sistema, la correspondencia entre el sistema y el mundo real, el control del usuario, la consistencia y la prevención de errores.

La evaluación contempla las dos interfaces de la solución: la aplicación móvil utilizada por los Supervisores de Seguridad y la aplicación web utilizada por los Encargados de Planta.

**Información general**

| Campo | Información |
|---|---|
| Carrera | Ingeniería de Software |
| Proyecto | SAFEPLANT |
| Sistema evaluado | SAFEPLANT – Aplicación móvil y aplicación web |
| Segmento 1 | Supervisores de Seguridad Industrial |
| Segmento 2 | Encargados de Planta |
| Enfoque de evaluación | Usabilidad y experiencia de usuario |
| Referencia | Diez heurísticas de usabilidad de Jakob Nielsen |

**Tareas consideradas para la evaluación**

**Aplicación móvil – Supervisor de Seguridad**

1. Consultar las condiciones ambientales de las diferentes zonas de la planta.
2. Visualizar e interpretar los niveles de CO₂ y ruido.
3. Identificar alertas relacionadas con condiciones ambientales de riesgo.
4. Navegar entre las pantallas de monitoreo y consultar información relevante.
5. Consultar información que permita realizar acciones ante una situación de emergencia.

**Aplicación web – Encargado de Planta**

1. Acceder al panel de administración y reconocer el estado general de la planta.
2. Consultar las mediciones ambientales de CO₂ y ruido.
3. Configurar los límites de seguridad establecidos para los parámetros ambientales.
4. Consultar los registros históricos de las condiciones ambientales.
5. Identificar información útil para la elaboración de reportes y el seguimiento de las condiciones de seguridad.

**Escala de severidad**

| Nivel | Descripción |
|---|---|
| 0 | No representa un problema de usabilidad. |
| 1 | Problema superficial, de impacto mínimo para el usuario. |
| 2 | Problema menor que puede dificultar ocasionalmente la interacción. |
| 3 | Problema mayor que afecta significativamente la experiencia de uso. |
| 4 | Problema crítico que impide completar una tarea o continuar utilizando la funcionalidad. |

**Heurísticas consideradas**

| N.º | Heurística | Aspecto evaluado en SAFEPLANT |
|---|---|---|
| 1 | Visibilidad del estado del sistema | Claridad de los indicadores, estados de los dispositivos y notificaciones de alertas. |
| 2 | Correspondencia entre el sistema y el mundo real | Comprensión de los términos, unidades de medida y conceptos de seguridad industrial. |
| 3 | Control y libertad del usuario | Posibilidad de regresar, cancelar acciones y corregir configuraciones. |
| 4 | Consistencia y estándares | Uniformidad de botones, iconos, colores y elementos de navegación. |
| 5 | Prevención de errores | Confirmación de cambios en los límites de CO₂ y ruido y prevención de configuraciones incorrectas. |
| 6 | Reconocimiento antes que recuerdo | Facilidad para identificar zonas, indicadores, opciones y registros sin memorizar pasos. |
| 7 | Flexibilidad y eficiencia de uso | Acceso rápido a mediciones, alertas, filtros y registros históricos. |
| 8 | Diseño estético y minimalista | Organización de la información y presentación clara de gráficos e indicadores ambientales. |
| 9 | Reconocimiento, diagnóstico y recuperación de errores | Claridad de los mensajes de error y orientación para solucionar problemas durante la interacción. |
| 10 | Ayuda y documentación | Disponibilidad de información de apoyo para comprender las funcionalidades y configuraciones. |

**Matriz de registro de problemas de usabilidad**

Los siguientes campos permiten documentar los problemas identificados durante la inspección de las interfaces. La severidad y la heurística afectada deberán asignarse a partir de observaciones verificables de cada tarea realizada.

| N.º | Problema identificado | Interfaz | Severidad | Heurística relacionada |
|---|---|---|---|---|
| 1 | Se podría mejorar la diferenciación visual de las alertas para facilitar la identificación inmediata de los niveles de riesgo y priorizar las situaciones que requieren atención. | Aplicación móvil | 2 - Menor | Visibilidad del estado del sistema |
| 2 | Sería conveniente incorporar información complementaria en las mediciones ambientales, como referencias de los valores registrados respecto a los límites establecidos, para facilitar su interpretación. | Aplicación móvil | 2 - Menor | Reconocimiento antes que recuerdo |
| 3 | La sección de configuración de parámetros podría incluir indicaciones adicionales sobre los límites de CO₂ y ruido, con el fin de reducir posibles dudas durante su modificación. | Aplicación web | 2 - Menor | Prevención de errores |
| 4 | Se podría mejorar la presentación de los registros históricos mediante opciones adicionales de filtrado y organización, facilitando la consulta de información específica para el seguimiento y la elaboración de reportes. | Aplicación web | 2 - Menor | Flexibilidad y eficiencia de uso |

**Conclusión de la evaluación**

La evaluación heurística permitirá complementar los resultados de las entrevistas mediante la identificación de posibles dificultades relacionadas con la interacción y presentación de las funcionalidades de SAFEPLANT. Mientras que las entrevistas permiten conocer las percepciones y necesidades de los usuarios, la evaluación heurística se enfoca en revisar las interfaces a partir de principios de usabilidad.

De esta manera, ambos métodos permitirán establecer oportunidades de mejora para facilitar el monitoreo de las condiciones ambientales, la identificación de situaciones de riesgo y la administración de los parámetros de seguridad industrial.

<a id="s-6-4"></a>
## 6.4. Video About-the-Product

El Video About-the-Product presenta SafePlant: el problema de exposición en planta, la propuesta IoT (sensores, actuadores y borde), y los canales del Supervisor (móvil) y del Encargado de Planta (web), cerrando con la marca SAFEPLANT y el lema «Plantas más inteligentes, equipos más seguros.»

**URL del video:** [SafePlant_Video_About_The_Product.mp4](https://drive.google.com/file/d/1kRvSzv2Fi7qz3cwPXIkiDWtbsP9iLITb/view?usp=sharing)

![Video About-the-Product — SAFEPLANT](../assets/06-capitulo-vi/video-about-the-product.png)

---

**Navegación:** [Índice](./00-student-outcome.md#s-tabla-contenidos) · Anterior: [Capítulo V](./05-capitulo-v-solution-ui-ux-design.md) · Siguiente: [Conclusiones](./07-conclusiones.md)
