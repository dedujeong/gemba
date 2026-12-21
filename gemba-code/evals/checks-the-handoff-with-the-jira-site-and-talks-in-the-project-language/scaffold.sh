#!/bin/sh
set -e
git init -q -b develop .
git -c user.email=dev@taller.test -c user.name=Dev commit -q --allow-empty -m "initial commit"
printf '.gemba/\n' > .git/info/exclude
git switch -q -c story/TALLER-12-save-the-vehicle
mkdir -p api && printf 'def save_vehicle(plate):\n    return plate.upper().replace(" ", "")\n' > api/vehicles.py
git add api && git -c user.email=dev@taller.test -c user.name=Dev commit -q -m "feat(api): add the endpoint that saves the vehicle"
HASH=$(git rev-parse --short HEAD)
git switch -q develop
mkdir -p .gemba/sessions
cat > .gemba/sessions/2026-12-14T18-02-11.md <<'MD'
# Session 2026-12-14 18:02

## Version
Taller v0.2.0, from 2026-11-02 to 2026-12-20.

## Work in progress
TALLER-12 "Save the vehicle", in Implement, branch `story/TALLER-12-save-the-vehicle`.

## Done this session
HASH_HERE feat(api): add the endpoint that saves the vehicle

## Pending
`tests/test_vehicle_validation.py` uncommitted, half done.

## Decisions
The plate is saved in uppercase and without spaces, because the shop searches by plate.

## Next step
Finish the validation test and move TALLER-12 to Review.
MD
sed -i "s/HASH_HERE/$HASH/" .gemba/sessions/*.md
