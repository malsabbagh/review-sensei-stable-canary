# Review Sensei stable release canary

A public test repository for [Review Sensei](https://github.com/malsabbagh/review-sensei). Use synthetic fixtures only. Do not add private code, production data, or credentials.

## Release qualification

1. Before moving `v6-stable`, test the immutable release candidate. Verify that both published Python wheels match the release commit, expected digests, and publishing identities.
2. Run a clean fixture PR and a fixture PR with a clear, intentional bug. Confirm that the review verdict matches the fixture and is tied to the exact PR head.
3. Confirm that a missing wheel, a wrong digest, or a wrong source commit stops the job before review. Stable must never build from source as a fallback.
4. After promotion, start fresh pull-request workflow runs through the public `@v6-stable` reference for **both** cases: clean `APPROVED` and required-fix `CHANGES_REQUESTED`. Confirm the resolved reusable workflow SHA and the same published wheel pair. Do not reuse the pre-promotion runs from the immutable release tag. Record the release commit, both wheel digests, the exact PR heads, and the Actions runs for both phases.

The stable caller is not yet active. This repository does not currently gate releases.

## Synthetic fixture PRs

Start each PR from the same canary base. Append one fixture from `fixtures/` to `duration.py`; do not include both in the same PR. The clean case measures whether a correct, small change can get approval. The required-fix case introduces an incorrect hours-to-seconds conversion. The package qualification gate should retain evidence for both exact PR heads, not merely count completed CI jobs.
