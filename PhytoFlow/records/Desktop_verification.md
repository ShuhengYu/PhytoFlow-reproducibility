# Desktop verification for Table S11

The distributed v0.5.2 packages use 81f9b8ee3b6dc933838c7287a08cf75a7dd469b9.
The original tag points to 780d250d00661a6468dee3fe374465f293ad5000.
We retested main at 4770e0354b81521969d3c616f72b711909c29e08.
The application, tests and build specifications matched the release source.
Across 170 paths, 166 matched in content and mode. The four exceptions are
listed in CI_4770e03.json. The workflow snapshots in workflows/ are for reference.

* [Standard packages](https://github.com/ShuhengYu/PhytoFlow/actions/runs/49067953039/attempts/1) passed 119 tests per platform
  with four warnings. Checks after extraction covered two demos, 24 previews
  and 72 layouts per platform.
* [Native diagnostics](https://github.com/ShuhengYu/PhytoFlow/actions/runs/49067987668/attempts/1) used a separate entry point.
  File and directory selection, cancellation, saving and replay of an exported
  volcano plot passed on all four systems. PNG pixels matched within each
  platform. Linux used Xvfb. End-user installation remains untested.

To check Table S11 offline, open CI_4770e03.json. Match standard.targets by
platform to native.targets. Compare the first 12 characters of each package
digest below with Table S11. The artifact digest identifies the upload container.

| Platform | Published package SHA-256 | CI package SHA-256 |
| --- | --- | --- |
| Windows-x64 | 1efd78bbd9bc7c3cdff18072a8430cab7e57bf6445d2561ee557e197ff7f252f | 2f29222a475d48922e65d7f74daec9da66a5dcbf6876388aa602e548b3801c66 |
| macOS-x86_64 | b4542f701db60654dc8c0883b8ec6c2c5e478e8e6e3ccf60310893dd3b9b442b | bdbb9c3be765508f8e6ee9e78c99898e6fe914891440a620b15f9fa06005334f |
| Linux-x64 | 48377b5c71342f87dd3060c3c38e4c9aafcf2edce6855cd56392c7e2b7bdadc3 | 45fbca2365e0e59fded908324222efcb5ce61bcb2ac631e90ad4167fa981544b |
| macOS-arm64 | ef78831396ab32271b475a9af3409b1d934eea4b80c4206391bf7664659353bf | 2d03aef92303886c980f53d059ab172824fffc619bfefc107c05637b128b3fdd |

CI package digests come from build logs. We compared upload metadata with
GitHub records and retrieved the four native reports. We did not independently
rehash the rebuilt packages locally. The rebuilds were not published. These
checks did not rerun the biological analyses.
