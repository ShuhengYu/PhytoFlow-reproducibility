# PhytoFlow software for peer review

This self-contained source selection requires no repository account. It includes
the application, browser interface, two plugins, demo generators, analysis code
and selected tests. No Git history, job directories, private configuration,
commercial software or unpublished reference sequences are required to try it.
The Python dependencies must be installed separately. No remote host is needed
for the two synthetic demos or for the figure check.

## Review on macOS

No desktop download is needed. Use Python for the local demos below.
For offline table checks see Additional file 3. The source package does
not include a prebuilt Mac app. See Additional file 1, First launch on macOS.

If you separately obtain a v0.5.2 desktop package, choose arm64 for Apple
silicon or x86_64 for Intel. Neither Mac package has an Apple Developer ID
signature or notarization. macOS may block first launch. Check the origin
and SHA-256 of the Mac ZIP against the trusted release record. Follow local
policy and https://support.apple.com/en-us/102445 for an unverified app.
Stop if the digest differs or macOS reports damage or malware. On a managed
Mac, consult your IT team. Keep system protections enabled.

## Quick start

Extract the complete ZIP. In the PhytoFlow directory, use Python 3.11 or 3.13
in an isolated virtual environment. Make its interpreter active before running

    python verify_review.py
    python -m pip install -r requirements.txt
    python -m pytest -q tests/test_local_pipeline_e2e.py tests/test_gene_family.py::test_local_gene_family_demo_e2e_via_api tests/test_validation_052.py
    python verify_review.py --figures
    python -m phytoflow.main --web

The integrity check needs only Python. On a headless Linux host, the tests
and figures do not require the native pywebview backend. If desktop dependencies
are unavailable, use the same requirements with the pywebview line omitted for
the browser option. A native desktop can also run python -m phytoflow.main.

In RNA-seq choose local demonstration data, run preflight, start the job and
inspect the report. Then start the local WRKY demo in Gene families. Use Plot
Studio to render a volcano plot, export a ZIP and follow its README for an
independent replay. Local demonstrations use synthetic data. They cannot
reproduce the experiments. The five plots under manuscript/figures are
regenerated from the original numerical snapshot, without refitting any model.
The wrapper calls plot() only, since only the archived S7-S10 test fixture is included. Use Additional file 1 for the submission text.

## Versions and boundaries

* The current application files come from Git commit 81f9b8e. This is the
  source of the refreshed 0.5.2 desktop binaries. The original tag at 780d250
  predates the refresh. Use the files in this ZIP for review.
* primary_051 contains the corresponding application source for 0.5.1
  (8934496), including the original workers and R engine. Run it from its
  own directory in a separate environment to avoid mixing imports.
* records/revisions.json gives full Git identifiers and tree identifiers.
  Its ZIP hashes describe the original full internal snapshots, not these
  selected files. SHA256SUMS.txt covers the actual contents supplied here.
* Measurements under docs/review_v0.5.1 and docs/review_v0.5.2 are from the
  verification snapshot 8f7a131. Earlier device records retain their own
  provenance. Use four_platforms.json for the final build and native checks.
* records/reference_inventory.tsv describes external files. The assembly
  and annotation resources remain with their providers. Check the exact
  file hashes before attempting any read-level replication.
* Additional file 3 supplies the statistical replay with its own instructions.
  It uses replacement crop row identifiers. The original scripts/compare
  directory documents the authors' experiments on unmodified archival tables.
  Those scripts require their original inputs and matching IDs and may require
  external programs, an archived server layout or a separate TBtools-II
  installation. Do not pass relabelled files to their original hash checks.
  This review copy does not distribute the full archive or the original
  machine-specific jobs. It can test the reporting statistics independently
  without that software.

The MIT license applies to the PhytoFlow code. Consult the licenses of the
external analysis tools and data separately. Neither GitHub access nor the
authors' server is required to follow the review instructions.

## Desktop retest on main

See records/Desktop_verification.md and records/CI_4770e03.json for Table S11.
The four new builds tested commit 4770e03. The distributed packages still use
81f9b8e. The source selection here retains that release version.
