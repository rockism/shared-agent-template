#!/bin/sh
# Upload only the explicitly named Markdown summary. The destination folder must exist.
set -eu
if [ "$#" -ne 2 ]; then
  echo "Usage: $0 LOCAL_DIRECTORY REMOTE:FOLDER" >&2
  exit 2
fi
source_file=$1/shared-summary.md
folder=${2%/}
case "$folder" in
  ?*:?*) ;;
  *) echo "Specify a named remote and a dedicated folder." >&2; exit 2 ;;
esac
if [ ! -f "$source_file" ] || [ -L "$source_file" ]; then
  echo "Expected a regular shared-summary.md file." >&2
  exit 1
fi
umask 077
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
trap 'exit 1' HUP INT TERM
cp "$source_file" "$scratch/shared-summary.md"
rclone lsf "$folder" --max-depth 1 > "$scratch/list"
count=$(awk '$0=="shared-summary.md" {n++} END {print n+0}' "$scratch/list")
if [ "$count" -gt 1 ]; then
  echo "Multiple summaries have the same name in the destination." >&2
  exit 1
fi
target="$folder/shared-summary.md"
rclone copyto "$scratch/shared-summary.md" "$target" --checksum
rclone cat "$target" > "$scratch/readback"
cmp "$scratch/shared-summary.md" "$scratch/readback"
echo "Verified shared-summary.md"
