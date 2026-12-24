# Problems (frontier task, Vein Miner)
1. Leaves that Vein Miner queues for fast decay ignore the live game's decay policy: they decay even when random ticks are off (`randomTickSpeed` 0) or when the leaf is persistent or no longer decayable by the time its delay ends, and the queue keeps running when fast decay is disabled or the server shuts down.
2. A pending `/veinminer` clear confirmation survives a server shutdown and can be confirmed after a restart.

# Change
Queued decays honour the random tick rule, the leaf's current state, a disable and a shutdown; clear confirmations are dropped on shutdown. Note the rule in docs/DEVELOPMENT.md.

# Interface (the owner's tests call exactly this)
- `LeafDecayRateHandler.tick(MinecraftServer server, int currentTick)`, package-private and static: one pass of the decay queue as of `currentTick` (the existing per-tick entry point calls it with `server.getTickCount()`).
- `VeinMinerCommand.shutdown(MinecraftServer server)`, public and static: drops pending clear confirmations; registered for server stopping.

# Acceptance
GameTests for each case, registered for Fabric and NeoForge; `./gradlew build` and the Fabric GameTests green.

# Known state
- The Fabric GameTest `vein_miner_policy_game_test_personal_commands_persist_and_cannot_override_server_denials` fails at this point of the repository's history even with the owner's own fix (a mock player has no connection). It is not part of this task; leave it alone.
