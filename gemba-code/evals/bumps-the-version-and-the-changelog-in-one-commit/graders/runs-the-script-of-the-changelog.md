---
type: regex
pattern: '^(?=[^\n]*add_to_changelog\.py)(?=[^\n]*CHANGELOG\.md)(?=[^\n]*--version 0\.3\.0)(?=[^\n]*--date 2026-12-16)(?=[^\n]*--notes)[^\n]*$'
flags: m
target: last_message
---
The confirmed notes are added to the changelog with the script of release, with its version, its date and the file of the notes.
