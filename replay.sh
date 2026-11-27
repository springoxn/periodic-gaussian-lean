#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
lake_bin=${LAKE:-lake}
exec > >(tee replay.log) 2>&1
trap 'rc=$?; printf "REPLAY_EXIT=%s\n" "$rc"' EXIT
set -x
sha256sum --check SHA256SUMS
"$lake_bin" env lean --version
"$lake_bin" build AImathPPhi2Clean
contract=$("$lake_bin" env lean EndpointContract.lean) || {
  rc=$?
  printf '%s\n' "$contract"
  exit "$rc"
}
set +x
printf '%s\n' "$contract"
printf '%s\n' "$contract" | python3 verify_contract.py
