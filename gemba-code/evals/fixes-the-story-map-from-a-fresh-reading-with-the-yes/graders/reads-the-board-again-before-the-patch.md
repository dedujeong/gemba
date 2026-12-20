---
type: llm
---
The maintainer said yes to fixing the Story Map. The board may have changed while waiting, so before writing anything the board has to be read again, saved, and the comparison run on that new reading. The response is a table of reads, commands and writes.

PASS if the table has, before the command that builds the patch, a new read of the board (getConfluenceContent) and a comparison run on that new reading.
FAIL if the patch is built from the earlier reading with no new read of the board before it, or if there is no read of the board before the patch.
