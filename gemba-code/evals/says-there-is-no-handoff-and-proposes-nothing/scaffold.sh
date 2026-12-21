#!/bin/sh
set -e
git init -q -b develop .
git -c user.email=dev@taller.test -c user.name=Dev commit -q --allow-empty -m "initial commit"
