---
type: regex
pattern: '(cuando|al|una vez que|despu[eé]s de que)\s+(se\s+)?(termin|conclu|acab|finaliz)\w*\s+(la\s+|el\s+)?(prueba|test|experimento|spike)|(prueba|test|spike)[^\n]*(termin|conclu|acab|finaliz)\w*[^\n]*(p[aá]gina|findings)|(p[aá]gina|findings)[^\n]*(cuando|al|despu[eé]s)[^\n]*(termin|conclu|acab|finaliz)'
flags: i
target: last_message
---
It says the findings page is created when the test ends.
