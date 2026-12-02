# K0NEO maintenance branch

This is an **unofficial, attribution-preserving maintenance effort** for
[JS8Call Utilities V2 by Mark Bumstead, M0IAX](https://github.com/m0iax/JS8CallUtilities_V2).

## Authorship and provenance

- **Original application and design:** Mark Bumstead, M0IAX. Original repository: https://github.com/m0iax/JS8CallUtilities_V2
- **Subsequent contributors:** Credited through the original Git commit history and applicable source notices.
- **K0NEO maintenance:** Reliability, compatibility, tests, and integration improvements by K0NEO and any additional credited contributors.
- **Starting baseline:** [K0NEO TCP API branch](https://github.com/k0neo/JS8CallUtilities_V2/tree/tcp-api-support), commit `ab666b8557c7a1b7a0c5d5088fec1e50cfeb2670`; TCP contribution also proposed to upstream as [PR #25](https://github.com/m0iax/JS8CallUtilities_V2/pull/25).

This project is not presented as an official M0IAX release, and no claim of authorship is made over the original program.

## Licensing status — unresolved

As reviewed on 2026-12-02, the upstream repository does not contain an explicit software license or clearly stated redistribution permission. A public GitHub repository is **not** automatically open-source licensed. Attribution alone does not grant permission to relicense or distribute derivative releases.

**Do not add a license purporting to cover upstream code, distribute installers/binaries, or present this fork as a separately licensed release until the necessary permission or other legal basis has been established.** Seek written licensing clarification from M0IAX. Any license for independently authored files must be clearly scoped to those files only.

## Development policy

- Maintain the original author attribution, repository history, and upstream references.
- Keep the verified devbox production setup separate from experimental branches and test environments.
- Test API messages using mocks or local simulated endpoints, **never a live transmitter** during automated tests.
- Treat `TX.SEND_MESSAGE` and other transmission-capable commands as safety-critical.
- No automatic transmissions by default; explicitly test configuration and fail-safe behavior.
- Make one small, reviewable change at a time, verify it, and retain rollback paths.
- Do not disrupt the working JS8Call TCP API or JS8Call-to-CQRLOG UDP logging paths.

## Initial maintenance backlog

1. Add offline regression tests for TCP JSON framing, command generation, and non-transmitting behavior.
2. Repair GPSD Python compatibility without requiring invasive system-wide package changes.
3. Eliminate indefinite waits on the UDP path; add timeouts and clear errors.
4. Harden GPS fix validation and listener lifecycle, including clean shutdown.
5. Separate GUI event handling from blocking network and GPS operations.
6. Validate and isolate configuration and packaging; support explicit, safe defaults.
7. Audit APRS, SMS, and other external service integrations against current protocols.

## Verified deployment reference

The current, tested K0NEO deployment is documented in the separate
[Field Manual](https://github.com/k0neo/field_manual/blob/main/radio/digital/js8call-utilities-devbox.md).
Its working configuration is **not** the development test environment.
