#!/usr/bin/env bash
# Print GHCR tags for one CI image, one per line.
# Every image gets the full commit hash and the 7-character short hash.
# A master/main push also gets latest. Git tags that point at HEAD are added.
set -euo pipefail

image="${1:-}"
registry="${IMAGE_REGISTRY:-ghcr.io/parsakhaledi}"
sha="${GITHUB_SHA:-}"
ref="${GITHUB_REF:-}"

case "${image}" in
  px4_sitl | micro_xrce_agent | sim_bridge | fcnd_sim | ros_apps) ;;
  *)
    echo "usage: scripts/ci_image_tags.sh {px4_sitl|micro_xrce_agent|sim_bridge|fcnd_sim|ros_apps}" >&2
    exit 1
    ;;
esac

if [[ -z "${sha}" ]]; then
  sha="$(git rev-parse HEAD)"
fi
if [[ ! "${sha}" =~ ^[0-9a-f]{40}$ ]]; then
  echo "GITHUB_SHA must be a 40-character commit hash" >&2
  exit 1
fi

short="${sha:0:7}"
repo="${registry}/${image}"

tags=()
add_tag() {
  local tag="$1"
  local existing
  if [[ ! "${tag}" =~ ^[A-Za-z0-9_][A-Za-z0-9_.-]{0,127}$ ]]; then
    echo "skipping invalid docker tag: ${tag}" >&2
    return 0
  fi
  for existing in "${tags[@]+"${tags[@]}"}"; do
    if [[ "${existing}" == "${tag}" ]]; then
      return 0
    fi
  done
  tags+=("${tag}")
}

add_tag "${sha}"
add_tag "${short}"

if [[ "${ref}" == "refs/heads/master" || "${ref}" == "refs/heads/main" ]]; then
  add_tag "latest"
fi

if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  # Shallow Actions checkouts omit tags unless they are fetched.
  if [[ "${CI_IMAGE_TAGS_SKIP_FETCH:-}" != "1" ]]; then
    git fetch --tags --force --quiet origin >/dev/null 2>&1 || true
  fi
  while IFS= read -r git_tag; do
    [[ -n "${git_tag}" ]] || continue
    add_tag "${git_tag}"
  done < <(git tag --points-at "${sha}" | sort)
fi

for tag in "${tags[@]}"; do
  printf '%s:%s\n' "${repo}" "${tag}"
done
