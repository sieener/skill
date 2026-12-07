# The canonical install block

One install story, one wording. `README.md`, `.changeset/*`, and every page under `docs/` must say **this** and nothing else. Change it here first, then propagate.

## Managed installs first

Lead with installs that update themselves. Fall back to skills.sh, labelled "manual updates", only for agents that have no such install. Call a route managed only if it updates without the user running a command. Put any one-time opt-in beside its install command. Never promise "instant".

Every plugin route installs from this repo's own marketplace, `.claude-plugin/marketplace.json` and `plugin.json`; Claude Code's official marketplace, `claude-plugins-official`, lists upstream's `mattpocock-skills`, not this fork. Those routes reinstall only when the `version` in `plugin.json` changes. The Release workflow runs `npm run version`, which copies that field from `package.json`, so users get a release when the "chore: version skills" PR merges.

| Agent         | Route                            | Updates itself?                                                  |
| ------------- | -------------------------------- | ---------------------------------------------------------------- |
| Claude Code   | `@sieener-skill` marketplace     | Yes, after turning on auto-update for the marketplace in `/plugin` |
| Codex         | `@sieener-skill` marketplace     | Yes, at startup, by default                                      |
| Copilot CLI   | `@sieener-skill` marketplace     | Yes, after a one-time `autoUpdate: true`                         |
| VS Code       | Chat: Install Plugin From Source | Yes, daily, by default                                           |
| Gemini CLI    | `gemini skills install` (copies) | No. A Gemini extension would need a flat `skills/<name>/` layout |
| Everyone else | skills.sh                        | No. Run `npx skills update`, and re-run `add` for new skills     |

Sources (2026-10-08): Codex `core-plugins/src/manager.rs`; Copilot [cli-config-dir-reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference); VS Code `pluginAutoUpdate.ts`; Gemini `skillLoader.ts`.

Nobody has run Auggie, Droid, Qwen or Goose against this repo, so they stay on skills.sh until someone does.

## This fork

`README.md` carries this block near the top.

<canonical-block name="fork">

This repository is a fork of [mattpocock/skills](https://github.com/mattpocock/skills). Pick one of the two routes.

With `npx skills` (editable files, manual updates):

```bash
npx skills@latest add sieener/skill                 # choose from the skills
npx skills@latest add sieener/skill --list          # list them without installing
npx skills@latest add sieener/skill --skill <name>  # one skill
npx skills@latest add sieener/skill@vX.Y.Z          # pinned to a release tag
```

As a Claude Code plugin, from this repo's own marketplace:

```bash
claude plugin marketplace add sieener/skill
claude plugin install mattpocock-skills@sieener-skill
```

The blocks under Installation below install this fork too.

| Feature | `npx skills` | Plugin |
| --- | --- | --- |
| Engineering and productivity skills | Yes | Yes |
| Misc skills | Yes | No: not in the skills list in `plugin.json` |
| In-progress skills | Hidden from a default install; name one with `--skill <name>` | No: not in the skills list in `plugin.json` |
| Codex invocation policy (`agents/openai.yaml`) | Yes, copied with each skill | Yes, ships in each skill folder |

</canonical-block>

## Claude Code

<canonical-block name="claude-code">

```bash
claude plugin marketplace add sieener/skill
claude plugin install mattpocock-skills@sieener-skill
```

Does not update itself until you turn on auto-update for the `sieener-skill` marketplace in `/plugin`.

</canonical-block>

## Codex

<canonical-block name="codex">

```bash
codex plugin marketplace add sieener/skill
codex plugin add mattpocock-skills@sieener-skill
```

Updates itself at startup.

</canonical-block>

## GitHub Copilot (CLI and VS Code)

Use the marketplace, not `copilot plugin install sieener/skill`. Copilot has deprecated direct repo installs, and they can't auto-update. The `extraKnownMarketplaces` entry follows the documented schema, but nobody has run it yet.

<canonical-block name="copilot">

```bash
copilot plugin marketplace add sieener/skill
copilot plugin install mattpocock-skills@sieener-skill
```

Then, once, add to `~/.copilot/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "sieener-skill": { "source": { "source": "github", "repo": "sieener/skill" }, "autoUpdate": true }
  }
}
```

In VS Code, run **Chat: Install Plugin From Source** and enter `https://github.com/sieener/skill`. It updates daily.

</canonical-block>

## Gemini CLI

Gemini doesn't read `.claude-plugin`, and `--path` takes one bucket. One install per promoted bucket gives exactly the promoted set (27 skills, verified 2026-10-07).

<canonical-block name="gemini">

```bash
gemini skills install https://github.com/sieener/skill.git --path skills/engineering
gemini skills install https://github.com/sieener/skill.git --path skills/productivity
```

Re-run both commands to update.

</canonical-block>

## Every other agent, or editable files (skills.sh)

`-a` preselects the agent. Each agent in the comment was run on 2026-10-07. Prefer skills.sh to an agent's own repo installer, such as `amp skill add` or `pi install git:…`, because those also pull in `misc/` and `in-progress/`. `npx skills update` skips skills added upstream since `add`, so the block tells users to re-run `add`.

<canonical-block name="other-agents">

```bash
npx skills@latest add sieener/skill -a <agent>  # cursor, opencode, devin, windsurf, amp, pi; omit -a to choose
```

When the installer asks which skills to take, include `setup-agent-skills`. To update, run `npx skills@latest update`, and re-run `add` to pick up new skills.

</canonical-block>

Use the single-skill form wherever one skill is named on its own. `docs/` pages don't use this block, because ai-hero renders the install widget above the page body. See [writing-docs.md](./writing-docs.md).

<canonical-block name="skills-sh-one-skill">

```bash
npx skills@latest add sieener/skill --skill=<name>
```

```bash
npx skills@latest update <name>
```

</canonical-block>

`skills@latest` is the pinned spelling everywhere.

## The two routes are exclusive

The plugin is a managed, read-only bundle you subscribe to. skills.sh writes files you own and edit. Installing both leaves the user with every skill twice: always say "pick one".
