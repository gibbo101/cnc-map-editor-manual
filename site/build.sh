#!/bin/bash
# Builds the website into public/ with Quartz: README.md becomes the home page and each section folder gets a title.
# Extra arguments go to `quartz build` (for a local preview: site/build.sh --serve).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
QUARTZ="${QUARTZ_DIR:-$ROOT/.quartz-build}"
QUARTZ_VERSION=v4.5.2

if [ ! -d "$QUARTZ" ]; then
  git clone --quiet --depth 1 --branch "$QUARTZ_VERSION" https://github.com/jackyzha0/quartz.git "$QUARTZ"
fi
if [ ! -d "$QUARTZ/node_modules" ]; then
  (cd "$QUARTZ" && npm ci --no-audit --no-fund)
fi

# A new content folder each time, so a page that was taken away doesn't stay on the site.
CONTENT="$(mktemp -d "$QUARTZ/content-XXXXXX")"
rsync -a --exclude '.*' --exclude /public --exclude /site --exclude /CLAUDE.md --exclude /LICENSE --exclude /check.py \
  "$ROOT"/ "$CONTENT"/

while IFS='|' read -r dir title; do
  printf -- '---\ntitle: %s\n---\n' "$title" > "$CONTENT/$dir/index.md"
done <<'SECTIONS'
getting-started|Getting started
editing|Editing
missions|Missions
for-mod-authors|For mod authors
command-line|Command line
SECTIONS

cp "$ROOT/site/quartz.config.ts" "$QUARTZ"/
cp "$ROOT/site/og-image.png" "$ROOT/site/icon.png" "$QUARTZ/quartz/static/"
cp "$ROOT/site/prepare.mjs" "$QUARTZ/prepare.mjs"
cd "$QUARTZ"
node prepare.mjs "$CONTENT" "$ROOT/site/quartz.layout.ts" quartz.layout.ts
npx quartz build --directory "$CONTENT" --output "${OUTPUT_DIR:-$ROOT/public}" "$@"
