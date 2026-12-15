<!--
  TOPIC · Dynamic scanning.
  Teaches: static and dynamic analysis; what a dynamic scanner does (crawl, observe passively, attack actively); passive and active scans; what scanners find (missing headers, cookie flags, exposed files, reflected input) and what they cannot (access-control and logic flaws); false positives and false negatives; authorization: scan only what you own or have written permission to test.
  Needs:   verification against a standard.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~10 min, 5 slides.
-->

### Dynamic scanning

> ZAP's baseline scan crawls the target for about a minute and reports what passive observation shows. It performs no attacks, and is meant to be safe to run on every build.

<small>ZAP (Zed Attack Proxy) documentation, "ZAP Baseline Scan"</small>

--

## Static and dynamic

| | Static analysis | Dynamic analysis |
| --- | --- | --- |
| Examines | the source or the built artifact | the **running** system, from outside |
| Sees | all code paths, including unreachable ones | only what it manages to reach |
| Typical findings | dangerous calls, hard-coded secrets, vulnerable components | missing protections in responses, inputs that are reflected or executed |
| Typical error | reports problems that cannot happen | misses pages it never found |

- dependency scanning is static; a scan of the deployed site is dynamic
- the two disagree usefully: each finds what the other cannot

--

## What a dynamic scanner does

1. **crawl**: follow links and forms to discover pages
2. **passive scan**: read every response for problems visible without attacking
3. **active scan**: send crafted inputs and watch for a reaction

| | Passive | Active |
| --- | --- | --- |
| Sends | ordinary requests | attack patterns |
| Finds | missing security headers, cookies without flags, version banners, mixed content | injection, cross-site scripting, path traversal |
| Risk to the target | that of a visitor | may change or destroy data |
| Time | minutes | hours |

--

## What it can and cannot find

| Finds well | Finds poorly or not at all |
| --- | --- |
| a cookie without the Secure or HttpOnly flag | rider A reading rider B's rides |
| missing headers that restrict framing and scripts | a refund without a second approval |
| a directory listing or a backup file | a session that survives sign-out |
| input reflected into a page unescaped | anything behind a sign-in it could not perform |

- a scanner does not know what a user **should** be allowed to do
- **false positives**: a header reported missing where it is not needed
- **false negatives**: every page the crawler never reached

--

## Authorization

Scanning is **sending attacks**. Do it only against:

- a system you own, running on your own machine, or
- a system whose owner has given **written permission**, with a scope and a time

In this course:

- the reference store, on your own laptop
- your project system: a test instance, with written permission
- never a production system; never anything at the university or a third party

Without permission an active scan is unauthorized access, whatever the intent.

