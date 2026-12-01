<a id="s-6-2-3"></a>
# 6.2.3. Sprint 3

En esta sección se registra y explica el avance en términos de producto y trabajo colaborativo del Sprint 3 de SafePlant. El sprint se centró en completar el monitoreo en tiempo real de CO₂, ruido y presencia en la app móvil, la actuación automática del extractor, la sirena y las mamparas desde el nodo ESP32. También se reforzaron la seguridad y la observabilidad de la API, se completó la landing con el equipo y el formulario de contacto, y se cerraron los elementos que quedaron en To-Review en los sprints anteriores.

<a id="s-6-2-3-1"></a>
## 6.2.3.1. Sprint Planning 3

El Sprint Planning Meeting del Sprint 3 tuvo como propósito llevar SafePlant a la operación completa en planta: monitoreo en tiempo real desde la app móvil, actuación automática desde el nodo ESP32 y una comunicación segura y resiliente entre la planta y la nube. Se partió de lo que dejó el Sprint 2.

<table>
  <thead>
    <tr>
      <th align="left" colspan="2">Sprint # - Sprint 3</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left" colspan="2"><strong>Sprint Planning Background</strong></td>
    </tr>
    <tr>
      <td align="left">Date</td>
      <td align="left">20-11-2026</td>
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
      <td align="left">Solano Armas, Angelo Héctor / Gordillo Ramos, Santiago Alonso / Baldeon Vivar, Santiago Armando / Iglesias Pérez, Sergio Sebastián / Sanchez Gonzales, Gabriel</td>
    </tr>
    <tr>
      <td align="left">Sprint 2 Review Summary</td>
      <td align="left">Se entregó el backend con los cuatro bounded contexts (Identity &amp; Access, Plant Monitoring, Safety &amp; Actuation y Device &amp; Edge Management), con recepción de telemetría por MQTT y persistencia local en planta, desplegado en Azure App Service. También se entregaron la aplicación web integrada con Cloud.Api y la app móvil del Supervisor publicada como APK <code>v0.1.0</code>.
    </tr>
    <tr>
      <td align="left">Sprint 2 Retrospective Summary</td>
      <td align="left">Se cumplieron los compromisos del Sprint 1: ramas <code>feature/*</code>, revisión por Pull Request y commits propios de todos los integrantes. También se acordó versionar el firmware del ESP32 en un repositorio de la organización e integrar las ramas antes del cierre del sprint para no arrastrar trabajo en To-Review.</td>
    </tr>
    <tr>
      <td align="left" colspan="2"><strong>Sprint Goal &amp; User Stories</strong></td>
    </tr>
    <tr>
      <td align="left">Sprint 3 Goal</td>
      <td align="left">
        <strong>Our focus is on</strong> completar el monitoreo en tiempo real de CO₂, ruido y presencia en la app móvil, la actuación automática del extractor, la sirena y las mamparas desde el nodo ESP32, y la operación resiliente y segura entre la planta y la nube.<br><br>
        <strong>We believe it delivers</strong> un sistema completo que detecta la exposición del personal, actúa en planta sin depender de internet y mantiene informados a los responsables <strong>to</strong> los Supervisores de Seguridad, los Encargados de Planta y los operarios expuestos.<br><br>
        <strong>This will be confirmed when</strong> una exposición simulada a CO₂ o ruido con presencia active el actuador correspondiente con un p95 menor a 2 segundos y la alerta llegue a la app móvil. Además, las lecturas registradas durante un corte de conexión deben llegar a la nube sin pérdidas ni duplicados al restablecerse el enlace, y el override remoto debe responder correctamente cuando la planta acepta la orden.
      </td>
    </tr>
    <tr>
      <td align="left">Sprint 3 Velocity</td>
      <td align="left">138</td>
    </tr>
    <tr>
      <td align="left">Sum of Story Points</td>
      <td align="left">138 Story Points</td>
    </tr>
  </tbody>
</table>

<a id="s-6-2-3-2"></a>
## 6.2.3.2. Aspect Leaders and Collaborators

Los aspectos del Sprint 3 son los productos trabajados en la iteración: el backend, la aplicación web, la aplicación móvil, el dispositivo IoT, el despliegue y la documentación en el informe. Cada aspecto tiene un líder (L) y colaboradores (C).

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
      <td align="left">C</td>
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
      <td align="left">L</td>
      <td align="left">C</td>
      <td align="left">C</td>
    </tr>
    <tr>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">ghostrider101218</td>
      <td align="left">L</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">C</td>
    </tr>
    <tr>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">yigabriel</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">C</td>
      <td align="left">L</td>
      <td align="left">C</td>
      <td align="left">C</td>
    </tr>
  </tbody>
</table>

<a id="s-6-2-3-3"></a>
## 6.2.3.3. Sprint Backlog 3

El objetivo del Sprint 3 fue completar las historias pendientes del Product Backlog y cerrar las que quedaron en To-Review en los sprints anteriores (US06, US09, US32 y TS10). El tablero se gestionó en Trello con los estados To-do, In-Process, To-Review y Done.

**Tablero del Sprint 3:** [Sprint Backlog 3](https://trello.com/b/5Sv7SPK4/sprint-backlog-3)

![Tablero del Sprint 3 en Trello: To-do, In-Process, To-Review y Done](../../assets/06-capitulo-vi/sprints/sprint-3-trello.png)

Las user stories asignadas suman 138 story points: 17 corresponden a historias que quedaron en To-Review (US06, US09, US32 y TS10), 52 a user stories nuevas y 69 a historias técnicas. La siguiente tabla detalla los work-items de cada historia, con un mínimo de dos por historia, y las tareas complementarias de diseño, despliegue y documentación.

<table>
  <thead>
    <tr>
      <th align="left">Sprint #</th>
      <th align="left" colspan="7">Sprint 3</th>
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
      <td align="left" rowspan="2">US06</td>
      <td align="left" rowspan="2">Navigate to the operations mobile app</td>
      <td align="left">T58</td>
      <td align="left">Destino del acceso a la app móvil</td>
      <td align="left">Reemplazar el destino del botón App móvil, que apuntaba a un dominio que no resolvía, por la página de releases de <code>App-Movil</code> con el APK vigente.</td>
      <td align="left">1</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T59</td>
      <td align="left">Verificación del acceso móvil en la landing</td>
      <td align="left">Comprobar en la landing publicada en GitHub Pages el botón App móvil de la navbar, del menú colapsable y del pie de página, en escritorio y en un teléfono Android.</td>
      <td align="left">1</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US09</td>
      <td align="left" rowspan="2">Navigate to the governance and metrics web application</td>
      <td align="left">T60</td>
      <td align="left">Destino del acceso a la aplicación web</td>
      <td align="left">Apuntar el botón App web de la landing a <code>https://safeplant-web-client.vercel.app/signIn</code>, la aplicación web publicada en Vercel.</td>
      <td align="left">1</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T61</td>
      <td align="left">Verificación del recorrido landing → aplicación web</td>
      <td align="left">Probar la navegación desde la landing hasta Sign In y la redirección al dashboard después de iniciar sesión como Plant Manager.</td>
      <td align="left">1</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US03</td>
      <td align="left" rowspan="2">View the development team</td>
      <td align="left">T62</td>
      <td align="left">Sección del equipo en la landing</td>
      <td align="left">Maquetar la sección del equipo con una tarjeta por integrante (foto, nombre y rol en el proyecto), adaptada a móvil y escritorio.</td>
      <td align="left">3</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T63</td>
      <td align="left">Fotografías y reseñas del equipo</td>
      <td align="left">Reunir las fotografías y las reseñas de los cinco integrantes y optimizar las imágenes en formato WebP para no afectar la carga de la página.</td>
      <td align="left">1</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US04</td>
      <td align="left" rowspan="2">Submit contact form</td>
      <td align="left">T64</td>
      <td align="left">Formulario de contacto</td>
      <td align="left">Implementar el formulario con nombre, correo, empresa y mensaje, con validación de campos obligatorios y formato de correo en el cliente.</td>
      <td align="left">3</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T65</td>
      <td align="left">Envío del formulario</td>
      <td align="left">Conectar el formulario con un servicio externo de formularios (la landing es estática en GitHub Pages) y mostrar los mensajes de envío exitoso y de error.</td>
      <td align="left">2</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US15</td>
      <td align="left" rowspan="2">Real-time CO₂ monitoring by area</td>
      <td align="left">T66</td>
      <td align="left">Monitoreo de CO₂ por área (Flutter)</td>
      <td align="left">Implementar la pantalla con la concentración actual en ppm, el umbral configurado y el estado del área, actualizada cada 5 segundos desde <code>/api/v1/areas/{areaId}/telemetry/latest</code>.</td>
      <td align="left">6</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T67</td>
      <td align="left">Tendencia de CO₂ de los últimos 30 minutos (Flutter)</td>
      <td align="left">Agregar un gráfico de línea con la evolución del CO₂ del área, construido a partir de <code>/api/v1/areas/{areaId}/history</code>.</td>
      <td align="left">3</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US16</td>
      <td align="left" rowspan="2">Real-time noise monitoring by area</td>
      <td align="left">T68</td>
      <td align="left">Monitoreo de ruido por área (Flutter)</td>
      <td align="left">Implementar la vista del nivel de ruido en dB frente a su umbral, reutilizando el componente de lectura de la pantalla de CO₂.</td>
      <td align="left">4</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T69</td>
      <td align="left">Tendencia de ruido de los últimos 30 minutos (Flutter)</td>
      <td align="left">Reutilizar el gráfico de tendencia para mostrar la evolución del ruido del área a partir del historial.</td>
      <td align="left">2</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US17</td>
      <td align="left" rowspan="2">Personnel presence monitoring by area</td>
      <td align="left">T70</td>
      <td align="left">Presencia en la última telemetría (backend)</td>
      <td align="left">Incluir en <code>/api/v1/areas/{areaId}/telemetry/latest</code> el último estado del sensor PIR del área y la hora de la última detección.</td>
      <td align="left">3</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T71</td>
      <td align="left">Indicador de presencia (Flutter)</td>
      <td align="left">Mostrar en el detalle del área si hay personal presente y desde qué hora, con un indicador visible junto a las lecturas ambientales.</td>
      <td align="left">3</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US19</td>
      <td align="left" rowspan="2">View environmental status by industrial areas</td>
      <td align="left">T72</td>
      <td align="left">Clasificación del estado ambiental (backend)</td>
      <td align="left">Calcular para cada área el estado Normal, Precaución (desde el 80 % del umbral) o Crítico, y exponerlo en <code>/api/v1/areas/operational-status</code>.</td>
      <td align="left">4</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T73</td>
      <td align="left">Listado de áreas por estado (Flutter)</td>
      <td align="left">Mostrar las áreas como tarjetas con color según su estado ambiental, ordenadas de la más crítica a la más estable.</td>
      <td align="left">4</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US24</td>
      <td align="left" rowspan="2">Correlate personnel presence with CO₂ levels</td>
      <td align="left">T74</td>
      <td align="left">Alerta correlacionada de presencia y CO₂</td>
      <td align="left">Generar la alerta de exposición solo cuando coinciden presencia de personal y exceso de CO₂, incluyendo ambos valores en el detalle de la alerta.</td>
      <td align="left">3</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T75</td>
      <td align="left">Detalle de la alerta correlacionada (Flutter)</td>
      <td align="left">Mostrar en el detalle de la alerta la concentración de CO₂ y el estado de presencia que la originaron, con la hora de cada lectura.</td>
      <td align="left">2</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US25</td>
      <td align="left" rowspan="2">Classify exposure severity by area</td>
      <td align="left">T76</td>
      <td align="left">Severidad de exposición en el dominio</td>
      <td align="left">Extender la política de exposición de Safety &amp; Actuation para clasificar la severidad (baja, media o alta) según la presencia y el porcentaje de exceso sobre el umbral.</td>
      <td align="left">5</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T77</td>
      <td align="left">Severidad por área en la app (Flutter)</td>
      <td align="left">Mostrar la severidad de exposición en el panel de seguridad y en el detalle del área, con el valor que la originó.</td>
      <td align="left">4</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US29</td>
      <td align="left" rowspan="2">Automatic air extractor activation for CO₂</td>
      <td align="left">T78</td>
      <td align="left">Firmware ESP32: control del extractor</td>
      <td align="left">Leer el sensor MQ-2 y encender el relé del extractor cuando la concentración estimada alcanza el umbral de CO₂ del área. El umbral llega desde la app por el puente USB (<code>@THR</code>) y se guarda en la memoria flash. El código se versiona en el repositorio <code>embedded-application</code> de la organización.</td>
      <td align="left">5</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T79</td>
      <td align="left">Regla de encendido y apagado del extractor</td>
      <td align="left">Implementar en Plant.Host el encendido al superar el umbral de CO₂ y el apagado al bajar del 90 % del umbral, para evitar que el relé conmute en exceso.</td>
      <td align="left">4</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US30</td>
      <td align="left" rowspan="2">Preventive siren activation for hazardous exposure</td>
      <td align="left">T80</td>
      <td align="left">Firmware ESP32: alarma del área</td>
      <td align="left">Activar la alarma (buzzer a 1 kHz) ante exceso de CO₂ o de ruido con personal detectado por el PIR y apagarla al normalizarse el área. Aceptar la orden manual <code>@CMD Siren On|Off</code> que reenvía el puente.</td>
      <td align="left">3</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T81</td>
      <td align="left">Regla de activación de la sirena</td>
      <td align="left">Implementar en Plant.Host la activación de la sirena ante exposición a CO₂ o ruido con presencia, y su apagado cuando el área se normaliza.</td>
      <td align="left">2</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US31</td>
      <td align="left" rowspan="2">Deploy acoustic barriers for noise exposure</td>
      <td align="left">T82</td>
      <td align="left">Firmware ESP32: servomotores de las mamparas</td>
      <td align="left">Mover el servomotor de las mamparas: cerrarlas (90°) ante exceso sin personal y mantenerlas abiertas (0°) cuando hay personal. Aceptar la orden manual <code>@CMD Barrier Deployed|Retracted</code> que reenvía el puente.</td>
      <td align="left">5</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T83</td>
      <td align="left">Regla de despliegue de mamparas</td>
      <td align="left">Implementar en Plant.Host el despliegue cuando hay ruido excesivo con presencia y la retracción cuando el área vuelve a su nivel normal, con sus pruebas unitarias.</td>
      <td align="left">3</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US32</td>
      <td align="left" rowspan="2">Remote manual actuator override in emergency</td>
      <td align="left">T84</td>
      <td align="left">Estado del actuador tras el override (Flutter)</td>
      <td align="left">Refrescar el estado del actuador en la pantalla de override al recibir la respuesta e informar al supervisor si la orden se aplicó.</td>
      <td align="left">2</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T85</td>
      <td align="left">Prueba del override desde el APK</td>
      <td align="left">Probar el override del extractor, la sirena y las mamparas desde el APK contra Cloud.Api en Azure, con la planta levantada en Docker Compose.</td>
      <td align="left">2</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US34</td>
      <td align="left" rowspan="2">Physical alarm notification to the exposed operator</td>
      <td align="left">T86</td>
      <td align="left">Firmware ESP32: alarma de evacuación</td>
      <td align="left">Cuando el exceso de CO₂ o de ruido ocurre con personal presente, encender la alarma física y abrir las mamparas para que el operador evacúe el área. Sin personal, la alarma queda apagada.</td>
      <td align="left">2</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T87</td>
      <td align="left">Prueba de la alarma en Wokwi</td>
      <td align="left">Simular en el circuito de Wokwi exposiciones a CO₂ y a ruido con presencia, y verificar que la sirena y el buzzer se activan y se apagan al normalizarse el área.</td>
      <td align="left">3</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US35</td>
      <td align="left" rowspan="2">Update system configuration parameters</td>
      <td align="left">T88</td>
      <td align="left">Configuración aplicada en la app (Flutter)</td>
      <td align="left">Mostrar en la vista de configuración del área la fecha de la última actualización y si la planta ya aplicó los nuevos parámetros.</td>
      <td align="left">3</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T89</td>
      <td align="left">Confirmación de cambios de configuración (Flutter)</td>
      <td align="left">Mostrar un resumen de los parámetros modificados antes de guardarlos y los errores devueltos por Cloud.Api si el cambio es rechazado.</td>
      <td align="left">2</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">US36</td>
      <td align="left" rowspan="2">Mobile app and web application compatibility</td>
      <td align="left">T90</td>
      <td align="left">Compatibilidad de la aplicación web</td>
      <td align="left">Probar la aplicación web en Chrome, Edge, Firefox y Safari en sus versiones actuales y corregir los estilos que se rompen.</td>
      <td align="left">3</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T91</td>
      <td align="left">Compatibilidad de la app móvil</td>
      <td align="left">Probar el APK en emuladores Android 11 a 15 y la app en el simulador de iOS, y ajustar los layouts en pantallas pequeñas.</td>
      <td align="left">4</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS02</td>
      <td align="left" rowspan="2">Secure authentication and TLS channel for devices and sessions</td>
      <td align="left">T92</td>
      <td align="left">Credenciales por dispositivo en el broker</td>
      <td align="left">Configurar Mosquitto con usuario y contraseña por dispositivo y una ACL que limita cada nodo a sus propios tópicos.</td>
      <td align="left">4</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T93</td>
      <td align="left">TLS en el broker y HTTPS en la API</td>
      <td align="left">Habilitar el listener TLS del broker (puerto 8883) y forzar HTTPS con redirección y HSTS en Cloud.Api.</td>
      <td align="left">4</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS04</td>
      <td align="left" rowspan="2">Asynchronous synchronization of local data to the cloud</td>
      <td align="left">T94</td>
      <td align="left">Cola de sincronización en SQLite</td>
      <td align="left">Marcar en SQLite las lecturas y eventos pendientes de envío y enviarlos a la nube cuando vuelve la conexión, en el orden en que se registraron.</td>
      <td align="left">6</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T95</td>
      <td align="left">Prueba de corte de conexión</td>
      <td align="left">Con Docker Compose, detener Cloud.Api, generar lecturas en planta, volver a levantarlo y verificar que todas llegan a la nube sin pérdidas ni duplicados.</td>
      <td align="left">3</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS05</td>
      <td align="left" rowspan="2">OTA remote update distribution service</td>
      <td align="left">T96</td>
      <td align="left">Publicación de firmware en la nube</td>
      <td align="left">Implementar la carga de un binario de firmware con su versión y hash SHA-256, y la consulta de la última versión disponible por tipo de dispositivo.</td>
      <td align="left">5</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T97</td>
      <td align="left">Actualización OTA en el ESP32</td>
      <td align="left">Descargar la nueva versión desde el nodo, verificar el hash antes de instalarla y reiniciar con el firmware actualizado.</td>
      <td align="left">5</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS10</td>
      <td align="left" rowspan="2">API endpoint for remote actuator override</td>
      <td align="left">T98</td>
      <td align="left">Corrección de la respuesta del override</td>
      <td align="left">Corregir el manejo de la respuesta de <code>/internal/v1/overrides</code> para que el endpoint devuelva <code>202</code> cuando la planta acepta la orden y <code>503</code> solo cuando no responde.</td>
      <td align="left">3</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T99</td>
      <td align="left">Pruebas del override aceptado</td>
      <td align="left">Agregar a <code>OverrideServiceTests</code> el caso de orden aceptada por la planta y el de planta sin respuesta, verificando el código devuelto en cada uno.</td>
      <td align="left">2</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS11</td>
      <td align="left" rowspan="2">Telemetry JSON schema validation</td>
      <td align="left">T100</td>
      <td align="left">Validación del esquema en Cloud.Api</td>
      <td align="left">Validar los campos obligatorios, tipos y rangos de cada lectura en la ingestión y rechazar con <code>400</code> las que no cumplen.</td>
      <td align="left">2</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T101</td>
      <td align="left">Validación del esquema en Plant.Host</td>
      <td align="left">Descartar en el worker MQTT los mensajes con formato inválido antes de guardarlos en SQLite y registrar el motivo en el log.</td>
      <td align="left">2</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS12</td>
      <td align="left" rowspan="2">Idempotency for telemetry ingestion</td>
      <td align="left">T102</td>
      <td align="left">Ingestión idempotente</td>
      <td align="left">Evitar lecturas duplicadas por reintentos con una clave única por dispositivo y <code>recordedAt</code>; una lectura repetida responde sin volver a insertarse.</td>
      <td align="left">4</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T103</td>
      <td align="left">Pruebas de lecturas duplicadas</td>
      <td align="left">Escribir pruebas que envían la misma lectura dos veces y verifican que solo se guarda una.</td>
      <td align="left">2</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS13</td>
      <td align="left" rowspan="2">Rate limiting on ingestion endpoints</td>
      <td align="left">T104</td>
      <td align="left">Límite de solicitudes en la ingestión</td>
      <td align="left">Configurar el rate limiter de ASP.NET Core por clave de planta en los endpoints de ingestión, respondiendo <code>429</code> al superar el límite.</td>
      <td align="left">3</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T105</td>
      <td align="left">Prueba de ráfagas de solicitudes</td>
      <td align="left">Enviar ráfagas de lecturas con un script y verificar que la API responde <code>429</code> al superar el límite y vuelve a aceptar al terminar la ventana.</td>
      <td align="left">2</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS14</td>
      <td align="left" rowspan="2">API and Gateway health checks</td>
      <td align="left">T106</td>
      <td align="left">Health checks de la API y de la planta</td>
      <td align="left">Exponer <code>/health</code> en Cloud.Api (base de datos) y en Plant.Host (broker MQTT y SQLite).</td>
      <td align="left">3</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T107</td>
      <td align="left">Health check antes de sincronizar</td>
      <td align="left">Hacer que Plant.Host consulte <code>/health</code> de Cloud.Api antes de reanudar el envío de la cola local.</td>
      <td align="left">2</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS15</td>
      <td align="left" rowspan="2">Retry queue with exponential backoff</td>
      <td align="left">T108</td>
      <td align="left">Reintentos con backoff exponencial</td>
      <td align="left">Reintentar los envíos fallidos con esperas crecientes (1 s, 2 s, 4 s… hasta 5 minutos) y variación aleatoria para no saturar la API al reconectar.</td>
      <td align="left">3</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T109</td>
      <td align="left">Pruebas de los reintentos</td>
      <td align="left">Escribir pruebas unitarias que verifican la secuencia de esperas, el tope de 5 minutos y que un envío exitoso detiene los reintentos.</td>
      <td align="left">2</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS16</td>
      <td align="left" rowspan="2">Circuit breaker toward the cloud API</td>
      <td align="left">T110</td>
      <td align="left">Circuit breaker hacia Cloud.Api</td>
      <td align="left">Abrir el circuito después de 5 fallos seguidos durante 60 segundos y, mientras está abierto, guardar los envíos en la cola local en lugar de llamar a la API.</td>
      <td align="left">3</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T111</td>
      <td align="left">Pruebas del circuit breaker</td>
      <td align="left">Escribir pruebas unitarias de los estados cerrado, abierto y semiabierto, y del paso de los envíos a la cola local.</td>
      <td align="left">2</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS17</td>
      <td align="left" rowspan="2">Threshold and configuration sync to the Gateway</td>
      <td align="left">T112</td>
      <td align="left">Configuración vigente para la planta</td>
      <td align="left">Exponer en Cloud.Api la configuración vigente de áreas y umbrales para Plant.Host, protegida con la cabecera <code>X-Plant-Key</code>.</td>
      <td align="left">3</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T113</td>
      <td align="left">Sincronización periódica en Plant.Host</td>
      <td align="left">Consultar la configuración cada minuto, guardarla en SQLite y aplicarla al motor de reglas local sin reiniciar el servicio.</td>
      <td align="left">3</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS18</td>
      <td align="left" rowspan="2">API request auditing</td>
      <td align="left">T114</td>
      <td align="left">Auditoría de solicitudes autenticadas</td>
      <td align="left">Registrar en una tabla de auditoría el usuario, la ruta, el método, el código de respuesta y la hora de cada solicitud autenticada.</td>
      <td align="left">4</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T115</td>
      <td align="left">Consulta de la auditoría</td>
      <td align="left">Implementar un endpoint de consulta de la auditoría, restringido al Plant Manager, con filtros por usuario y rango de fechas.</td>
      <td align="left">3</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS19</td>
      <td align="left" rowspan="2">ESP32 heartbeat and disconnect detection</td>
      <td align="left">T116</td>
      <td align="left">Enlace de vida entre el puente y el ESP32</td>
      <td align="left">Enviar <code>@PING</code> desde el puente y responder <code>@PONG</code> en el nodo. Si el puente deja de comunicarse por 60 segundos, el ESP32 suelta los overrides y vuelve a la lógica automática con los últimos umbrales guardados.</td>
      <td align="left">2</td>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T117</td>
      <td align="left">Detección de desconexión en Plant.Host</td>
      <td align="left">Marcar como no disponible el dispositivo que pasa 90 segundos sin reportar y reflejarlo en el inventario de dispositivos.</td>
      <td align="left">3</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS22</td>
      <td align="left" rowspan="2">Batch telemetry ingestion</td>
      <td align="left">T118</td>
      <td align="left">Ingestión de telemetría por lotes</td>
      <td align="left">Implementar <code>POST /internal/v1/telemetry/batch</code>, que recibe hasta 500 lecturas por solicitud y responde cuáles fueron aceptadas.</td>
      <td align="left">4</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T119</td>
      <td align="left">Envío por lotes desde Plant.Host</td>
      <td align="left">Agrupar las lecturas pendientes de la cola local en lotes de hasta 500 al sincronizar después de un corte.</td>
      <td align="left">2</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS24</td>
      <td align="left" rowspan="2">Near real-time alert stream to mobile clients</td>
      <td align="left">T120</td>
      <td align="left">Canal de alertas en tiempo real</td>
      <td align="left">Publicar las alertas nuevas mediante un hub de SignalR autenticado con el JWT del supervisor.</td>
      <td align="left">4</td>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T121</td>
      <td align="left">Suscripción a alertas en la app (Flutter)</td>
      <td align="left">Conectar la pantalla de alertas al hub y volver a la consulta periódica cuando la conexión en tiempo real no está disponible.</td>
      <td align="left">4</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS26</td>
      <td align="left" rowspan="2">Local response-time SLA for actuator commands</td>
      <td align="left">T122</td>
      <td align="left">Medición del tiempo de respuesta local</td>
      <td align="left">Registrar en Plant.Host el tiempo entre la lectura que origina la alerta y el comando aplicado por el actuador.</td>
      <td align="left">3</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T123</td>
      <td align="left">Prueba del p95 de actuación</td>
      <td align="left">Ejecutar 200 eventos de exposición en Wokwi y Docker Compose, calcular el p95 y comprobar que queda por debajo de 2 segundos.</td>
      <td align="left">2</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">TS27</td>
      <td align="left" rowspan="2">Availability target and controlled degradation of API and channels</td>
      <td align="left">T124</td>
      <td align="left">Monitoreo de disponibilidad de la API</td>
      <td align="left">Configurar en Azure una prueba de disponibilidad cada 5 minutos sobre <code>/health</code> y una alerta cuando falla.</td>
      <td align="left">3</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T125</td>
      <td align="left">Degradación controlada en las aplicaciones</td>
      <td align="left">Mostrar en la app móvil y en la web un aviso de conexión perdida junto con los últimos datos recibidos, en lugar de una pantalla de error.</td>
      <td align="left">4</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">—</td>
      <td align="left">Diseño visual de la app móvil</td>
      <td align="left">T126</td>
      <td align="left">Integración de la rama de diseño</td>
      <td align="left">Integrar la rama <code>diseno/ui-movil</code> a <code>main</code> mediante Pull Request, resolver conflictos y actualizar las pruebas de widgets afectadas.</td>
      <td align="left">3</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">—</td>
      <td align="left">Despliegue del Sprint 3</td>
      <td align="left">T127</td>
      <td align="left">Publicación de las versiones finales</td>
      <td align="left">Publicar el APK <code>v0.2.0</code> en GitHub Releases y verificar los despliegues de Cloud.Api en Azure, la aplicación web en Vercel y la landing en GitHub Pages.</td>
      <td align="left">2</td>
      <td align="left">Solano Armas, Angelo Héctor</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left" rowspan="2">—</td>
      <td align="left" rowspan="2">Documentación del informe</td>
      <td align="left">T128</td>
      <td align="left">Sprint 3 en el informe</td>
      <td align="left">Documentar el Sprint 3: planning, backlog, evidencias de desarrollo, pruebas, ejecución, servicios, despliegue y colaboración.</td>
      <td align="left">5</td>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Done</td>
    </tr>
    <tr>
      <td align="left">T129</td>
      <td align="left">Cierre del informe final</td>
      <td align="left">Actualizar conclusiones, bibliografía y anexos con los resultados del Sprint 3.</td>
      <td align="left">4</td>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Done</td>
    </tr>
  </tbody>
</table>

<a id="s-6-2-3-4"></a>
## 6.2.3.4. Development Evidence for Sprint Review

Durante el Sprint 3 se versionó el firmware del nodo ESP32 en el nuevo repositorio "embedded-application", junto con el puente USB ⇄ MQTT que lo conecta con Plant.Host y la nube, los scripts de arranque y el registro de pruebas. En "safeplant-web-backend" se agregaron las pruebas unitarias de dominio y de aplicación, entre ellas las del override, y los diagramas de clases de los cuatro bounded contexts. En "safeplant-web-client" se enrutó la API a través de Vercel, en "App-Movil" se automatizó la compilación y publicación del APK, y en "landing-page" se corrigieron los accesos a las aplicaciones.

**Repositorios de producto**

| Repository | Branch | Commit Id | Commit Message | Commit Message Body | Committed on (Date) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Macallys/embedded-application | main | [https://github.com/Macallys/embedded-application/commit/266ab765a88e8b0629bc9d04c11c1cdd16e6a3d6](https://github.com/Macallys/embedded-application/commit/266ab765a88e8b0629bc9d04c11c1cdd16e6a3d6) | feat: add embedded app run | - | 2026-11-29 |
| Macallys/safeplant-web-backend | develop | [https://github.com/Macallys/safeplant-web-backend/commit/6f3b5f193c84036b5601f9ec5199f9e87fdf9a75](https://github.com/Macallys/safeplant-web-backend/commit/6f3b5f193c84036b5601f9ec5199f9e87fdf9a75) | feacture: test | - | 2026-11-14 |
| Macallys/safeplant-web-backend | develop | [https://github.com/Macallys/safeplant-web-backend/commit/1e5a6b0b4421cc35348f10964e0da8d6333aef9a](https://github.com/Macallys/safeplant-web-backend/commit/1e5a6b0b4421cc35348f10964e0da8d6333aef9a) | chore: class siagrams | - | 2026-11-14 |
| Macallys/safeplant-web-backend | develop | [https://github.com/Macallys/safeplant-web-backend/commit/3721503a8e63128a0c2d6f5e2dc8a1d10dbf13fd](https://github.com/Macallys/safeplant-web-backend/commit/3721503a8e63128a0c2d6f5e2dc8a1d10dbf13fd) | Merge branch 'develop' of github.com:Macallys/safeplant-web-backend into develop | - | 2026-11-14 |
| Macallys/safeplant-web-client | main | [https://github.com/Macallys/safeplant-web-client/commit/026178abb556d020949a6f9caeb809e2a4156261](https://github.com/Macallys/safeplant-web-client/commit/026178abb556d020949a6f9caeb809e2a4156261) | Route SafePlant web API requests to Azure | - | 2026-11-14 |
| Macallys/safeplant-web-client | main | [https://github.com/Macallys/safeplant-web-client/commit/993cac103ea6b840918a73beeb02faee1a44f60c](https://github.com/Macallys/safeplant-web-client/commit/993cac103ea6b840918a73beeb02faee1a44f60c) | Keep API requests out of the SPA fallback | - | 2026-11-14 |
| Macallys/App-Movil | main | [https://github.com/Macallys/App-Movil/commit/10b9f6a77fd383b4663e85be1babac7066082d28](https://github.com/Macallys/App-Movil/commit/10b9f6a77fd383b4663e85be1babac7066082d28) | Add Android APK build and release workflow | - | 2026-11-14 |
| Macallys/landing-page | main | [https://github.com/Macallys/landing-page/commit/c9332796dbb9c8dbe018afb30c25e7bddb1118da](https://github.com/Macallys/landing-page/commit/c9332796dbb9c8dbe018afb30c25e7bddb1118da) | Add files via upload | - | 2026-11-14 |
| Macallys/landing-page | main | [https://github.com/Macallys/landing-page/commit/815789010d49877749747ce4e1bbd434c4aa8080](https://github.com/Macallys/landing-page/commit/815789010d49877749747ce4e1bbd434c4aa8080) | Add files via upload | - | 2026-11-14 |

**Repositorio del informe (Reporte)**

| Repository | Branch | Commit Id | Commit Message | Commit Message Body | Committed on (Date) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Macallys/Report | develop | [https://github.com/Macallys/Report/commit/c67a43188f3e113c909577adc34cb206c8ba68b8](https://github.com/Macallys/Report/commit/c67a43188f3e113c909577adc34cb206c8ba68b8) | docs : Sprint 2 | - | 2026-11-27 |
| Macallys/Report | develop | [https://github.com/Macallys/Report/commit/0757a32089710d30b6979f60ae86279f9334adcc](https://github.com/Macallys/Report/commit/0757a32089710d30b6979f60ae86279f9334adcc) | docs: Implement code changes to enhance functionality and improve performance | - | 2026-11-29 |


**Trazabilidad por User Story**

| User Story | Tarea | Commits | Estado |
| :--- | :--- | :--- | :---: |
| US06 Navigate to the operations mobile app | T58, T59 | `c933279`, `8157890` | Done |
| US09 Navigate to the governance and metrics web application | T60, T61 | `c933279`, `8157890` | Done |
| US29 Automatic air extractor activation for CO₂ | T78 | `266ab76` | Done |
| US30 Preventive siren activation for hazardous exposure | T80 | `266ab76` | Done |
| US31 Deploy acoustic barriers for noise exposure | T82 | `266ab76` | Done |
| US34 Physical alarm notification to the exposed operator | T86 | `266ab76` | Done |
| TS10 API endpoint for remote actuator override | T98, T99 | `6f3b5f1` | Done |
| TS17 Threshold and configuration sync to the Gateway | T112, T113 | `3721503`, `266ab76` | Done |
| TS19 ESP32 heartbeat and disconnect detection | T116 | `266ab76` | Done |
| — Despliegue del Sprint 3 | T127 | `10b9f6a`, `026178a`, `993cac1` | Done |
| — Documentación del informe | T128 | `1e5a6b0`, `c67a431`, `0757a32` | Done |

**Capturas de commits y artefactos (Development Evidence)**

App-Movil — workflow de build y release del APK (`10b9f6a`)

![App-Movil: workflow Build & Release APK](../../assets/06-capitulo-vi/sprints/dev_sprint3_app_movil_apk_workflow.png)

Backend — Unit Tests de aplicación (`AreaServiceTests` y suite relacionada)

![Backend: Unit Tests SafePlant.UnitTests](../../assets/06-capitulo-vi/sprints/dev_sprint3_backend_unit_tests.png)

Backend — diagramas de clases de dominio (`1e5a6b0`)

![Backend: diagramas PlantUML de bounded contexts](../../assets/06-capitulo-vi/sprints/dev_sprint3_backend_class_diagrams.png)

Web client — enrutamiento de la API hacia Azure vía Vercel (`026178a`)

![Web: vercel.json y environment hacia Cloud.Api](../../assets/06-capitulo-vi/sprints/dev_sprint3_web_vercel_api.png)

Embedded — firmware ESP32, puente USB⇄MQTT y Docker (`266ab76`)

![Embedded: LEEME y arquitectura ESP32 → Cloud.Api](../../assets/06-capitulo-vi/sprints/dev_sprint3_embedded_app.png)

Landing — accesos corregidos a la app web en Vercel (`c933279`)

![Landing: enlaces App web hacia Vercel](../../assets/06-capitulo-vi/sprints/dev_sprint3_landing_links.png)

App-Movil — release SafePlant Mobile v0.1.0 (APK)

![App-Movil: GitHub Release v0.1.0 con app-release.apk](../../assets/06-capitulo-vi/sprints/dev_sprint3_mobile_release.png)

**Evidencia móvil (App-Movil) — pantallas del Sprint 3**

Mobile: inicio de sesión

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_signin.png" alt="Mobile: inicio de sesión" width="320"></p>

Mobile: recuperación de acceso

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_recovery.png" alt="Mobile: recuperación de acceso" width="320"></p>

Mobile: panel de seguridad — estado operativo

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_home.png" alt="Mobile: panel de seguridad — estado operativo" width="320"></p>

Mobile: detalle del área — últimas lecturas

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_area_detail.png" alt="Mobile: detalle del área — últimas lecturas" width="320"></p>

Mobile: alertas activas

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_alerts.png" alt="Mobile: alertas activas" width="320"></p>

Mobile: historial corto de exposiciones

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_exposures.png" alt="Mobile: historial corto de exposiciones" width="320"></p>

Mobile: override manual de actuadores

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_override.png" alt="Mobile: override manual de actuadores" width="320"></p>

Mobile: inventario de dispositivos

<p align="center"><img src="../../assets/06-capitulo-vi/sprints/execution_sprint3_mobile_devices.png" alt="Mobile: inventario de dispositivos" width="320"></p>

<a id="s-6-2-3-5"></a>
## 6.2.3.5. Testing Suite Evidence for Sprint Review

En el Sprint 3 se ejecutaron las suites automatizadas de backend (xUnit en `SafePlant.UnitTests`), frontend (Vitest / Angular en `safeplant-web-client`) y móvil (Flutter en `App-Movil`). Los tres runners cerraron en verde: **48** pruebas de backend, **64** de frontend y **297** de móvil.

**Pruebas de Backend realizadas**

Se ejecutó `dotnet test` sobre el proyecto `tests/SafePlant.UnitTests` (xUnit.net VSTest Adapter). La suite cubre servicios de aplicación con Moq y FluentAssertions (`AreaServiceTests`, `OverrideServiceTests`, `SignInServiceTests`, `ThresholdServiceTests`, entre otros).

- **Comando:** `dotnet test`
- **Resultado:** 48 total · 48 passed · 0 failed · 0 skipped
- **Duración de la suite:** 1,1 s (compilación y ejecución completa ~6–13 s)

![Testing Backend — Sprint 3](../../assets/06-capitulo-vi/sprints/testing_sprint3_backend.png)

**Pruebas de Frontend realizadas**

Se ejecutó la suite de especificaciones `.spec.ts` de `safeplant-web-client` (auth, accounts, metrics, core y rutas). El runner reportó 15 archivos de prueba y 64 casos, todos en verde.

- **Comando:** suite de tests del frontend (`ng test` / Vitest del proyecto)
- **Resultado:** 15 test files passed · 64 tests passed · 0 failed
- **Duración:** 2,88 s

![Testing Frontend — Sprint 3](../../assets/06-capitulo-vi/sprints/testing_sprint3_frontend.png)

**Pruebas de Mobile realizadas**

Se ejecutó `flutter test --reporter expanded` en `App-Movil`. La suite incluye manifiestos Android, router, shell, plant setup (áreas, umbrales, dispositivos), credenciales y widgets de sesión.

- **Comando:** `flutter test --reporter expanded`
- **Resultado:** All tests passed — 297 casos en verde
- **Estado:** 0 failed

![Testing Mobile — Sprint 3](../../assets/06-capitulo-vi/sprints/testing_sprint3_mobile.png)

<a id="s-6-2-3-6"></a>
## 6.2.3.6. Execution Evidence for Sprint Review

Al cierre del Sprint 3 se verificó la ejecución de los cuatro productos desplegados de SafePlant (landing page, backend, aplicación web y aplicación móvil) y del artefacto IoT de laboratorio. La landing page en GitHub Pages ya enlaza directamente con las aplicaciones. La aplicación móvil del Supervisor se publica como APK (SafePlant Mobile v0.1.0). El backend Cloud.Api corre en Azure App Service (wa-safeplant-cloudbackend-prod). La aplicación web del Encargado de Planta está en Vercel y consume esa API con sesión autenticada. El recorrido del dato queda así: el nodo físico publica la lectura por MQTT, Plant.Host la recibe y la guarda en la planta, la nube la sincroniza y la web o el móvil la muestran en telemetría, alertas e historial.

Landing page: accesos a las aplicaciones

La landing page publicada en GitHub Pages presenta el propósito de SafePlant, el monitoreo en tiempo real, la respuesta automática, los beneficios y la arquitectura técnica. En este sprint se corrigieron sus accesos a las aplicaciones, que antes apuntaban a un dominio que no resolvía. El botón App móvil descarga el APK SafePlant Mobile v0.1.0 publicado en GitHub Releases. Los botones App web y Conocer el sistema llevan al inicio de sesión de la aplicación web en Vercel. Los accesos aparecen en la navbar de escritorio, en el menú colapsable para móvil y en la sección final de la página.

**URL de la landing page:** [https://macallys.github.io/landing-page/](https://macallys.github.io/landing-page/)

![Landing page: navbar con los accesos App móvil y App web](../../assets/06-capitulo-vi/sprints/landing.png)

| Acceso | Ubicación en la landing | Destino |
| :--- | :--- | :--- |
| App móvil | Navbar (escritorio y menú móvil) | [https://github.com/Macallys/App-Movil/releases/download/v0.1.0/app-release.apk](https://github.com/Macallys/App-Movil/releases/download/v0.1.0/app-release.apk) |
| App web | Navbar (escritorio y menú móvil) | [https://safeplant-web-client.vercel.app/signIn](https://safeplant-web-client.vercel.app/signIn) |


Backend: 

La evidencia principal de ejecución del backend es el servicio publicado en Azure. Cloud.Api responde en [https://wa-safeplant-cloudbackend-prod.azurewebsites.net](https://wa-safeplant-cloudbackend-prod.azurewebsites.net) y su Swagger UI desplegado permite probar los endpoints documentados en la sección 6.2.3.7. La web en Vercel y la app móvil apuntan a esa misma API.

Además, el equipo mantiene un compose.yaml para reproducir el stack completo en laboratorio: TimescaleDB, Eclipse Mosquitto, Cloud.Api y Plant.Host. Esa configuración local no sustituye al despliegue; sirve para validar MQTT, la persistencia en planta y la sincronización hacia la nube antes de publicar. Las capturas siguientes muestran ese entorno de verificación y Swagger UI de Cloud.Api con los módulos de áreas, telemetría, alertas y dispositivos.

![Backend: servicios levantados con Docker Compose](../../assets/06-capitulo-vi/sprints/execution_sprint2_compose.png)

![Backend: documentación Swagger UI de Cloud.Api](../../assets/06-capitulo-vi/sprints/execution_sprint2_swagger.png)

Web: aplicación del Encargado de Planta integrada con la API

La aplicación web consume Cloud.Api mediante autenticación JWT. Desde Vercel se verifican tres vistas del Encargado de Planta: telemetría ambiental en el Panel de Control, el registro de alertas con historial de telemetría, y el Control de Usuarios para la gobernanza de cuentas y roles.

Web: telemetría ambiental (Panel de Control)

![Web: telemetría ambiental — Panel de Control](../../assets/06-capitulo-vi/sprints/execution_sprint2_web_dashboard.png)

Web: Alertas e historial de telemetría

![Web: Alertas e historial de telemetría](../../assets/06-capitulo-vi/sprints/execution_sprint2_web_alerts.png)

Web: Control de Usuarios

![Web: Control de Usuarios — Gobernanza de Cuentas](../../assets/06-capitulo-vi/sprints/execution_sprint2_web_users.png)

Mobile: aplicación del Supervisor de Seguridad

La aplicación móvil arranca en una pantalla de inicio que restaura la sesión guardada. Desde el inicio de sesión el supervisor accede a dos módulos: Seguridad, con el panel de áreas, y Configuración de planta.

Mobile: inicio de sesión

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_signin.jpeg" alt="Mobile: inicio de sesión" width="320"></p>

Mobile: recuperación y restablecimiento de credenciales

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_recovery.jpeg" alt="Mobile: recuperación y restablecimiento de credenciales" width="320"></p>

Mobile: panel de seguridad con el estado operativo de las áreas

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_home.jpeg" alt="Mobile: panel de seguridad con el estado operativo de las áreas" width="320"></p>

Mobile: detalle del área con su última telemetría

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_area_detail.jpeg" alt="Mobile: detalle del área con su última telemetría" width="320"></p>

Mobile: alertas activas

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_alerts.jpeg" alt="Mobile: alertas activas" width="320"></p>

Mobile: historial corto de exposiciones

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_exposures.jpeg" alt="Mobile: historial corto de exposiciones" width="320"></p>

Mobile: override manual de actuadores

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_override.jpeg" alt="Mobile: override manual de actuadores" width="320"></p>

Mobile: configuración de planta y alta de áreas

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_setup.jpeg" alt="Mobile: configuración de planta y alta de áreas" width="320"></p>

Mobile: registro e inventario de dispositivos

<p align="center"><img src="../assets/06-capitulo-vi/sprints/execution_sprint2_mobile_devices.jpeg" alt="Mobile: registro e inventario de dispositivos" width="320"></p>

IoT: artefacto físico de área industrial

Además de Wokwi, el equipo construyó un artefacto físico de laboratorio que representa un área industrial monitoreada. El modelo incluye tanques y tuberías de maqueta, sensor de presencia PIR, sensor de gas (CO₂), actuador tipo servo (mampara o barrera), cableado hacia el nodo y breadboard con ESP32, LED y buzzer (sirena). Ese hardware es la punta de campo del recorrido MQTT → Plant.Host → Cloud.Api → web/móvil documentado arriba.

IoT: vista general del área con tanques y sensores

![IoT: vista general del área con tanques y sensores](../../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_area.jpg)

IoT: detalle de sensores PIR, gas y actuador servo

![IoT: detalle de sensores PIR, gas y actuador servo](../../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_sensors.jpg)

IoT: ensamblaje del área monitoreada

![IoT: ensamblaje del área monitoreada](../../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_assembly.jpg)

IoT: vista de conjunto del artefacto en mesa de trabajo

![IoT: vista de conjunto del artefacto en mesa de trabajo](../../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_overview.jpg)

IoT: cableado del panel hacia el nodo

![IoT: cableado del panel hacia el nodo](../../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_wiring.jpg)

IoT: nodo ESP32 en breadboard con LED y buzzer

![IoT: nodo ESP32 en breadboard con LED y buzzer](../../assets/06-capitulo-vi/sprints/execution_sprint2_iot_artifact_node.jpg)

IoT: video del prototipo físico

La demostración en video del artefacto muestra el área de maqueta, los sensores, el actuador (servo / mampara), el nodo en breadboard y la conexión al entorno de desarrollo. Complementa las fotos anteriores y el diseño en Wokwi del Capítulo V.

**URL del video:** [https://www.youtube.com/watch?v=FqdvoVivrnM](https://www.youtube.com/watch?v=FqdvoVivrnM)

![IoT: video SafePlant Prototipo](../../assets/06-capitulo-vi/sprints/execution_sprint2_iot_prototype_video.png)


<a id="s-6-2-3-7"></a>
## 6.2.3.7. Services Documentation Evidence for Sprint Review

Durante el Sprint 3 se mantuvo la documentación de los Web Services de SafePlant mediante OpenAPI y Swagger UI. Esta documentación permite visualizar los endpoints de los bounded contexts Plant Monitoring, Safety and Actuation y Device and Edge Management, incluyendo sus métodos HTTP, rutas, parámetros, cuerpos de solicitud, códigos de respuesta y ejemplos de ejecución. Los servicios se validaron nuevamente en el entorno desplegado: el backend Cloud.Api se encuentra alojado en Azure App Service (wa-safeplant-cloudbackend-prod) y utiliza TimescaleDB sobre PostgreSQL para el registro en la nube, además del entorno local con Docker Compose (TimescaleDB, Eclipse Mosquitto, Cloud.Api y Plant.Host).

La documentación generada permite comprobar que los endpoints de SafePlant se encuentran disponibles y organizados por módulos funcionales. Entre ellos se incluyen los servicios de áreas y umbrales de CO₂ y ruido, telemetría y dashboard, estado operativo, alertas, exposiciones, acciones de actuadores, override remoto y credenciales de dispositivos. Al cierre del sprint, desde Swagger UI se realizaron pruebas sobre las rutas expuestas, verificando la disponibilidad del API, el uso de autenticación mediante JWT en /api/v1, la clave de planta X-Plant-Key en /internal/v1 y la persistencia de información en la base desplegada. Los errores conservan el formato uniforme del Sprint 1.

URL de Swagger UI desplegado: [https://wa-safeplant-cloudbackend-prod.azurewebsites.net/swagger/index.html](https://wa-safeplant-cloudbackend-prod.azurewebsites.net/swagger/index.html)

URL de documentación OpenAPI: [https://wa-safeplant-cloudbackend-prod.azurewebsites.net/openapi/v1.json](https://wa-safeplant-cloudbackend-prod.azurewebsites.net/openapi/v1.json)

Repositorio de Web Services: [https://github.com/Macallys/safeplant-web-backend](https://github.com/Macallys/safeplant-web-backend)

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


Documentación OpenAPI de los servicios de SafePlant:

![Documentación OpenAPI (Swagger) de Cloud.Api — contextos de SafePlant](../../assets/06-capitulo-vi/sprints/sprint-2-services-docs.png)

![Documentación OpenAPI (Swagger) de Cloud.Api — áreas, telemetría, alertas y dispositivos](../../assets/06-capitulo-vi/sprints/sprint-2-services-docs-2.png)


<a id="s-6-2-3-8"></a>
## 6.2.3.8. Software Deployment Evidence for Sprint Review

El despliegue en producción del backend se hace con un workflow de GitHub Actions que se dispara con cada push a main. La aplicación web App Service wa-safeplant-cloudbackend-prod corre en Azure (East US) sobre el plan asp-safeplant-lab-eus. En el entorno local, Docker Compose levanta los cuatro servicios del flujo completo. La aplicación móvil se construye y publica con el workflow build-apk.yml de App-Movil: en cada push a main se ejecutan las pruebas Flutter, se genera el APK release apuntando a Cloud.Api y se publica el release SafePlant Mobile v0.1.0 con el artefacto app-release.apk. En este sprint se ajustó además la configuración de Vercel de la aplicación web para enrutar sus llamadas a Cloud.Api, y la landing page en GitHub Pages se actualizó para enlazar a las aplicaciones publicadas.

| Producto | Repositorio | Plataforma | URL / ubicación | Mecanismo |
| :--- | :--- | :--- | :--- | :--- |
| Backend (Cloud API) | `safeplant-web-backend` | Azure App Service (`wa-safeplant-cloudbackend-prod`) | [https://wa-safeplant-cloudbackend-prod.azurewebsites.net](https://wa-safeplant-cloudbackend-prod.azurewebsites.net) | Workflow de GitHub Actions en cada push a `main` |
| Host de planta (Plant.Host) | `safeplant-web-backend` | Docker Compose (local) | `compose.yaml` | `docker compose up` |
| Aplicación web | `safeplant-web-client` | Vercel | [https://safeplant-web-client.vercel.app](https://safeplant-web-client.vercel.app) | Despliegue automático en cada push |
| Landing page | `landing-page` | GitHub Pages | [https://macallys.github.io/landing-page/](https://macallys.github.io/landing-page/) | Publicación desde la rama `main` |
| Aplicación móvil | `App-Movil` | APK Android (`SafePlant Mobile v0.1.0`) | [https://github.com/Macallys/App-Movil/releases/tag/v0.1.0](https://github.com/Macallys/App-Movil/releases/tag/v0.1.0) | GitHub Actions (`build-apk.yml`) en push a `main` + Release |
| Nodo IoT (ESP32 físico) y puente USB ⇄ MQTT | `embedded-application` | ESP32 Dev Module conectado por USB a la laptop de planta + Docker Compose local (Mosquitto y Plant.Host hacia Cloud.Api en Azure) | [https://github.com/Macallys/embedded-application](https://github.com/Macallys/embedded-application) | Carga de `SafePlant_real.ino` con Arduino IDE y arranque con `iniciar.ps1` |
| Nodo IoT (simulación) | — | Simulador Wokwi (sección 5.6) | [https://wokwi.com/projects/477285427305212929](https://wokwi.com/projects/477285427305212929) | Ejecución en el simulador |

![Despliegue y entorno local de SafePlant](../../assets/06-capitulo-vi/sprints/deploy-sprint2.png)

Configuración del workflow de build y release del APK

Para automatizar el despliegue móvil, se configuró el workflow Build and Release APK dentro del repositorio App-Movil de la organización Macallys. Este flujo se ejecuta ante cambios en la rama main o de forma manual mediante workflow_dispatch. La configuración prepara el entorno con Java 17 y Flutter 3.47.5, instala dependencias con flutter pub get, ejecuta la suite de pruebas, genera el APK en modo release con dart-define API_BASE_URL apuntando a Cloud.Api en Azure y publica el artefacto en GitHub Releases.

La imagen evidencia la definición del archivo build-apk.yml, donde se especifican el checkout del código, la instalación de Flutter, la ejecución de flutter test, la construcción del APK mediante flutter build apk --release y la carga del archivo app-release.apk como artefacto safeplant-android-release.

![Workflow build-apk.yml — Build and Release APK](../../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-workflow.png)

Ejecución del workflow en GitHub Actions

Una vez configurado el flujo, se ejecutó el workflow desde GitHub Actions para validar que el pipeline de construcción y publicación pudiera completarse correctamente desde el repositorio móvil. Esta ejecución permite comprobar que el despliegue no depende de acciones manuales locales y que el APK puede generarse en un entorno controlado.

La imagen muestra el inicio del check asociado al workflow Build and Release APK, confirmando que GitHub detectó la ejecución del proceso de despliegue móvil sobre el commit 10b9f6a de la rama main.

![GitHub Actions — ejecución del workflow de APK](../../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-actions-running.png)

Durante la ejecución se observa la preparación del entorno, la descarga de Flutter, la instalación de dependencias del proyecto y el avance del job de build. Esto evidencia que la aplicación móvil del Supervisor de Seguridad fue construida dentro de GitHub Actions y no únicamente desde un entorno local de desarrollo.

Validación del build del APK

Finalizada la ejecución, GitHub Actions reportó el estado exitoso del job de construcción. Esta validación confirma que el código fuente de la aplicación móvil compila correctamente y que el workflow puede generar el artefacto de despliegue esperado.

La imagen evidencia que el workflow build-apk.yml terminó con estado Success (6 m 17 s), después de ejecutar el job de build. Con ello se valida que el proceso automatizado queda disponible para futuras versiones de SafePlant Mobile y que el artefacto safeplant-android-release (51.1 MB) quedó disponible para descarga.

![GitHub Actions — workflow exitoso y artefacto safeplant-android-release](../../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-actions-success.png)

Publicación del APK en GitHub Releases

Como resultado del workflow, se generó una release del proyecto móvil con el APK listo para descarga. Esta publicación permite distribuir la aplicación Android del Supervisor y contar con una versión identificable para revisión, instalación y pruebas académicas.

La evidencia muestra la release SafePlant Mobile v0.1.0 marcada como Latest, junto con el archivo app-release.apk como asset descargable. De esta manera, la aplicación móvil cuenta con una versión identificable y descargable, que es también el destino del botón App móvil de la landing page.

Página de releases del APK: [https://github.com/Macallys/App-Movil/releases](https://github.com/Macallys/App-Movil/releases)

![GitHub Release — SafePlant Mobile v0.1.0 con app-release.apk](../../assets/06-capitulo-vi/sprints/deploy-sprint2-mobile-release.png)

Backend - Azure App Service en ejecución

El backend Cloud.Api permanece desplegado en Azure App Service. El plan asp-safeplant-lab-eus (Linux, East US, B1) sostiene la aplicación web wa-safeplant-cloudbackend-prod, cuyo estado en el portal aparece como En ejecución y cuyo último despliegue figura como Correcto. Las métricas de CPU, memoria y datos de entrada confirman que el servicio está activo y recibe tráfico.

![Azure App Service Plan asp-safeplant-lab-eus](../../assets/06-capitulo-vi/sprints/deploy-sprint2-azure-plan.png)

![Azure Web App wa-safeplant-cloudbackend-prod en ejecución](../../assets/06-capitulo-vi/sprints/deploy-sprint2-azure-backend.png)

Aplicación web - enrutamiento de la API en Vercel

La aplicación web del Encargado de Planta se despliega automáticamente en Vercel con cada push a `main`. En este sprint se agregó el archivo `vercel.json` para que el navegador llame a la API sobre el mismo dominio de la aplicación. Vercel reenvía las rutas `/api/v1/*` a Cloud.Api en Azure y entrega `index.html` en el resto de rutas de la SPA, excluyendo las de la API. Por eso `apiBaseUrl` en `src/environments/environment.ts` quedó vacío y las solicitudes salen con rutas relativas.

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

| Repository | Branch | Commit Id | Commit Message | Committed on (Date) |
| :--- | :--- | :--- | :--- | :--- |
| Macallys/safeplant-web-client | main | [026178a](https://github.com/Macallys/safeplant-web-client/commit/026178abb556d020949a6f9caeb809e2a4156261) | Route SafePlant web API requests to Azure | 2026-11-14 |
| Macallys/safeplant-web-client | main | [993cac1](https://github.com/Macallys/safeplant-web-client/commit/993cac103ea6b840918a73beeb02faee1a44f60c) | Keep API requests out of the SPA fallback | 2026-11-14 |

URL de la aplicación web: [https://safeplant-web-client.vercel.app/signIn](https://safeplant-web-client.vercel.app/signIn)

Landing page — publicación en GitHub Pages

La landing page se publica en GitHub Pages desde la rama `main` del repositorio `landing-page`. En este sprint se actualizó `index.html` para reemplazar los accesos que apuntaban a `app.safeplant.io`, un dominio que no resolvía. El botón App móvil descarga ahora el APK de la release `v0.1.0`, y los botones App web y Conocer el sistema llevan al inicio de sesión de la aplicación web en Vercel. GitHub Pages publica el cambio automáticamente después de cada push a `main`.

| Repository | Branch | Commit Id | Commit Message | Committed on (Date) |
| :--- | :--- | :--- | :--- | :--- |
| Macallys/landing-page | main | [c933279](https://github.com/Macallys/landing-page/commit/c9332796dbb9c8dbe018afb30c25e7bddb1118da) | Add files via upload | 2026-11-14 |
| Macallys/landing-page | main | [8157890](https://github.com/Macallys/landing-page/commit/815789010d49877749747ce4e1bbd434c4aa8080) | Add files via upload | 2026-11-14 |

URL de la landing page: [https://macallys.github.io/landing-page/](https://macallys.github.io/landing-page/)

<a id="s-6-2-3-9"></a>
## 6.2.3.9. Team Collaboration Insights during Sprint

La colaboración del Sprint 3 se midió sobre los repositorios de la organización con commits desde el 14 de noviembre de 2026, fecha de cierre del Sprint 2. Cada integrante asumió un frente de producto y un bloque del informe.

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
      <td align="left">Encargado de la aplicación móvil del Supervisor de Seguridad. Implementó el monitoreo de CO₂ por área, el listado de áreas por estado ambiental, el detalle de la alerta correlacionada, la confirmación de cambios de configuración y la suscripción a alertas en tiempo real, además de la degradación controlada ante pérdida de conexión. Probó la compatibilidad del APK en Android e iOS y el override desde el APK, y automatizó la compilación y publicación del APK. En el backend aportó las pruebas unitarias de dominio y de aplicación, la validación del esquema de telemetría y la consulta de auditoría; en la aplicación web, el enrutamiento de la API en Vercel; y en el nodo, el servomotor de las mamparas. En el informe se encargó de 6.2.3.4 Development Evidence y 6.2.3.5 Testing Suite Evidence.</td>
    </tr>
    <tr>
      <td align="left">Gordillo Ramos, Santiago Alonso</td>
      <td align="left">Encargado de la consolidación del informe y del diseño visual de la app móvil. Integró la rama <code>diseno/ui-movil</code> a <code>main</code>, implementó el monitoreo de ruido, la severidad de exposición por área y el estado del actuador tras el override en la app, y publicó en la landing la corrección de los accesos a las aplicaciones. En el backend aportó el rate limiting, la ingestión por lotes, la validación en Plant.Host, la detección de desconexión de dispositivos y el monitoreo de disponibilidad en Azure. Ejecutó las pruebas de alarma y de tiempo de respuesta en Wokwi. En el informe se encargó de 6.2.3.9 Team Collaboration Insights y del Registro de Versiones.</td>
    </tr>
    <tr>
      <td align="left">Baldeon Vivar, Santiago Armando</td>
      <td align="left">Encargado del componente IoT y de la validación. Implementó en el nodo ESP32 la alarma del área y, en Plant.Host, la regla de despliegue de mamparas y la medición del tiempo de respuesta local. En el backend aportó la ingestión idempotente, los health checks, la publicación de firmware para OTA y las pruebas del override, de corte de conexión y de ráfagas de solicitudes. Completó el envío del formulario de contacto y el destino del acceso a la app móvil en la landing, y el indicador de presencia y la configuración aplicada en la app. En el informe se encargó de 6.3 Validation Interviews y del cierre de conclusiones y anexos.</td>
    </tr>
    <tr>
      <td align="left">Iglesias Pérez, Sergio Sebastián</td>
      <td align="left">Encargado del backend y del despliegue. Implementó en Cloud.Api y Plant.Host la presencia en la última telemetría, la severidad de exposición, las reglas del extractor y la sirena, la cola de sincronización hacia la nube con envío por lotes, el circuit breaker y la verificación de salud antes de sincronizar. Corrigió la respuesta del override remoto, habilitó TLS en el broker y HTTPS en la API, agregó la auditoría de solicitudes, la sincronización de configuración hacia la planta y el canal de alertas en tiempo real, y documentó los diagramas de clases de los bounded contexts. En el informe aportó a 6.2.3.7 Services Documentation Evidence y 6.2.3.8 Software Deployment Evidence.</td>
    </tr>
    <tr>
      <td align="left">Sanchez Gonzales, Gabriel</td>
      <td align="left">Encargado de la aplicación web, la landing page y el firmware del nodo. Creó el repositorio <code>embedded-application</code> con el firmware v2 del ESP32, el puente USB ⇄ MQTT, el entorno Docker de Mosquitto y Plant.Host y el registro de pruebas. En el nodo implementó el control del extractor con umbrales remotos, la alarma de evacuación, el enlace de vida con el puente y la actualización OTA, y configuró las credenciales por dispositivo en el broker. Implementó el formulario de contacto y el destino del acceso a la aplicación web en la landing, la compatibilidad de la web en navegadores actuales y los gráficos de tendencia de CO₂ y ruido. En el backend aportó la clasificación del estado ambiental, la alerta correlacionada de presencia y CO₂, los reintentos con backoff, la sincronización periódica de configuración y las pruebas de lecturas duplicadas. En el informe se encargó de 6.2.3.1 Sprint Planning 3, 6.2.3.2 Aspect Leaders and Collaborators, 6.2.3.3 Sprint Backlog 3 y 6.2.3.6 Execution Evidence.</td>
    </tr>
  </tbody>
</table>

Las cifras de commits son reproducibles con `git shortlog -sn --since="2026-11-14" --all` en cada repositorio. Las gráficas de contribuidores de GitHub que siguen a la tabla abarcan los últimos tres meses, por lo que incluyen también commits de los sprints anteriores.

| Integrante | `Report` | `landing-page` | `safeplant-web-client` | `safeplant-web-backend` | `App-Movil` | `embedded-application` | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Solano Armas, Angelo Héctor | 14 | 0 | 2 | 1 | 1 | 0 | 18 |
| Gordillo Ramos, Santiago Alonso | 4 | 2 | 0 | 0 | 0 | 0 | 6 |
| Iglesias Pérez, Sergio Sebastián | 2 | 0 | 0 | 2 | 0 | 0 | 4 |
| Sanchez Gonzales, Gabriel | 2 | 0 | 0 | 0 | 0 | 1 | 3 |
| Baldeon Vivar, Santiago Armando | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| **Total** | **24** | **2** | **2** | **3** | **1** | **1** | **33** |

**Repositorio App-Movil**

![Team Collaboration Insights — App-Movil](../../assets/06-capitulo-vi/sprints/teamcollab-sprint3-app-movil.png)

**Repositorio safeplant-web-client**

![Team Collaboration Insights — safeplant-web-client](../../assets/06-capitulo-vi/sprints/teamcollab-sprint3-web-client.png)

**Repositorio safeplant-web-backend**

![Team Collaboration Insights — safeplant-web-backend](../../assets/06-capitulo-vi/sprints/teamcollab-sprint3-backend.png)

**Repositorio landing-page**

![Team Collaboration Insights — landing-page](../../assets/06-capitulo-vi/sprints/teamcollab-sprint3-landing.png)
