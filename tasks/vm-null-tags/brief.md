# Bug reports (Vein Miner, from a contributor's PR that no longer applies)
1. `/veinminer whitelist clear` throws when run from the server console or a command block: it asks the source for a player.
2. A config file whose `allowedTags` is null silently disables tag-based vein mining: normalising it collapses null to an empty set.

# Change
Non-player sources clear the global whitelist immediately (players still confirm). `normalize()` restores the default `allowedTags` when the field is null.

# Acceptance
`VeinMinerConfigTest` covers the null tags; `./gradlew build` and the Fabric GameTests green.
