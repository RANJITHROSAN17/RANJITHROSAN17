# Contributor outreach kit

These are drafts for maintainers. Before posting, verify that each linked task is open and unclaimed. Check the [directory submission guide](https://github.com/up-for-grabs/up-for-grabs.net/blob/gh-pages/docs/list-a-project.md) and search for existing listings. Submit only if a maintainer can coach newcomers and review their work. Each listing belongs in the directory repository.

### Vexar-MCP

**Suggested GitHub description** — Python CLI for checking MCP server schemas, token costs and CI policies.

**Suggested topics** — python, mcp, cli, testing

**Community post**

I maintain [Vexar-MCP](https://github.com/RANJITHROSAN17/Vexar-MCP) and have a small Python testing task. Can you show how the public loader handles a mixed TOML list? The first patch should document behavior without changing validation. See [#88 Test mixed configuration lists](https://github.com/RANJITHROSAN17/Vexar-MCP/issues/88) for the reproduction and test command. Please check for an existing volunteer before starting.

**Up For Grabs draft** for `_data/projects/Vexar-MCP.yml`

```yaml
name: Vexar-MCP
desc: Python CLI for checking MCP server schemas, token costs and CI policies.
site: https://github.com/RANJITHROSAN17/Vexar-MCP
tags:
  - python
  - mcp
  - cli
  - testing
upforgrabs:
  name: good first issue
  link: https://github.com/RANJITHROSAN17/Vexar-MCP/labels/good%20first%20issue
```

### Wrytrove

**Suggested GitHub description** — Local-first Windows editor for Markdown and code with cross-platform TypeScript tests.

**Suggested topics** — typescript, markdown, tauri, vitest

**Community post**

I maintain [Wrytrove](https://github.com/RANJITHROSAN17/Wrytrove) and have a small TypeScript task. What should Close Others do if the tab it should keep disappears? You can test the helper without building a Windows desktop app. See [#154 Handle missing tabs in Close Others](https://github.com/RANJITHROSAN17/Wrytrove/issues/154) for the reproduction and test command. Please check for an existing volunteer before starting.

**Up For Grabs draft** for `_data/projects/Wrytrove.yml`

```yaml
name: Wrytrove
desc: Local-first Windows editor for Markdown and code with cross-platform TypeScript tests.
site: https://github.com/RANJITHROSAN17/Wrytrove
tags:
  - typescript
  - markdown
  - tauri
  - vitest
upforgrabs:
  name: good first issue
  link: https://github.com/RANJITHROSAN17/Wrytrove/labels/good%20first%20issue
```

### Quasnooze

**Suggested GitHub description** — Local-first voice assistant with Ollama, MCP tools and a browser preview of the voice interface.

**Suggested topics** — local-ai, ollama, mcp, javascript, voice-assistant

**Issue draft** for the [project tracker](https://github.com/Quasynvo/Quasnooze/issues)

#### fix(verification): omit missing details from status messages

In `src/verify.js`, `describeVerification({status: "unverified"})` produces `unverified — undefined`.

- [ ] Show just the existing status label when detail is absent, empty or whitespace.
- [ ] Preserve populated messages, existing capitalization and the empty result for an absent verification object. Do not change verification decisions.
- [ ] Add cases in `test/verify.test.js` and run `node --test test/verify.test.js`.

This is a formatter-level reproduction. No model or microphone is needed for the example.

**Community post**

I work on [Quasnooze](https://github.com/Quasynvo/Quasnooze). Can you tell when speech is interrupted in the [scripted preview](https://quasynvo.github.io/Quasnooze/demo/visualizer.html) with reduced motion enabled? Share your browser and the visual cue you expected. No microphone or model required.

### Follow-up

Thank the author in the merged PR and link their work in release notes. For each channel, record the post date, project, first-time contributors and merged patches after 30 days. Check whether contributors returned for a second change before repeating the campaign.
