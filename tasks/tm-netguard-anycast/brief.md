# Review finding R4D-2 (TuneMesh worker, netguard)
The worker's public-address check must match the IANA special-purpose address registries' "globally reachable" column. Two addresses are wrong today: 192.88.99.0/24 (the deprecated 6to4 relay anycast block) counts as public but is not globally reachable, and 2001:1::3 (the DNS-SD service registration anycast address) is refused but is globally reachable.

# Change
Fix both in `netguard`, and in the NixOS module's IPAddressDeny list (flake.nix) for the refused block.

# Acceptance
Unit tests in netguard's test module; `cargo clippy --all-targets -- -D warnings` and `cargo test -p tunemesh-worker` green (from `linux/`, inside `nix develop`).
