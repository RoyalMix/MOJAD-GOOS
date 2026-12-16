#!/usr/bin/env bash
set -euo pipefail

if ! printf '%s' "${PR_BODY-}" | grep -Eiq \
  'EVIDENCE|SOURCE OF TRUTH|OWNER|ROLLBACK|APPROVAL'; then
  echo "::error::Sensitive PR lacks required evidence/source-of-truth/owner/rollback/approval information."
  exit 1
fi
