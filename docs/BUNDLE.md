# Official stdlib Bundle

The **only** producer of the official stdlib Bundle is the root repository entry
`scripts/build-stdlib.py` with the root config `scripts/stdlib-bundle.json`. This
domain aggregate owns the catalog and pinned child commits; it must never build a
second Bundle or keep a second manifest.

- Published modules come from the `modules/` directory of every `active`
  `kind = "stdlib"` component pinned in this repository.
- `tests/` never enters the Bundle; symlinks, submodules and case/NFC collisions
  are refused.
- Version changes are explicit: the same version with different content fails the
  producer's baseline check.
- The Bundle is an independent release line (`bundle-vX.Y.Z` tag on the public
  `marqdo-std` repository); updating it must not force a CLI or MQDH version bump.
