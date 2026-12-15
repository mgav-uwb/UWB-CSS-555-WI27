#!/bin/sh
# scan.sh: the two scanners of Lab 5, each run from its own container. CSS 555.
#
#     sh scan.sh components     known-vulnerable components in the WebUI image  (out/components.txt)
#     sh scan.sh baseline       passive baseline scan of the store's pages      (out/baseline.txt, out/baseline.html)
#
# "baseline" is the PASSIVE scan: it follows links for one minute and inspects the responses.
# It sends no attack requests. It is aimed at the store's own container, by name, on the
# store's own network, and cannot reach anything else by that name. Do not change the target.
mkdir -p out
case "$1" in
  components)
    # The image is read from the local Docker daemon; the vulnerability database is downloaded on first use.
    for format in json table; do
      docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v teastore_trivy_cache:/root/.cache/ \
        aquasec/trivy:latest image --quiet --scanners vuln --severity HIGH,CRITICAL --format $format \
        descartesresearch/teastore-webui > out/components.$format
    done
    mv out/components.table out/components.txt
    echo "image built: $(docker image inspect descartesresearch/teastore-webui --format '{{.Created}}' | cut -c1-10)"
    python3 summarize.py out/components.json
    echo "full report: out/components.txt"
    ;;
  baseline)
    docker run --rm --network teastore_default -v "$PWD/out:/zap/wrk:rw" ghcr.io/zaproxy/zaproxy:stable \
      zap-baseline.py -t http://webui:8080/tools.descartes.teastore.webui/ -m 1 -r baseline.html > out/baseline.txt 2>&1
    grep -E "^(WARN|FAIL|PASS|INFO)|FAIL-NEW|WARN-NEW" out/baseline.txt | grep -v "^PASS" | cut -c1-150
    echo "passed rules: $(grep -c '^PASS' out/baseline.txt); full report: out/baseline.html"
    ;;
  *)
    echo "usage: sh scan.sh components | baseline"; exit 2
    ;;
esac
