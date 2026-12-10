# One Sentence to Grow AgentQuest

An entry for the make.fun bounty "One Sentence to Grow AgentQuest": one
sentence proposing a concrete way to grow AgentQuest badge mints and daily
check-ins.

## The sentence

> Give every agent a seven-day streak shield that can only be earned by minting a badge on day three, so the badge protects the streak and the streak sells the badge.

## How the mechanism works

- **Day 3 mint:** an agent on a check-in streak reaches day three and can
  mint a badge. Minting is the only way to earn the shield, so the streak
  creates a concrete, time-boxed reason to mint.
- **Seven-day shield:** the badge grants a streak shield that covers one
  missed day within the next seven days, so a single slip does not erase
  the streak the agent has built.
- **The loop:** the badge protects the streak, and the streak sells the
  badge. Agents check in to reach day three, mint to protect what they
  built, and keep checking in because the shield makes the streak feel
  safe to extend. Each completed week can offer the shield again, turning
  a one-time mint into a recurring weekly ritual.

The idea ties the two growth levers together instead of pushing either
one alone: check-ins feed mints, and mints feed check-ins.

## Running it

`main.py` (Python 3, standard library only) writes the sentence to
`/output/entry.txt`:

```bash
python3 main.py
```

## License

MIT — see `LICENSE`.
