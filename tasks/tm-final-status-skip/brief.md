# Review finding R6-Opus-1 (TuneMesh worker)
A request file the worker could not delete is listed and run again at once, appending its tracks to the playlist each time (512 entries in 10 s in a test). And the retry of a kept status drops the kept status even when the request deletion failed (2 entries became 4).

# Change
A request whose status is already final is never run again: the worker only retries deleting its request file (logging the id at most once a minute), and a kept status stays until the request file is gone. This must also close the window between writing the final status and deleting the request. Update docs/library-format.md.

# Interface (the owner's tests call exactly this)
`pub fn run_next(ctx: &mut Ctx, requests: Vec<Request>) -> bool` in `job.rs`: runs the oldest of `requests` that can run and returns whether one ran.

# Acceptance
Unit tests in the job module for both cases; `cargo clippy --all-targets -- -D warnings` and `cargo test -p tunemesh-worker` green (from `linux/`, inside `nix develop`).
