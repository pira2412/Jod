#!/bin/bash
# รันเทสต์ทั้งหมดบน Postgres ในเครื่อง (ไม่แตะฐานข้อมูลจริง): bash tests/run.sh
# ต้องมี: Postgres ที่เปิดอยู่ (createdb, psql), Node, Google Chrome, python3 -m pip install playwright
set -euo pipefail
cd "$(dirname "$0")/.."
R=$PWD W=${TMPDIR:-/tmp}/jod-test SRV=
export CHROME=${CHROME:-$([ "$(uname)" = Darwin ] && echo '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' || echo /usr/bin/google-chrome)}
psql -Xlqt >/dev/null || { echo 'ต่อ Postgres ในเครื่องไม่ได้ เปิด Postgres ก่อน'; exit 1; }
mkdir -p "$W" /tmp/shots
[ -d "$W/node_modules/pg" ] || npm i --silent --prefix "$W" pg
trap '[ -z "$SRV" ] || kill $SRV 2>/dev/null || true' EXIT
fresh(){ dropdb --if-exists "$1" 2>/dev/null; createdb "$1"; for f in tests/local.sql supabase/migrations/*.sql; do psql -qX -v ON_ERROR_STOP=1 -d "$1" -f "$f" >/dev/null; done; }
bad=0
echo '== สิทธิ์ข้อมูล'
fresh jod_test_access; out=$(psql -X -d jod_test_access -f tests/access.sql 2>&1)
if grep -q FAIL <<<"$out" || [ "$(grep -c 'ERROR:' <<<"$out")" != 6 ]; then echo "$out"; bad=1; else echo ผ่าน; fi
for t in e2e bugs pots two; do
  echo "== $t"; fresh jod_test_$t; : >"$W/$t.log"
  (cd "$W" && exec node "$R/tests/server.mjs" jod_test_$t >"$W/$t.log" 2>&1) & SRV=$!
  for i in {1..50}; do grep -q '^up' "$W/$t.log" && break; sleep .1; done
  python3 tests/$t.py >"$W/$t.out" 2>&1 && echo "ผ่าน $(grep -c '^OK' "$W/$t.out") ข้อ" || { grep -v '^OK' "$W/$t.out"; bad=1; }
  kill $SRV 2>/dev/null; wait $SRV 2>/dev/null || true; SRV=
done
[ $bad = 0 ] && echo 'ผ่านทั้งหมด push ได้' || { echo 'มีเทสต์ไม่ผ่าน อย่าเพิ่ง push'; exit 1; }
