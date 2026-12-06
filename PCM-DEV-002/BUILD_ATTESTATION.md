# PCM-DEV-002 · Build attestation

Author PCM-DEV-001 / PORTABLE_DEVELOPER. Governing control `1dc39b07031dc623fbaba17ac6b3348db672ea8c`, handoff blob `d7c5aef2af46d714990076e246d9660aca540780`. Grant `d33be86656b4dc61cf008734d803833238be87f7`, blob `24db19c8240ffc35a4573e765dc045a1f0e6d4ec`.

| Object | Exact identity |
|---|---|
| Authorized branch baseline | `0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e` |
| Source S and sole parent | `e056e2dc33435eb14981f57c0d19faeae01de85d`, parent `0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e` |
| Source tree | `c206a563d4dfe1c9e9b771d44e22e13abcab158f` |
| Distribution D and sole parent | `43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740`, parent `e056e2dc33435eb14981f57c0d19faeae01de85d` |
| Distribution tree | `44b71599063e43cc28c244134f9686778fab8b75` |
| Protocol Git blob | `1f42462c4bbd8de6e7d1fbf00654e3878d7e6c8c` |
| Protocol SHA-256 | `abdaed11fcc406d7e84fecae26be6557f77533fcd63df271a4a9107c3dc1614a` |
| Internal manifest SHA-256 | `9ce32db8154ed81e49265b5721a8fe78980af646539eb528118ac648dfcf8183` |
| ZIP SHA-256 | `016009201d3f6e0334778846bbf94cb942a507bc80da4b732da4d9076aba2f98` |
| ZIP Git blob and length | `fe27152a89f33e47d301dece238aa992f057cd0d`, 78,271 bytes |
| Sidecar Git blob and length | `26c3f1bfc6476fc9032afedc28da50662fadc0e1`, 110 bytes |

Python 3.12.16, Git 2.56.1 on Linux. Two independent build invocations used two clean worktrees at the same source commit and toolchain with separate fresh output directories. The builder checked the pin, closed inventory, tracked and working bytes, ZIP profile, CRC and manifests. The files and digests matched byte for byte. D adds the reviewed ZIP and sidecar in `bootstrap/dist/successor/`. The before/after check covered scopes and blobs. Reproduction on another operating system remains unverified.

```sh
python3 -B tools/build_portable.py --repo . --revision e056e2dc33435eb14981f57c0d19faeae01de85d --output /path/to/new-directory
python3 -B -m unittest discover -s tests -v
```

All 53 tests passed on S. The suite ran 15 builder tests, 15 transfer tests and 23 pre-existing integrity tests on synthetic inputs. See `TEST_RUN.txt`. The existing ENF GitHub workflow is scoped separately. This evidence comes from the development executor.

## Pinned payload

`PAYLOAD.tsv` gives the path under `bootstrap/successor/`, Git blob ID, byte count and SHA-256 for every input. The inventory has 15 inputs plus the generated manifest. It contains all 14 document paths in R5 §9 and the optional bundled transfer validator. See `CHANGELOG.md` in the package for the deferred governance scope. The R5 reference is Git blob `34b52c0ce02850c6de7ee16a0fee38cb80020304` at baseline `0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e`.
