# usage: [LANE=2] e2e.sh tag spec1 spec2 ...   one playwright call per spec, sequential; ONE runner per lane (a lock file per lane).
# Lane 1 = the account in e2e/.env; lane 2 = e2e/.env.lane2 (a second account - data is per user, so the lanes share backend and UI).
S=/c/Users/alimu/AppData/Local/Temp/claude/9ad50816dc0c7184/5c0ffef6-bfb2-4d3e-9785-5bf752aa5428/scratchpad
LANE=${LANE:-1}
tag=$1; shift
lock=$S/e2e-lane$LANE.lock
if [ -f $lock ] && kill -0 $(cat $lock) 2>/dev/null; then echo "REFUSED: lane $LANE already has a runner (pid $(cat $lock))" | tee $S/e2e-$tag-summary.log; echo ALLDONE >> $S/e2e-$tag-summary.log; exit 9; fi
echo $$ > $lock
trap 'rm -f $lock' EXIT
cd /c/us-tax/us-tax-be/e2e
if [ "$LANE" = 2 ]; then set -a; . ./.env.lane2; set +a; fi
: > $S/e2e-$tag-summary.log
for sp in "$@"; do
  f=$(ls tests/$sp.spec.ts 2>/dev/null)
  [ -z "$f" ] && { echo "$sp: NOT FOUND" >> $S/e2e-$tag-summary.log; continue; }
  out=test-results-$tag-l$LANE-$(date +%s)
  npx playwright test --workers=1 --output=$out --reporter=line $(basename $f) > $S/e2e-$tag-$sp.log 2>&1
  rc=$?
  res=$(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $S/e2e-$tag-$sp.log | grep -aE '^ *[0-9]+ (passed|failed|flaky|skipped|did not run)' | tr -s ' ' | tr '\n' ' ')
  echo "$sp: exit=$rc $res" >> $S/e2e-$tag-summary.log
done
echo ALLDONE >> $S/e2e-$tag-summary.log
