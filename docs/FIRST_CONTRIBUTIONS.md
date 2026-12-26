# First contributions

These are small investigations based on the source reviewed on 26 December 2026. The examples describe individual functions. Check the current default branch and linked issues before starting. If the behavior has changed, look for a missing regression test before proposing a patch.

## Wrytrove · TypeScript

[#154 Handle missing tabs in Close Others](https://github.com/RANJITHROSAN17/Wrytrove/issues/154) · Check the current status and comments before starting.

**What should happen when a tab disappears before Close Others runs?**

In [tab-ops.ts](https://github.com/RANJITHROSAN17/Wrytrove/blob/main/src/tab-ops.ts), call `tabsToCloseOthers([{id: "a"}, {id: "b"}], "missing")`. Both tabs are returned as close targets. The neighboring `tabsToCloseRight` returns an empty list for a missing pivot.

1. [Check related work](https://github.com/RANJITHROSAN17/Wrytrove/issues?q=tabsToCloseOthers) and ask whether the two operations should follow the same rule.
2. In [tab-ops.test.ts](https://github.com/RANJITHROSAN17/Wrytrove/blob/main/tests/tab-ops.test.ts), cover an empty list, a missing ID and a valid ID. Confirm the input array stays unchanged.
3. Run `npm ci` and `npx vitest run tests/tab-ops.test.ts`. Report helper results separately from any behavior reproduced in the editor.

[Contribution guide](https://github.com/RANJITHROSAN17/Wrytrove/blob/main/CONTRIBUTING.md)

## Quasnooze · JavaScript

**What should a verification message say when the detail is missing?**

In [verify.js](https://github.com/Quasynvo/Quasnooze/blob/main/src/verify.js), `describeVerification({status: "unverified"})` returns `unverified — undefined`.

1. [Check related work](https://github.com/Quasynvo/Quasnooze/issues?q=describeVerification). Propose displaying the status alone when details are absent.
2. In [verify.test.js](https://github.com/Quasynvo/Quasnooze/blob/main/test/verify.test.js), cover missing, blank and populated details. Keep the existing status wording and the empty result for an absent verification object.
3. Run `node --test test/verify.test.js`. Keep the change confined to formatting. A missing detail must never upgrade a verification status.

[Contribution guide](https://github.com/Quasynvo/Quasnooze/blob/main/CONTRIBUTING.md)

## Vexar-MCP · Python

[#88 Test mixed configuration lists](https://github.com/RANJITHROSAN17/Vexar-MCP/issues/88) · Check the current status and comments before starting.

**Should configuration lists accept numeric entries?**

In [config.py](https://github.com/RANJITHROSAN17/Vexar-MCP/blob/main/src/vexar_mcp/config.py), `_as_str_list(["MCP001", 42], "ignore")` returns `["MCP001", "42"]`. The same helper handles exclusions and rule packs.

1. [Check related work](https://github.com/RANJITHROSAN17/Vexar-MCP/issues?q=non-string). Ask the maintainer whether conversion is intentional before proposing a breaking change.
2. Start with tests documenting current behavior for a single string, a string list, an empty list, numbers and booleans. Check how the public configuration loader handles each case.
3. Follow the [development setup and measurement requirements](https://github.com/RANJITHROSAN17/Vexar-MCP/blob/main/CONTRIBUTING.md). Run `pytest --cov=vexar_mcp --cov-report=term-missing` before and after. Report the actual coverage difference.

## Before opening a pull request

Share the smallest example, the observed output and the expected result in the project’s issue tracker. Mention the test command and wait for agreement on behavior if compatibility is unclear. Use synthetic inputs and omit personal data, credentials and private project files.
