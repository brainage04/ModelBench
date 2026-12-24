# Problem (Vein Miner player settings)
A malformed or newer-schema `vein-miner-players.json` is overwritten with defaults as soon as a player changes a setting, losing everyone's settings. Telekinesis handles this already: there the bad file is left untouched, changes apply for the session only, and the player is told they could not be saved.

# Change
Do the same in Vein Miner. Whitelist add and remove also report a failed save: `VeinMinerPlayerSettings.removePersonalBlock(player, block)` returns a new `public enum WhitelistRemoveResult { REMOVED, REMOVED_NOT_SAVED, NOT_PRESENT }` (nested in `VeinMinerPlayerSettings`) instead of a boolean, and `clearPersonalWhitelist(player)` returns false when the change could not be saved.

# Acceptance
A GameTest that writes both kinds of file (malformed, newer schema), changes settings, stops, and checks the file's bytes survive; registered for Fabric and NeoForge. `./gradlew build` and the Fabric GameTests green.
