#!/usr/bin/env bash
# Regression check for lint.py. Clean fixtures must pass, slop fixtures must fail.
cd "$(dirname "$0")/.." || exit 1
fail=0
check () {
  local name=$1 lang=$2 profile=$3 want=$4
  if python3 scripts/lint.py "tests/$name.md" --lang "$lang" --profile "$profile" >/dev/null 2>&1; then
    got=pass
  else
    got=fail
  fi
  if [ "$got" = "$want" ]; then
    printf "  ok    %-12s expected %s\n" "$name" "$want"
  else
    printf "  BROKE %-12s expected %s, got %s\n" "$name" "$want" "$got"
    fail=1
  fi
}
check clean-en  en blog      pass
check clean-nl  nl blog      pass
check clean-de  de blog      pass
check technical en technical pass
check slop-en   en blog      fail
check slop-nl   nl blog      fail
check slop-de   de blog      fail
exit $fail
