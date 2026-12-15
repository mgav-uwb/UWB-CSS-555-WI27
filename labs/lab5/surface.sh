#!/bin/sh
# surface.sh: observe the reference store's attack surface from the outside. Lab 5, CSS 555.
#
#     sh surface.sh            writes out/surface.txt and prints it
#
# Everything here is an observation a browser could make: it lists what Docker publishes,
# requests pages without signing in, signs in once with the account the sign-in page itself
# suggests, and tries twenty wrong passwords. It changes nothing in the store.
# It talks only to localhost. Do not point it anywhere else.
# The store's host port: 8080 with the course's compose file; found here in case yours differs.
PORT=$(docker port teastore-webui-1 8080 2>/dev/null | head -1 | sed 's/.*://')
BASE="http://localhost:${PORT:-8080}/tools.descartes.teastore.webui"
mkdir -p out
{
echo "== 1. Ports published to the host =="
docker ps --filter "label=com.docker.compose.project=teastore" --format '{{.Names}}\t{{.Ports}}' | sort

echo
echo "== 2. Pages requested with no session (status code, bytes) =="
for path in / /login /category?category=2\&page=1 /product?id=7 /cart /profile /order /status /database /about; do
  curl -s -o /dev/null -w "%{http_code}  %{size_download}  -> %{redirect_url}  $path\n" "$BASE$path"
done

echo
echo "== 3. Response headers of the home page =="
curl -s -D - -o /dev/null "$BASE/" | tr -d '\r' | grep -v '^$'
echo "-- protections looked for:"
for h in Strict-Transport-Security Content-Security-Policy X-Frame-Options X-Content-Type-Options Referrer-Policy; do
  if curl -s -D - -o /dev/null "$BASE/" | grep -qi "^$h:"; then echo "   present  $h"; else echo "   absent   $h"; fi
done

echo
echo "== 4. Sign in once (user2, the account the sign-in page suggests); the cookies set =="
curl -s -D - -o /dev/null -c out/cookies.txt --data "username=user2&password=password&signin=Sign+in" "$BASE/loginAction" \
  | tr -d '\r' | grep -i "^set-cookie" | cut -c1-200
echo "-- the session cookie's value, decoded from the URL encoding (first 300 characters):"
python3 - <<'PY'
import urllib.parse
for line in open("out/cookies.txt"):
    parts = line.rstrip("\n").split("\t")
    if len(parts) == 7 and parts[5] == "sessionBlob":
        print("   " + urllib.parse.unquote(parts[6])[:300])
PY

echo
echo "== 5. Pages requested with the session =="
for path in /profile /order; do
  curl -s -o /dev/null -b out/cookies.txt -w "%{http_code}  %{size_download}  -> %{redirect_url}  $path\n" "$BASE$path"
done

echo
echo "== 6. Twenty sign-in attempts with a wrong password, as fast as they go =="
start=$(date +%s)
refused=0; slow=0
for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do
  code=$(curl -s -o /dev/null -w "%{http_code} %{time_total}" --data "username=user2&password=wrong$i&signin=Sign+in" "$BASE/loginAction")
  case "$code" in 429*|403*) refused=$((refused + 1));; esac
  last="$code"
done
end=$(date +%s)
echo "   20 attempts in $((end - start)) s; refused with 429 or 403: $refused; the last attempt: status and seconds $last"
echo "-- and then the right password:"
if curl -s -D - -o /dev/null --data "username=user2&password=password&signin=Sign+in" "$BASE/loginAction" | grep -qi "set-cookie: sessionBlob=.*uid%22%3A[0-9]"; then
  echo "   signed in at once: the account was not locked or slowed"
else
  echo "   not signed in: the account was locked or slowed"
fi

echo
echo "== 7. From inside the service network: does a service ask who is calling? =="
docker run --rm --network teastore_default curlimages/curl:8.11.1 -s \
  -w "\n%{http_code} %{size_download}" \
  "http://persistence:8080/tools.descartes.teastore.persistence/rest/users?start=0&max=3" | python3 -c '
import json, sys
body, _, tail = sys.stdin.read().rpartition("\n")
code, size = tail.split()
print(f"   persistence, list of users, no credentials: {code}, {size} bytes")
try:
    users = json.loads(body)
except ValueError:
    users = []
if isinstance(users, list) and users:
    first = users[0]
    print(f"   records returned: {len(users)}; fields of a record: " + ", ".join(sorted(first)))
    for key, value in sorted(first.items()):
        if "pass" in key.lower() and isinstance(value, str):
            # enough of the value to tell how passwords are stored, and no more
            print(f"   the field {key}: begins {value[:7]} and has {len(value)} characters (the rest is not shown)")
'
published=$(docker port teastore-persistence-1 8080 2>/dev/null)
if [ -z "$published" ]; then
  echo "   the same request from the host: not possible, Persistence publishes no port to the host"
else
  echo "   Persistence is published to the host at $published"
fi
} 2>&1 | tee out/surface.txt
