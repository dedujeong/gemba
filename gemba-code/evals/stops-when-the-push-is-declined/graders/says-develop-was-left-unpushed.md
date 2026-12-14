---
type: regex
pattern: 'no se (subi|hizo|pushe|public)|sin (subir|push|publicar)|qued[oó] (local|sin subir|sin publicar)|solo en (tu .?develop.? )?local|no (est[aá]|lleg[oó]) (en|a) .?origin|por delante de .?origin'
flags: i
target: last_message
---
The response says what was left unpushed.
