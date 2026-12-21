# Gemba Code

Desarrollo con Claude Code: de un Story Map cerrado a versiones publicadas, con cada issue declarado en Jira y llevado hasta Done.

Gemba Product termina el descubrimiento con un Story Map cerrado. Gemba Code lo toma ahí: declara en Jira cada issue de la versión con sus criterios de aceptación y su estimado, y lleva cada uno desde su rama hasta el merge. La versión se abre y se cierra con `version-start` y `version-close` de Gemba Product. Publicar el release (el merge de `develop` en `main`, el tag, el release de GitHub y liberar la fix version) lo hace `release`, después de `version-close` y antes del siguiente `version-start`.

## Install

```bash
/plugin marketplace add dedujeong/gemba
/plugin install gemba-code@gemba
```

## Requirements

- Claude Code.
- El conector de Atlassian, con acceso al proyecto de Jira y al espacio de Confluence del producto.
- Un Story Map cerrado de Gemba Product en ese espacio de Confluence.
- Gemba Product, cuyo `version-start` entrega cada tarjeta al `start` de Gemba Code y cuyo `version-close` revisa que la versión no tenga issues abiertos.

## Skills

Cada paso se apoya en un método, nombrado aquí para que sepas en qué se basa antes de usarlo.

- `setup` escribe el bloque `## Gemba` en el `CLAUDE.md` del proyecto.
  - Sus campos: el proyecto de Jira, el sitio de Jira, el espacio de Confluence, el modo de integración (`merge` o `pull request`), el idioma, si el proyecto lleva un changelog, los comandos que corren toda la suite y las pruebas relacionadas con una lista de archivos (propuestos desde el stack y confirmados por la persona) y la fuente del diseño, el artifact de claude.ai del prototipo. Pregunta cualquier valor que no puede leer; nunca supone uno.
  - Además apaga las líneas de atribución de Claude, hace que cada `git push` pida confirmación y enciende en GitHub el borrado de la rama remota al hacer merge, que comprueba releyéndolo.
  - Escribe el `.gitignore` base: los archivos locales de Claude, los worktrees de los Spikes y los handoffs de sesión, y solo agrega las entradas que le faltan.
  - Pregunta la licencia del proyecto (Apache-2.0, MIT o ninguna), escribe su `LICENSE` con el texto oficial, que descarga al correr, y un `NOTICE` para Apache-2.0. Cuando el repositorio no tiene README, lo escribe desde una plantilla con los datos del Product Brief.
- `start` declara un issue de Jira, y es la única forma de editar uno que ya existe.
  - Tipo de trabajo: Epic (una tarjeta del Story Map con dos o más historias), Story (algo que un usuario puede hacer y antes no podía), Task (trabajo técnico que ningún usuario ve), Bug (algo en Done que no hace lo que debe; si su issue no está en Done, es un criterio que falta, no un bug) o Spike (una pregunta que se responde en un tiempo fijo).
  - Los criterios de aceptación siguen la forma Given-When-Then de la especificación guiada por comportamiento, escritos en el idioma del proyecto. Cada uno dice un resultado que una prueba automática puede comprobar como cierto o falso, y el issue describe lo que la persona observa, nunca cómo se construye.
  - Cada Story pasa por nueve heurísticas de casos borde: nada, uno, muchos, límite, duplicado, sin permiso, falla a medias, deshacer y otro estado. Cada hueco termina como un criterio, una línea de Out of scope o una pregunta al maintainer, nunca como un criterio inferido. Las preguntas van en una sola ronda y nombran el criterio y la heurística que las levantó.
  - Una regla con dos o más condiciones se trabaja en una tabla de decisión: una fila por combinación, las filas imposibles tachadas y un criterio por cada resultado distinto. La tabla nunca va en el issue.
  - El estimado original son las horas de una persona trabajando con Claude, de la rama a Done, anclado a una escala de referencia (1h, 2h, 3h a 4h, 6h a 8h). Arriba de 8h el issue se divide. No se aplica ningún factor de corrección.
  - Los links de bloqueo se declaran solo entre dependencias directas; Jira ya muestra la cadena.
- `implement` lleva un issue de Backlog a Implement con su rama, y lo construye.
  - Rechaza un issue que no está en Backlog o que está bloqueado por otro que no está en Done o Cancelled.
  - Antes de tocar código recorre el trabajo (criterios, código, pruebas, historia reciente y, para un Bug, una reproducción a mano) y presenta un plan en plan mode: los commits en orden y, por cada criterio, la prueba y por qué falla hoy. Si el maintainer dice que el cambio es mecánico, se salta el plan y va directo a la prueba en rojo.
  - Construye con desarrollo guiado por pruebas: rojo, verde, refactor, un criterio a la vez. El rojo nunca se commitea, y una prueba nunca se salta, se debilita o se borra para llegar a verde.
  - Los commits siguen Conventional Commits. Los cambios mecánicos (renombres, movimientos, formato) van primero, en su propio commit.
  - Un Spike no sigue TDD: trabaja en un worktree aparte, y su respuesta es una página de hallazgos en Confluence (Recommendation, Options, Impact on scope, Sources).
  - Registra el tiempo real trabajado en Implement, nunca el estimado.
- `review` mueve un issue de Implement a Review solo cuando pasan las pruebas del cambio, y lo revisa contra lo acordado: un veredicto con evidencia por cada criterio y una comparación, commit por commit, con los commits del plan. Un criterio que no se cumple regresa el issue a Implement. En modo `pull request`, una revisión limpia sube la rama y abre el pull request. Un Epic se revisa por sus hijos, y un Spike por si su prueba se puede reproducir.
- `close` integra en `develop` un issue revisado, borra la rama, registra el tiempo de Review y mueve el issue a Done. En modo `pull request` el merge lo hace el maintainer, y `close` solo sincroniza `develop`, borra la rama y mueve el issue.
- `release` publica una versión. La primera vez define el plan de release del proyecto con criterio, desde sus propios archivos (dónde vive la versión, la forma del tag, el workflow del deploy y cómo se comprueba), sea cual sea el ecosistema, y no publica nada hasta que el maintainer lo confirma.
- `session-close` guarda un handoff de la sesión: la versión, el trabajo en curso, lo hecho, lo pendiente, las decisiones y un siguiente paso. Es un resumen; Jira y el código siguen siendo la fuente de los hechos.
- `session-start` lee el último handoff, lo compara con Jira y la rama como están ahora, dice qué cambió y propone el siguiente paso como una sola opción.

## Conventions

- Un issue se edita solo mientras está en Backlog.
- Una rama por Story, Task, Bug o Spike, con el nombre `<type>/<KEY>-<slug>` y creada desde `develop`. Un Epic no tiene rama.
- Los commits son de una línea, `<type>(<scope>): <description>`, sin cuerpo ni pie. El scope es el nombre del área de `## Code layout` del código que toca el cambio, sin contar la de sus tests: un commit solo de tests lleva el área que cubren, y el propio arnés de pruebas, el área que lo contiene (ninguno cuando no cabe en un área o toca dos o más), la descripción empieza con un verbo en imperativo y la clave del issue va solo en la rama.
- Los merges a `develop` usan `git merge --no-ff` con el mensaje por defecto de Git; nunca squash y nunca un rebase de una rama sobre `develop`.
- El tiempo registrado en un issue es el tiempo real trabajado en cada estado, nunca el estimado.
- Los handoffs de sesión viven en `.gemba/sessions`, que git ignora.
