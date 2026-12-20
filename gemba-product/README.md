# Gemba Product

Descubrimiento de producto con Claude: de una idea o del pedido de un cliente a un Product Brief con evidencia etiquetada y un Story Map con el MVP cerrado, en Confluence.

Cuentas la idea con tus propias palabras. Claude hace una ronda de preguntas sobre lo que ya pasó, escribe el brief y lo mantiene al día conforme llega la evidencia, y luego arma contigo el Story Map hasta que cierras el MVP. Antes de una reunión con el cliente, prepara un kit de entrevista con lo que el brief todavía no sabe. El Story Map cerrado termina el descubrimiento y es donde empieza el desarrollo.

## Install

```bash
/plugin marketplace add dedujeong/gemba
/plugin install gemba-product@gemba
```

Gemba Product depende de Gemba Code: Claude Code lo instala y lo activa junto con Gemba Product, y sus hooks corren también aquí. En claude.ai no se instala solo: activa Gemba Code también ahí.

## Requirements

- Claude o Claude Code.
- El conector de Atlassian, con acceso al espacio de Confluence del producto y, para `version-start`, a su proyecto de Jira.
- Gemba Code, que llega con Gemba Product: `version-start` declara cada issue con su skill `start`, y se detiene sin crear nada cuando no está activo.

## Skills

Cada paso se apoya en un método, nombrado aquí para que sepas en qué se basa antes de usarlo.

- `pitch` escucha la idea y escribe el Product Brief. Su trabajo principal es un enunciado de Jobs to be Done: cuando pasa una situación, qué quiere la persona y qué resultado busca.
- `interview-kit` prepara la reunión con el cliente desde lo que el brief todavía no sabe. Cada pregunta es sobre hechos pasados, la última vez que algo pasó, nunca opiniones ni hipótesis.
- `story-map` convierte el brief en alcance y cierra el MVP. Sigue el User Story Mapping de Jeff Patton: actividades, las tareas dentro de ellas y un corte de release a lo ancho de las historias.
- `architecture` decide la arquitectura una vez cerrado el MVP. Cada decisión queda en un ADR, que se acepta o se reemplaza pero nunca se edita, y el sistema se dibuja con diagramas C4.
- `version-start` abre una versión desde el Story Map cerrado. Lee el release actual, crea la fix version con el nombre del producto y su número, y entrega cada tarjeta al `start` de Gemba Code para declararla en Jira.
- `version-close` cierra la planeación de una versión. Revisa que ningún issue de la fix version esté fuera de Done o Cancelled y, cuando alguno lo está, nombra los abiertos y no cierra. Si no, entrega a `story-map` el tiempo real contra el estimado. No publica: después, el `release` de Gemba Code publica la versión.

## Conventions

- Un espacio de Confluence por producto.
- Cada hecho del brief lleva su fuente: Interview, Secondhand o Assumption.
- Sin números de versión en títulos ni documentos; Confluence guarda el historial.
- La conversación va en tu idioma; los encabezados y las etiquetas, en inglés.
