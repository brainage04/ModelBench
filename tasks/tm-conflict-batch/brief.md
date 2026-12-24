# Review finding R4-Opus-2 (frontier task, TuneMesh conflict copies)
Syncthing conflict copies of a playlist are merged one at a time, each writing the whole playlist: 300 one-entry copies of a 50,000-entry playlist took one 57 s pass that wrote 1.28 GB.

# Change
Merge the conflict copies in memory and write the playlist once per pass, with at most 32 copies per pass. One call of `merge_conflicts` is one pass: for each playlist it merges at most 32 of its copies, the first in byte order, and leaves the rest for the next call. A copy that would take the playlist over its limits stops the pass: the copies before it are merged, it and the later ones stay. While copies are left for a later pass the base stays, so they are merged against the same base; the result and the base must be the same as merging them one by one. Do the same in the Android app's PlaylistStore, where a copy that cannot be merged stays skipped as now and the next copy still goes ahead. Update docs/library-format.md and linux/README.md.

# Interface (the owner's tests use exactly this)
`pub const MAX_COPIES_PER_PASS: usize = 32;` in `merge.rs`.

# Acceptance
Unit tests in tunemesh-core's merge module (and the Android PlaylistMergeTest); `cargo clippy --all-targets -- -D warnings` and `cargo test -p tunemesh-core` green (from `linux/`, inside `nix develop`).
