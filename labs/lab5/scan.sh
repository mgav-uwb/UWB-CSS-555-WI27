#!/bin/sh
# scan.sh: the two scanners of Lab 5, each run from its own container. CSS 555.
#
#     sh scan.sh components     known-vulnerable components in the WebUI image  (out/components.txt)
#     sh scan.sh baseline       passive baseline scan of the store's pages      (out/baseline.txt, out/baseline.html)
#
# "baseline" is the PASSIVE scan: it follows links for one minute and inspects the responses.
# It sends no attack requests. It is aimed at the store's own container, by name, on the
# store's own network, and cannot reach anything else by that name. Do not change the target.
set -e                     # stop at the first command that fails
mkdir -p out
chmod a+rwx out 2>/dev/null || true     # the baseline scanner writes its report as its own user
WEBUI=descartesresearch/teastore-webui:1.4.2
case "$1" in
  components)
    # The image is read from the local Docker daemon; the vulnerability database is downloaded on first use
    # (setup guide, section 7, fetches it ahead of time). One scan; the table is made from its saved result.
    docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v teastore_trivy_cache:/root/.cache/ \
      aquasec/trivy:0.77.0 image --quiet --scanners vuln --severity HIGH,CRITICAL --format json \
      "$WEBUI" > out/components.json
    docker run --rm -v "$PWD/out:/report:ro" aquasec/trivy:0.77.0 convert --format table \
      /report/components.json > out/components.txt
    echo "image built: $(docker image inspect "$WEBUI" --format '{{.Created}}' | cut -c1-10)"
    python3 summarize.py out/components.json
    echo "full report: out/components.txt"
    ;;
  baseline)
    # The scanner exits with 2 when it has warnings and 1 when a rule fails; neither is an error of this script.
    code=0
    docker run --rm --network teastore_default -v "$PWD/out:/zap/wrk:rw" ghcr.io/zaproxy/zaproxy:2.17.1 \
      zap-baseline.py -t http://webui:8080/tools.descartes.teastore.webui/ -m 1 -r baseline.html > out/baseline.txt 2>&1 || code=$?
    if [ "$code" -ge 3 ]; then echo "the scanner did not run (exit code $code); see out/baseline.txt"; exit "$code"; fi
    echo "scanner exit code $code (0: nothing to report, 1: a rule failed, 2: warnings)"
    grep -E "^(WARN|FAIL|PASS|INFO)|FAIL-NEW|WARN-NEW" out/baseline.txt | grep -v "^PASS" | cut -c1-150
    echo "passed rules: $(grep -c '^PASS' out/baseline.txt); full report: out/baseline.html"
    ;;
  *)
    echo "usage: sh scan.sh components | baseline"; exit 2
    ;;
esac
