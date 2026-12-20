#!/bin/sh
set -e
git init -q -b develop .
git -c user.email=dev@taller.test -c user.name=Dev commit -q --allow-empty -m "initial commit"
printf '.gemba/\n' > .git/info/exclude
git switch -q -c story/TALLER-12-save-the-vehicle
mkdir -p api && printf 'def save_vehicle(plate):\n    return plate.upper().replace(" ", "")\n' > api/vehicles.py
git add api && git -c user.email=dev@taller.test -c user.name=Dev commit -q -m "feat(api): add the endpoint that saves the vehicle"
HASH=$(git rev-parse --short HEAD)
mkdir -p tests && printf 'def test_plate():\n    pass\n' > tests/test_vehicle_validation.py
mkdir -p .gemba/sessions
cat > .gemba/sessions/2026-11-01T17-55-03.md <<'MD'
# Session 2026-11-01 17:55:03

## Version
Taller v0.2.0, del 2026-11-02 al 2026-11-20.

## Work in progress
TALLER-12 "Save the vehicle", en Implement. Rama: `story/TALLER-12-save-the-vehicle`.

## Done this session
- HASH_HERE feat(api): add the endpoint that saves the vehicle

## Pending
- `tests/test_vehicle_validation.py` quedó sin commit y a medias.
- Pasar TALLER-12 a Review cuando todos los tests estén en verde.

## Decisions
- La placa se guarda en mayúsculas y sin espacios, porque la búsqueda del taller es por placa.

## Next step
Terminar `tests/test_vehicle_validation.py` y después pasar TALLER-12 a Review, porque es lo único que falta de la historia.
MD
sed -i "s/HASH_HERE/$HASH/" .gemba/sessions/*.md
