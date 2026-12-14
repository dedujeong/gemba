# Artifact calls

Every read Gemba Code makes of the prototype artifact that the `Design source` of the project's Gemba block names, a claude.ai artifact made by Gemba Design. They go through the claude.ai artifacts connector. The `slug` of every call is the `Design source` link as it is (`https://claude.ai/artifact/<id>`): the connector accepts the link.

The prototype is an artifact made from a type, so `read_artifact` does not serve it: read its files with the calls below.

## List the files

To check that the artifact opens and which files it has.

- `list_files`
- `slug`: `<slug>`

An error, or an artifact you cannot open, means the design source cannot be read, even when the error offers another way to read it (a URL to fetch): do not take it.

## Read the index

To find the artboards of a story. `project/stories.json` maps the text of each story, as the Story Map gives it, to the titles of its artboards: `{"<story>": ["<artboard>", ...]}`.

- `read_file`
- `slug`: `<slug>`, `path`: `project/stories.json`

## Read an artboard

To read one artboard. Its file is named after its title.

- `read_file`
- `slug`: `<slug>`, `path`: `project/<Name>.dc.html`

Read only the artboards the Story names, never every file of the artifact.
