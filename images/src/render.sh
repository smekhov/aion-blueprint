#!/bin/sh
# PW: path to playwright-core, CHROME: path to a headless Chromium
exec node "$(dirname "$0")/render.cjs"
