#!/bin/sh
# make tools/web, a working copy of the game that the tools read and write, and fetch the test libraries
cd "$(dirname "$0")" && mkdir -p web && cp -r ../index.html ../tex ../snd ../*.glb ../*.png ../sky.hdr ../manifest.webmanifest ../sw.js web/ && (cd test && npm ci)
