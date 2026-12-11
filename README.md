# Review Sensei stable release canary

A public test repository for [Review Sensei](https://github.com/malsabbagh/review-sensei). Use synthetic fixtures only. Do not add private code, production data, or credentials.

## Release qualification

1. Before moving `v6-stable`, test the immutable release candidate. Verify that both published Python wheels match the release commit, expected digests, and publishing identities.
2. Run a clean fixture PR and a fixture PR with a clear, intentional bug. Confirm that the review verdict matches the fixture and is tied to the exact PR head.
3. Confirm that a missing wheel, a wrong digest, or a wrong source commit stops the job before review. Stable must never build from source as a fallback.
4. After promotion, repeat the clean smoke check through the public `@v6-stable` reference. Record the release commit, both wheel digests, the PR heads, and the Actions runs.

The stable caller is not yet active. This repository does not currently gate releases.
