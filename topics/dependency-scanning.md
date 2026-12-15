<!--
  TOPIC · Dependency scanning and bills of materials.
  Teaches: most of a system's code is other people's; direct and transitive dependencies (5 direct, 14 in all); the software bill of materials (SBOM) and its formats; known vulnerabilities (CVE identifiers, CVSS scores); what a scanner does; reading a scan: reachable or not, fix available or not; Log4Shell as the case.
  Needs:   security as a quality attribute.
  Demos:   none
  Program: topics/code/security/surface.py (part 2)
  Figures: sv-deps (tools/gen-security-figures.py)
  Budget:  ~11 min, 5 slides.
-->

### What is this system made of?

> On 9 December 2021 a flaw in the Java logging library Log4j was disclosed (CVE-2021-44228, "Log4Shell"): a logged string could make the server fetch and run remote code. Its severity score was 10.0, the maximum.

<small>National Vulnerability Database, CVE-2021-44228; Apache Logging Services, Log4j security advisories, December 2021</small>

--

## Most of the code is not yours

<div><img src="../../topics/figures/security/sv-deps.svg" style="height:300px" alt="A dependency graph. The ride service declares five packages: a web framework, a JSON library, a logging library, a database driver and a geography utility. These bring in nine more: an HTTP core, a TLS library, a template engine, a configuration loader, a mathematics library, an XML parser, a codec, an expression language and a YAML parser. Four carry a known vulnerability: the logging library with score 10.0, the YAML parser with 9.8, the XML parser with 7.5 and the codec with 5.3."></div>

- the team declared **5** dependencies; the service runs **14**
- **4** carry a known vulnerability; the team chose only **1** of those

--

## The bill of materials

<div class="def"><span class="tag">Definition (software bill of materials, SBOM)</span>

A machine-readable list of every component in a piece of software: name, version, supplier, and how the components depend on each other.

</div>

- standard formats: **CycloneDX** and **SPDX**
- produced by a tool from the build or the built artifact; answers "are we affected?" in minutes

Known vulnerabilities are cataloged publicly:

- a **CVE** (Common Vulnerabilities and Exposures) identifier names one vulnerability in one product
- a **CVSS** (Common Vulnerability Scoring System) score from 0 to 10 rates its severity: 9.0 and above is "critical"

--

## What a scanner does

1. lists the components (builds the bill of materials)
2. looks each one up in vulnerability databases
3. reports matches, with identifier, score and the version that fixes it

| Score | Component | How it got here | Fixed in |
| --- | --- | --- | --- |
| 10.0 | log-lib 2.14 | declared by the team | 2.17 |
| 9.8 | yaml-parser 1.26 | log-lib → config-loader → yaml-parser | 2.0 |
| 7.5 | xml-parser 2.7 | geo-utils → xml-parser | 2.9 |
| 5.3 | codec 1.9 | web-framework → http-core → codec | 1.13 |

The third column is what the team needs: **which of its own choices** to change.

--

## Reading a scan

| Question | Why it matters |
| --- | --- |
| is the vulnerable code **reachable** in this system? | many matches are in functions never called |
| is there a **fixed version**, and does upgrading break anything? | a finding with no fix needs a different response |
| is the match **right**? | name collisions give false positives |
| how **old** are the components overall? | age predicts both findings and upgrade pain |

- a scan reports **known** vulnerabilities in **listed** components: a clean scan is not a clean system
- a long list with no triage gets ignored; rank by reachability and exposure, as for any finding
- the measure to track: components with a critical finding and an available fix, and how long each has been open

