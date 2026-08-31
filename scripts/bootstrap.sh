#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source_root="$(cd -- "$script_dir/.." && pwd)"
destination="$source_root"

usage() {
  printf 'Usage: %s [--destination PATH]\n' "$0"
}

while (($#)); do
  case "$1" in
    --destination)
      if (($# < 2)); then
        usage >&2
        exit 2
      fi
      destination="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      printf 'Unknown argument: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

mkdir -p -- "$destination/context"

created=0
skipped=0
for name in ME PROJECTS CANDIDATES; do
  source_file="$source_root/context/examples/${name}.example.md"
  target_file="$destination/context/${name}.md"

  if [[ ! -f "$source_file" ]]; then
    printf 'Missing sample: %s\n' "$source_file" >&2
    exit 1
  fi

  if [[ -e "$target_file" ]]; then
    printf 'KEEP %s\n' "$target_file"
    skipped=$((skipped + 1))
    continue
  fi

  install -m 600 -- "$source_file" "$target_file"
  printf 'CREATE %s\n' "$target_file"
  created=$((created + 1))
done

printf 'BOOTSTRAP_OK created=%d kept=%d destination=%s\n' "$created" "$skipped" "$destination"
