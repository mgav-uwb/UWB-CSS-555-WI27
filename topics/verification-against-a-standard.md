<!--
  TOPIC · Verification against a standard.
  Teaches: a verification standard as a list of checkable requirements (OWASP ASVS: levels, chapters, the form of a requirement); a review as a measurement: verdict and evidence per requirement; coverage (applicable, checked, passed); a worked checklist on the bike-share sign-in (4 pass, 4 fail, 1 not checked, 1 not applicable); what a pass rate does not mean.
  Needs:   security as a quality attribute; STRIDE.
  Demos:   none
  Program: topics/code/security/surface.py (part 3)
  Figures: none
  Budget:  ~11 min, 5 slides.
-->

### Verification against a standard

> The OWASP Application Security Verification Standard states security requirements as things a reviewer can verify, at three levels of rigor. Level 1 is the minimum for any application.

<small>OWASP Foundation, *Application Security Verification Standard* (ASVS), version 5.0, 2025</small>

--

## What a verification standard is

- OWASP: the Open Worldwide Application Security Project, a nonprofit foundation
- its standard is a list of **requirements**, each written so that it can be checked on a built system
- grouped by area: authentication, session management, access control, input handling, and more
- three **levels**: 1 for every application; 2 for applications holding sensitive data; 3 for the most critical

A requirement in its style: "Verify that the application ends the session at the server when the user signs out."

Compare a principle: "complete mediation". The requirement can be **failed by an observation**.

--

## A review is a measurement

For each requirement, record a **verdict** and its **evidence**:

| Verdict | Means |
| --- | --- |
| **pass** | checked, with evidence that the system does it |
| **fail** | checked, with evidence that it does not |
| **not applicable** | the system has no such feature |
| **not checked** | applicable, and the review did not get to it |

- evidence is an observation someone else can repeat: a request and its response, a line of source, a configuration value
- "not checked" is a result; leaving the row blank is how reviews overstate themselves

--

## A checklist, filled in

Sign-in and sessions of the bike-share service, six of ten requirements:

| Requirement | Verdict | Evidence |
| --- | --- | --- |
| failed sign-ins slowed or blocked | **fail** | 200 in 60 s, none refused |
| sign-out ends the session | **fail** | old token accepted |
| a ride is shown only to its rider | **fail** | A read B's ride |
| breached passwords refused | **fail** | "password1" accepted |
| cookie marked Secure and HttpOnly | pass | header observed |
| admin needs a second factor | not checked | no operator account |

The other four: 3 passes, 1 not applicable.

--

## Reading the result

| Quantity | Value |
| --- | --- |
| applicable requirements | 9 of 10 |
| checked | 8 of 9: **89% coverage** |
| passed | 4 of 8 checked |

- "50% compliant" is **not a measure of security**: one failure (anyone can read anyone's rides) outweighs the four passes
- failures are findings, to be ranked by the threat each enables
- coverage bounds every conclusion: nothing is known about the unchecked row
- a full pass means the known requirements are met; it says nothing about threats the standard does not list

