# Gemba

Plugins de Claude que llevan el software de una idea o del pedido de un cliente a una versión publicada, y dejan cada decisión ligada al lugar donde se tomó.

_Gemba_ (現場) significa en japonés «el lugar real»: donde el trabajo de verdad sucede. Viene con un principio del Sistema de Producción Toyota, _genchi genbutsu_ (現地現物), «ve y compruébalo tú mismo»: entender un problema en el lugar donde ocurre, en vez de decidir desde reportes. Estos plugins trabajan igual. Preguntan por lo que ya pasó, leen lo que ya existe y guardan el registro en las herramientas donde vive el trabajo.

## Install

Gemba es un marketplace de plugins de Claude Code alojado en GitHub. Agrégalo una vez:

```bash
/plugin marketplace add dedujeong/gemba
```

Después instala cualquier plugin de la familia con `/plugin install <plugin>@gemba`.

## Update

Actualiza el listado del marketplace:

```bash
/plugin marketplace update gemba
```

Esto actualiza solo el listado y deja los plugins instalados en su versión actual. Para actualizar un plugin instalado, corre `claude plugin update <plugin>@gemba` en tu terminal, o elige **Update marketplace** en la pestaña **Marketplaces** de `/plugin`.

## License

[Apache License 2.0](LICENSE). Si redistribuyes Gemba o una obra derivada, conserva, entre otras condiciones, el aviso de copyright y el archivo [NOTICE](NOTICE) con la atribución al autor.

Copyright 2026 [Daniel Efraín Domínguez Urbina](https://github.com/dedujeong).
