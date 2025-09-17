#!/bin/sh

export CYPRESS_CACHE_FOLDER="/app/.cache"
npm install --force
npm run dev
