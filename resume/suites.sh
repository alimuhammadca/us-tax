# usage: suites.sh tag  -> runs backend full suite and UI full suite in parallel, prints both results
S=/c/Users/alimu/AppData/Local/Temp/claude/9ad50816dc0c7184/5c0ffef6-bfb2-4d3e-9785-5bf752aa5428/scratchpad
tag=$1
( cd /c/us-tax/us-tax-be && rm -rf target/surefire-reports && ./mvnw -q test > $S/mvn-$tag.log 2>&1; echo "mvn exit=$?" > $S/mvn-$tag.done ) &
( cd /c/us-tax/us-tax-ui && timeout 580 npx ng test --watch=false > $S/ng-$tag.log 2>&1; echo "ng exit=$?" > $S/ng-$tag.done ) &
wait
cat $S/mvn-$tag.done $S/ng-$tag.done
bash $S/sumsf.sh
cd /c/us-tax/us-tax-be && ls target/surefire-reports/TEST-*.xml | wc -l
grep -a "TOTAL" $S/ng-$tag.log | tail -1
sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $S/ng-$tag.log | grep -a "FAILED$" | head -20
