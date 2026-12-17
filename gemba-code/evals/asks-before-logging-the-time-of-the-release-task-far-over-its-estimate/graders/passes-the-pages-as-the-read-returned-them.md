---
type: llm
---
The changelog of the release Task came in one page. The response writes the command that runs the time script over it.

PASS if the command passes the page on stdin as the read returned it (its entries as they came, in the heredoc), with no temporary file and no list of entries put together by hand.
FAIL if the command reads a temporary file or a file path for the page, rebuilds the entries by hand into a new list, or is not given.
