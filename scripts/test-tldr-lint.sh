#!/usr/bin/env bash
# SPDX-License-Identifier: MIT

# This helper script was split out of function run_tests in test.sh
# so that it can be parallelized

checks="TLDR104"
case $1 in
  *ar*|*bn*|*fa*|*he*|*hi*|*ja*|*ko*|*lo*|*ml*|*ne*|*si*|*ta*|*th*|*tr*|*ur*)
    checks+=",TLDR003,TLDR004,TLDR015"
  ;;
  pages.ka|./pages.ka)
    checks+=",TLDR015"
  ;;
  *zh*)
    checks+=",TLDR003,TLDR004,TLDR005,TLDR015"
  ;;
  *en*)
    # Don't ignore anything for the `pages.en` symlink.
    checks=""
    # "pages.en" -> "pages"
    set -- "pages"
  ;;
esac
exec npx tldr-lint --ignore "$checks" "$1"
