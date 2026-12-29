<a id="profile-top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner.dark.svg" />
  <img src="./assets/banner.light.svg" width="100%" alt="Ranjith Rosan — Python developer working on developer tools, local AI and open source" />
</picture>

### I build the checks that catch a bug before your users do.

Python developer in Chennai, India. I write developer tools and applied computer vision: a scanner that
finds dangerous patterns in an MCP server without executing it, an assistant that reasons on your own
machine, an editor that treats your files as plain text. Most of what I run into, I fix upstream — the
smallest defensible patch, with a test where the project has a harness, left on the thread until a
maintainer merges it.

Day job: machine learning and computer vision at **Accenture** · before that, a computer-vision intern at **SeeWise.AI**.

**[About me](#about)** · **[What I'm building](#building)** · **[Projects](#projects)** · **[Upstream receipts](#open-source)** · **[Live numbers](#stats)** · **[How I work](#method)** · **[LinkedIn](https://www.linkedin.com/in/ranjithrosan17)**

<!-- DYNAMIC:STATUS_LINE:START -->
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/status.dark.svg?v=f93f935a0d43" /><img width="100%" alt="Live status at 2026-12-29: 24 merged upstream, 12 upstream projects, 4 in review, 2,135 public contributions in 365 days, 50 stars on 18 original repositories." src="./assets/generated/status.light.svg?v=9bbfbeec3fae" /></picture>
<!-- DYNAMIC:STATUS_LINE:END -->

<a id="about"></a>

## About me

I'm **Ranjith Rosan**, a Python developer in **Chennai, India**. My work sits at the seam between
applied machine learning and the tooling that makes AI systems safe to run on your own machine:
detection pipelines for real footage at work, and — in my own projects — scanners that audit
model tooling without executing it, assistants that reason locally, and editors that treat your
files as plain text. Where I can, I fix things upstream: the smallest defensible patch, with a test
where the project has a harness, left on the thread until a maintainer merges it.

Three things I care about in every line of code I write:

- **Verifiable correctness** — a fix should start from a failing case and end with a test that
  would have caught it.
- **Tools that respect your machine** — local-first AI, no telemetry, no telemetry-by-another-name.
- **Claims that stop where the evidence stops** — what a project is *not* is written down right
  next to what it is.

Everything on this profile is generated from the live GitHub API and refreshed daily, so the
numbers you see are today's, not a screenshot from months ago. The card below is the live snapshot;
the chart underneath it is the real language footprint of my public repositories.

<!-- DYNAMIC:ABOUT_CARD:START -->
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/about.dark.svg?v=de36ac2abbc1" /><img width="100%" alt="About Ranjith Rosan: 50 stars across 18 original repositories, 24 merged upstream pull requests, 2135 public contributions in 365 days, and a current streak of 10 days. Snapshot 2026-12-29." src="./assets/generated/about.light.svg?v=c828cd3caf9b" /></picture>
<!-- DYNAMIC:ABOUT_CARD:END -->

### What I work with, live

<!-- DYNAMIC:SKILL_STACK:START -->
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/skills.dark.svg?v=1a90d0cd8fc5" /><img width="100%" alt="Live repository language footprint across 18 original public repositories; refreshed with the same daily snapshot as every other chart here." src="./assets/generated/skills.light.svg?v=af5eec7008a0" /></picture>
<!-- DYNAMIC:SKILL_STACK:END -->

<!-- DYNAMIC:WAVE:START -->
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/wave.dark.svg?v=17290be78e01" /><img width="100%" alt="Animated gradient section divider" src="./assets/generated/wave.light.svg?v=47875e2a4c30" /></picture>
<!-- DYNAMIC:WAVE:END -->

<a id="building"></a>

## What I'm building

<p align="center">
  <a href="https://github.com/RANJITHROSAN17/Vexar-MCP"><img src="./assets/vexar-motion.svg" width="32%" alt="Vexar-MCP — shield with a check mark" /></a>
  <a href="https://github.com/Quasynvo/Quasnooze"><img src="./assets/voice-motion.svg" width="32%" alt="Quasnooze — a voice waveform" /></a>
  <a href="https://github.com/RANJITHROSAN17/Wrytrove"><img src="./assets/editor-motion.svg" width="32%" alt="Wrytrove — a window with text lines" /></a>
</p>

**Vexar-MCP** — finds the tool handler that pipes a model-chosen string into `shell=True`, the schema the
model cannot route to, and the context-window tax of a fat tool catalogue. It reads code with `ast.parse`
and never executes it, so auditing someone else's server is safe; gate the result in CI under a named
policy, or export SARIF to the security tab. A file it could not read is reported as `n/a`, never as a pass.

<sub>Python 3.10+ · no runtime dependencies on 3.11+ · SARIF 2.1.0 · [code](https://github.com/RANJITHROSAN17/Vexar-MCP) · [live demo](https://ranjithrosan17.github.io/Vexar-MCP/) · [quick start](https://github.com/RANJITHROSAN17/Vexar-MCP#quick-start)</sub>

**Quasnooze** — ask a question, plan the day, search your notes, set a reminder, run a tool — through the
web, Windows voice, Telegram, Discord, Slack, Matrix or WhatsApp. Ollama does the reasoning on your own
machine. Every tool is risk-classified: read-only work runs, sensitive work asks first, and a result that
claims success is read back and marked `verified`, `contradicted` or honestly `unverified`.

<sub>Node.js 22+ · zero runtime dependencies · MIT · [code](https://github.com/Quasynvo/Quasnooze) · [live preview](https://quasynvo.github.io/Quasnooze/demo/) · [start in three steps](https://github.com/Quasynvo/Quasnooze#start-in-three-steps)</sub>

**Wrytrove** — a Windows editor for code, Markdown and plain text that keeps everything as ordinary
UTF-8 files: Rust/Tauri shell, CodeMirror 6, crash-safe draft journal, no telemetry. AI is
capability-gated, shows the bytes before they leave the machine, and can be turned off completely.

<sub>TypeScript · Rust · unsigned early preview — read the [signing notice](https://github.com/RANJITHROSAN17/Wrytrove#windows-installer-preview-exe) first · [code](https://github.com/RANJITHROSAN17/Wrytrove) · [live demo](https://ranjithrosan17.github.io/Wrytrove/) · [releases](https://github.com/RANJITHROSAN17/Wrytrove/releases)</sub>

**Two commands, no accounts.** Both are copied from the projects' own quick starts, so they are the ones
their maintainers test:

```bash
# Find unsafe patterns in an MCP server without running it (example server is in the repo)
pip install vexar-mcp
git clone --depth 1 https://github.com/RANJITHROSAN17/Vexar-MCP && cd Vexar-MCP
vexar-mcp scan examples/vulnerable_server.py

# The assistant's real panel with a canned brain — no model, no keys, about two seconds
git clone https://github.com/Quasynvo/Quasnooze && cd Quasnooze
npm run demo
```

---

<a id="projects"></a><a id="start-here"></a>

## Projects, live

Every card below is rendered by this repository from the GitHub API — stars, language and last push come
straight from the repository, not from a screenshot.

<!-- DYNAMIC:PROJECT_CARDS:START -->
<p align="center">
<a href="https://github.com/RANJITHROSAN17/Vexar-MCP"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/project-ranjithrosan17-vexar-mcp.dark.svg?v=69279ab292a2" /><img width="49%" alt="Vexar-MCP: 3 stars, 1 forks, Python, pushed 2026-12-26." src="./assets/generated/project-ranjithrosan17-vexar-mcp.light.svg?v=18bc1d53bd36" /></picture></a>
<a href="https://github.com/RANJITHROSAN17/vexar-autofix"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/project-ranjithrosan17-vexar-autofix.dark.svg?v=cdddeda8b9e7" /><img width="49%" alt="vexar-autofix: 3 stars, 0 forks, Python, pushed 2026-11-02." src="./assets/generated/project-ranjithrosan17-vexar-autofix.light.svg?v=a45c451b4fc9" /></picture></a>
<a href="https://github.com/Quasynvo/Quasnooze"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/project-quasynvo-quasnooze.dark.svg?v=23bdf0078c22" /><img width="49%" alt="Quasnooze: 12 stars, 20 forks, JavaScript, pushed 2026-12-29." src="./assets/generated/project-quasynvo-quasnooze.light.svg?v=94f580e97026" /></picture></a>
<a href="https://github.com/RANJITHROSAN17/Wrytrove"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/project-ranjithrosan17-wrytrove.dark.svg?v=0dc5568545e1" /><img width="49%" alt="Wrytrove: 3 stars, 6 forks, TypeScript, pushed 2026-12-28." src="./assets/generated/project-ranjithrosan17-wrytrove.light.svg?v=1e38cae8ad96" /></picture></a>
<a href="https://github.com/RANJITHROSAN17/dsa-mastery-plan-2026"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/project-ranjithrosan17-dsa-mastery-plan-2026.dark.svg?v=2da528ce4ef9" /><img width="49%" alt="DSA Mastery Plan 2026: 4 stars, 0 forks, JavaScript, pushed 2026-11-13." src="./assets/generated/project-ranjithrosan17-dsa-mastery-plan-2026.light.svg?v=930ce4d1e6d6" /></picture></a>
<a href="https://github.com/RANJITHROSAN17/cardiolens-3d-risk"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/project-ranjithrosan17-cardiolens-3d-risk.dark.svg?v=3ed33e98fe7d" /><img width="49%" alt="CardioLens 3D: 3 stars, 0 forks, JavaScript, pushed 2026-12-28." src="./assets/generated/project-ranjithrosan17-cardiolens-3d-risk.light.svg?v=e16aebfd89dd" /></picture></a>
</p>
<!-- DYNAMIC:PROJECT_CARDS:END -->

<details>
<summary><strong>All twelve featured projects, with the scope each one claims</strong></summary>

The hackathon builds and research prototypes are included here rather than in a separate table, so the
scope travels with the project: what it does, what it does not claim, and how recent it is.

<!-- DYNAMIC:PROJECTS:START -->
| Project | What it is | Stack | ★ | Language | Last push |
|---|---|---|---:|---|---|
| **[Vexar-MCP](https://github.com/RANJITHROSAN17/Vexar-MCP)** · [live demo](https://ranjithrosan17.github.io/Vexar-MCP/) | Security, schema and token-cost scanner for MCP servers — static analysis that never runs your code, CI policy gates, SARIF output, and an explicit 'n/a' when a scan could not read a file | Python · MCP · SARIF · GitHub Actions | 3 | Python | 2026-12-26 |
| **[vexar-autofix](https://github.com/RANJITHROSAN17/vexar-autofix)** · [live demo](https://ranjithrosan17.github.io/vexar-autofix/) | An MCP security agent that has to prove its own patches: the finding must drop, nothing else may break, the target's pytest suite must still pass (Nebius x NVIDIA hackathon build) | Python · NVIDIA Nemotron · Nebius Token Factory · MCP | 3 | Python | 2026-11-02 |
| **[Quasnooze](https://github.com/Quasynvo/Quasnooze)** · [live demo](https://quasynvo.github.io/Quasnooze/demo/) | A private, local-first personal AI assistant for Telegram, Discord, Slack, WhatsApp and the phone browser — permission-gated tools, reminders and token streaming | Node.js · Ollama · MCP · PWA · no mandatory runtime deps | 12 | JavaScript | 2026-12-29 |
| **[Wrytrove](https://github.com/RANJITHROSAN17/Wrytrove)** · [live demo](https://ranjithrosan17.github.io/Wrytrove/) | A calm, open-source Windows text and code editor with optional local AI suggestions; unsigned early preview | TypeScript · Rust · local AI | 3 | TypeScript | 2026-12-28 |
| **[DSA Mastery Plan 2026](https://github.com/RANJITHROSAN17/dsa-mastery-plan-2026)** · [live demo](https://ranjithrosan17.github.io/dsa-mastery-plan-2026/) | Pattern-first DSA roadmap — verified free LeetCode problems, pattern playbooks and a browser-only progress tracker | vanilla JS · GitHub Pages | 4 | JavaScript | 2026-11-13 |
| **[CardioLens 3D](https://github.com/RANJITHROSAN17/cardiolens-3d-risk)** · [live demo](https://ranjithrosan17.github.io/cardiolens-3d-risk/) | Research-only coronary-artery visualisation — interactive three.js schematic + scikit-learn baseline served from FastAPI, with a model card and documented limits (not for clinical use) | React · three.js · FastAPI · scikit-learn | 3 | JavaScript | 2026-12-28 |
| **[PixelProof](https://github.com/RANJITHROSAN17/PixelProof)** · [live demo](https://ranjithrosan17.github.io/PixelProof/) | A pull-request reviewer that installs, tests and screenshots the change, measures the pixel difference, then posts a review citing that evidence (Nebius AI Builder Hackathon build) | Python · NVIDIA Nemotron VL · Nebius Token Factory · GitHub Actions | 1 | Python | 2026-12-22 |
| **[ClinicLoop](https://github.com/RANJITHROSAN17/ClinicLoop)** · [live demo](https://ranjithrosan17.github.io/ClinicLoop/) | Voice scheduling and SMS waitlist recovery for small clinics — a cancelled slot is offered by text to the next eligible caller; demonstration on a fictional timetable (Twilio Voice AI Hackathon build) | TypeScript · Twilio ConversationRelay · Gemini · SQLite | 1 | TypeScript | 2026-12-24 |
| **[FleetMedic](https://github.com/RANJITHROSAN17/FleetMedic)** · [live demo](https://ranjithrosan17.github.io/FleetMedic/simulation.html) | Incident response for managed service providers — a model diagnoses, a deterministic control plane decides what is allowed and who approves; recovery is simulated (AWS MSP AI Hackathon build) | Python · Amazon Bedrock | 0 | Python | 2026-12-10 |
| **[AYASKANT / PARAKH](https://github.com/RANJITHROSAN17/ayaskant-kalpa-2026)** · [live demo](https://ranjithrosan17.github.io/ayaskant-kalpa-2026/) | Integrity monitoring between GNSS and magnetic-anomaly navigation — when the two disagree it names the channel it distrusts; synthetic and exploratory results, not flight-validated | Python | 1 | Python | 2026-12-20 |
| **[Grounding DINO Auto-Labelling](https://github.com/RANJITHROSAN17/GroundingDino)** | Zero-shot labelling for object-detection datasets — describe classes in English, review detections, export Pascal VOC | PyTorch · Grounding DINO · supervision | 6 | Jupyter Notebook | 2026-12-25 |
| **[YOLOv3 Custom Training](https://github.com/RANJITHROSAN17/yolov3)** | Step-by-step guide + notebook for training YOLOv3 on your own dataset with Darknet in Google Colab | Darknet · YOLOv3 · Colab | 6 | Jupyter Notebook | 2026-11-02 |
<!-- DYNAMIC:PROJECTS:END -->

<!-- DYNAMIC:MORE_REPOS:START -->
<sub>**Also public on this profile, just not featured above:** [linear-regression-machine-learning](https://github.com/RANJITHROSAN17/linear-regression-machine-learning) (Jupyter Notebook · ★5) · [rock-paper-scissors](https://github.com/RANJITHROSAN17/rock-paper-scissors) (HTML · ★5) · [musicgenre](https://github.com/RANJITHROSAN17/musicgenre) (Jupyter Notebook · ★4) · [career-forge](https://github.com/RANJITHROSAN17/career-forge) (Python · ★3) · [LiveBridge](https://github.com/RANJITHROSAN17/LiveBridge) (JavaScript · ★2) · [pixelproof-demo-app](https://github.com/RANJITHROSAN17/pixelproof-demo-app) (HTML) · [interactup-nexus-redesign](https://github.com/RANJITHROSAN17/interactup-nexus-redesign) (JavaScript)</sub>
<!-- DYNAMIC:MORE_REPOS:END -->

</details>

---

<a id="open-source"></a>

## Upstream receipts

Opening a pull request is easy. The number that means something is what a maintainer merged — so this
section counts only PRs with a real `merged_at`, links every one of them, and keeps unfinished work
labelled **in review** instead of rounding it up. Every counter below is a GitHub search you can open.

<!-- DYNAMIC:OSS_SUMMARY:START -->
> **98 pull requests to 53 external projects** · [**24 merged upstream**](https://github.com/search?q=type%3Apr%20author%3ARANJITHROSAN17%20is%3Amerged%20-user%3ARANJITHROSAN17%20-org%3AQuasynvo%20-org%3Apinchfoundry&type=pullrequests) · [**4 in review**](https://github.com/search?q=type%3Apr%20author%3ARANJITHROSAN17%20is%3Aopen%20-user%3ARANJITHROSAN17%20-org%3AQuasynvo%20-org%3Apinchfoundry&type=pullrequests)
>
> <sub>Counted on 29 Dec 2026; the linked numbers open the live GitHub search behind them. 🟣 merged upstream &nbsp;·&nbsp; 🟢 open and in review, not counted as landed.</sub>

### Recent upstream milestones

- **2026-11-23** · kubeflow/mcp-server · [fix(ci): harden E2E dependency cache isolation](https://github.com/kubeflow/mcp-server/pull/440)
- **2026-10-26** · CrossGL/crosstl · [Refuse HLSL dx::MaybeReorderThread for targets other than Direct3D](https://github.com/CrossGL/crosstl/pull/3050)
- **2026-10-21** · prakhar1605/Opencollab-mcp · [fix(client): add shared github_get_all paginator and paginate issue timelines](https://github.com/prakhar1605/Opencollab-mcp/pull/216)
<!-- DYNAMIC:OSS_SUMMARY:END -->

<!-- DYNAMIC:OSS_TABLE:START -->
| Project | What my PRs touch | 🟣 Merged | 🟢 In review | Latest |
|---|---|---:|---:|---|
| <img src="https://github.com/CrossGL.png?size=40" width="18" height="18" alt="CrossGL logo" /> **CrossGL**<br /><sub>[CrossGL/crosstl](https://github.com/CrossGL/crosstl) · ★2.6k</sub> | Shader transpiler (GLSL/HLSL/Metal/SPIR-V/Slang/WGSL) — backend lowering, resource binding & provenance, conformance harness | 10 | · | 🟣&nbsp;[#3050](https://github.com/CrossGL/crosstl/pull/3050) |
| <img src="https://github.com/kubeflow.png?size=40" width="18" height="18" alt="kubeflow logo" /> **Kubeflow**<br /><sub>[kubeflow/mcp-server](https://github.com/kubeflow/mcp-server) · ★73</sub> | MCP server for Kubeflow Trainer — training-lifecycle fix (wait_for_training), E2E CI cache isolation | 2 | · | 🟣&nbsp;[#440](https://github.com/kubeflow/mcp-server/pull/440) |
| <img src="https://github.com/ultralytics.png?size=40" width="18" height="18" alt="ultralytics logo" /> **Ultralytics**<br /><sub>[ultralytics/yolov3](https://github.com/ultralytics/yolov3) · ★11k</sub> | YOLOv3 object detection — requirements fix | 1 | · | 🟣&nbsp;[#2333](https://github.com/ultralytics/yolov3/pull/2333) |
| <img src="https://github.com/aws-samples.png?size=40" width="18" height="18" alt="aws-samples logo" /> **Amazon Web Services**<br /><sub>[aws-samples/step-functions-workflows-collection](https://github.com/aws-samples/step-functions-workflows-collection) · ★281</sub> | AWS Step Functions workflow collection — template update | 1 | · | 🟣&nbsp;[#283](https://github.com/aws-samples/step-functions-workflows-collection/pull/283) |
| <img src="https://github.com/prakhar1605.png?size=40" width="18" height="18" alt="prakhar1605 logo" /> **Opencollab MCP**<br /><sub>[prakhar1605/Opencollab-mcp](https://github.com/prakhar1605/Opencollab-mcp) · ★49</sub> | Contribution-matchmaking MCP — shared GitHub paginator, closing-PR vs. plain-mention detection | 2 | · | 🟣&nbsp;[#216](https://github.com/prakhar1605/Opencollab-mcp/pull/216) |
| <img src="https://github.com/golang-cafe.png?size=40" width="18" height="18" alt="golang-cafe logo" /> **Golang Cafe**<br /><sub>[golang-cafe/job-board](https://github.com/golang-cafe/job-board) · ★228</sub> | Go job board — golangci-lint workflow updates | 2 | · | 🟣&nbsp;[#121](https://github.com/golang-cafe/job-board/pull/121) |

<sub>Plus 6 earlier merged PRs in smaller projects — [see every upstream-merged PR](https://github.com/search?q=type%3Apr%20author%3ARANJITHROSAN17%20is%3Amerged%20-user%3ARANJITHROSAN17%20-org%3AQuasynvo%20-org%3Apinchfoundry&type=pullrequests).</sub>
<!-- DYNAMIC:OSS_TABLE:END -->

<!-- DYNAMIC:OSS_DETAILS:START -->
<details>
<summary><strong>Every featured pull request, grouped by project</strong></summary>

#### <img src="https://github.com/CrossGL.png?size=40" width="18" height="18" alt="CrossGL logo" /> CrossGL — [CrossGL/crosstl](https://github.com/CrossGL/crosstl) · 10 merged · 0 in review

- 🟣 Merged · 2026-10-26 · [Refuse HLSL dx::MaybeReorderThread for targets other than Direct3D](https://github.com/CrossGL/crosstl/pull/3050)
- 🟣 Merged · 2026-10-25 · [Keep integer min and max integer in CUDA and HIP output](https://github.com/CrossGL/crosstl/pull/3067)
- 🟣 Merged · 2026-10-25 · [Wrap 8- and 16-bit scalar integer arithmetic in GLSL](https://github.com/CrossGL/crosstl/pull/3041)
- 🟣 Merged · 2026-10-25 · [Preserve resource provenance for pointer-bearing aggregate members](https://github.com/CrossGL/crosstl/pull/3046)
- 🟣 Merged · 2026-10-25 · [Bind multiple input buffers in the conformance harness](https://github.com/CrossGL/crosstl/pull/2937)
- 🟣 Merged · 2026-10-25 · [Keep generated include order when formatting with clang-format](https://github.com/CrossGL/crosstl/pull/3056)
- 🟣 Merged · 2026-10-25 · [Assign implicit WGSL resources to the lowest free bindings](https://github.com/CrossGL/crosstl/pull/3037)
- 🟣 Merged · 2026-10-25 · [fix(slang): lower bitCount, findMSB, findLSB and bitfieldReverse](https://github.com/CrossGL/crosstl/pull/3047)
- 🟣 Merged · 2026-10-25 · [Declare CrossGL storage buffers as structured buffers in Slang](https://github.com/CrossGL/crosstl/pull/2943)
- 🟣 Merged · 2026-10-21 · [Fix parser hang on unterminated shader declarations](https://github.com/CrossGL/crosstl/pull/2443)

#### <img src="https://github.com/kubeflow.png?size=40" width="18" height="18" alt="kubeflow logo" /> Kubeflow — [kubeflow/mcp-server](https://github.com/kubeflow/mcp-server) · 2 merged · 0 in review

- 🟣 Merged · 2026-11-23 · [fix(ci): harden E2E dependency cache isolation](https://github.com/kubeflow/mcp-server/pull/440)
- 🟣 Merged · 2026-11-10 · [fix(trainer): stop wait_for_training early when the job is already Complete](https://github.com/kubeflow/mcp-server/pull/479)

#### <img src="https://github.com/ultralytics.png?size=40" width="18" height="18" alt="ultralytics logo" /> Ultralytics — [ultralytics/yolov3](https://github.com/ultralytics/yolov3) · 1 merged · 0 in review

- 🟣 Merged · 2025-06-06 · [Update requirements.txt](https://github.com/ultralytics/yolov3/pull/2333)

#### <img src="https://github.com/aws-samples.png?size=40" width="18" height="18" alt="aws-samples logo" /> Amazon Web Services — [aws-samples/step-functions-workflows-collection](https://github.com/aws-samples/step-functions-workflows-collection) · 1 merged · 0 in review

- 🟣 Merged · 2023-09-04 · [Update template.yaml](https://github.com/aws-samples/step-functions-workflows-collection/pull/283)

#### <img src="https://github.com/prakhar1605.png?size=40" width="18" height="18" alt="prakhar1605 logo" /> Opencollab MCP — [prakhar1605/Opencollab-mcp](https://github.com/prakhar1605/Opencollab-mcp) · 2 merged · 0 in review

- 🟣 Merged · 2026-10-21 · [fix(client): add shared github_get_all paginator and paginate issue timelines](https://github.com/prakhar1605/Opencollab-mcp/pull/216)
- 🟣 Merged · 2026-10-20 · [fix(issues): distinguish closing PRs from plain mentions in check_issue_availability](https://github.com/prakhar1605/Opencollab-mcp/pull/215)

#### <img src="https://github.com/golang-cafe.png?size=40" width="18" height="18" alt="golang-cafe logo" /> Golang Cafe — [golang-cafe/job-board](https://github.com/golang-cafe/job-board) · 2 merged · 0 in review

- 🟣 Merged · 2023-05-03 · [Update golangci-lint.yml](https://github.com/golang-cafe/job-board/pull/121)
- 🟣 Merged · 2023-05-02 · [Update golangci-lint.yml](https://github.com/golang-cafe/job-board/pull/119)

</details>
<!-- DYNAMIC:OSS_DETAILS:END -->

<details>
<summary><strong>Latest merged and in-review pull requests</strong></summary>

<!-- DYNAMIC:RECENT_PRS:START -->
- 🟢 In review · 2026-12-28 · [gh-164579: Declare perf trampoline markers as arrays, not pointers](https://github.com/python/cpython/pull/164588) in [python/cpython](https://github.com/python/cpython)
- 🟢 In review · 2026-12-25 · [gh-164572: Handle IDLE subprocess restart timeout](https://github.com/python/cpython/pull/164590) in [python/cpython](https://github.com/python/cpython)
- 🟢 In review · 2026-12-07 · [feat(augmentation): add extraction language hint for fact extraction](https://github.com/MemoriLabs/Memori/pull/666) in [MemoriLabs/Memori](https://github.com/MemoriLabs/Memori)
- 🟢 In review · 2026-12-07 · [feat(search): optional exponential recency decay for recall ranking](https://github.com/MemoriLabs/Memori/pull/665) in [MemoriLabs/Memori](https://github.com/MemoriLabs/Memori)
- 🟣 Merged · 2026-11-23 · [fix(ci): harden E2E dependency cache isolation](https://github.com/kubeflow/mcp-server/pull/440) in [kubeflow/mcp-server](https://github.com/kubeflow/mcp-server)
- 🟣 Merged · 2026-11-10 · [fix(trainer): stop wait_for_training early when the job is already Complete](https://github.com/kubeflow/mcp-server/pull/479) in [kubeflow/mcp-server](https://github.com/kubeflow/mcp-server)
- 🟣 Merged · 2026-10-26 · [Refuse HLSL dx::MaybeReorderThread for targets other than Direct3D](https://github.com/CrossGL/crosstl/pull/3050) in [CrossGL/crosstl](https://github.com/CrossGL/crosstl)
- 🟣 Merged · 2026-10-25 · [Keep integer min and max integer in CUDA and HIP output](https://github.com/CrossGL/crosstl/pull/3067) in [CrossGL/crosstl](https://github.com/CrossGL/crosstl)
- 🟣 Merged · 2026-10-25 · [Wrap 8- and 16-bit scalar integer arithmetic in GLSL](https://github.com/CrossGL/crosstl/pull/3041) in [CrossGL/crosstl](https://github.com/CrossGL/crosstl)
- 🟣 Merged · 2026-10-21 · [fix(client): add shared github_get_all paginator and paginate issue timelines](https://github.com/prakhar1605/Opencollab-mcp/pull/216) in [prakhar1605/Opencollab-mcp](https://github.com/prakhar1605/Opencollab-mcp)
- 🟣 Merged · 2026-10-20 · [fix(issues): distinguish closing PRs from plain mentions in check_issue_availability](https://github.com/prakhar1605/Opencollab-mcp/pull/215) in [prakhar1605/Opencollab-mcp](https://github.com/prakhar1605/Opencollab-mcp)
- 🟣 Merged · 2025-06-06 · [Update requirements.txt](https://github.com/ultralytics/yolov3/pull/2333) in [ultralytics/yolov3](https://github.com/ultralytics/yolov3)
<!-- DYNAMIC:RECENT_PRS:END -->

</details>

---

<a id="stats"></a>

## Live numbers

[![Profile refresh workflow](https://github.com/RANJITHROSAN17/RANJITHROSAN17/actions/workflows/update-profile.yml/badge.svg?branch=main)](https://github.com/RANJITHROSAN17/RANJITHROSAN17/actions/workflows/update-profile.yml) · [How these charts are generated](./docs/AUTOMATION.md) · [The data behind them](./data/profile-snapshot.json)

<!-- DYNAMIC:VISUAL_PULSE:START -->
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/pulse.dark.svg?v=47e8f1b50844" /><img width="100%" alt="24 external PRs merged; 4 in review; 12 upstream projects landed; 50 stars on 18 original repositories; 11 followers. Snapshot 2026-12-29." src="./assets/generated/pulse.light.svg?v=8e005251311f" /></picture>
<!-- DYNAMIC:VISUAL_PULSE:END -->

<!-- DYNAMIC:CONTRIBUTION_GRAPH:START -->
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/contributions.dark.svg?v=dcae12d4ca21" /><img width="100%" alt="2135 public contributions in the last 365 days; 66 active days; current streak 10 days; longest streak in this window 27 days." src="./assets/generated/contributions.light.svg?v=940d8464572a" /></picture>
<!-- DYNAMIC:CONTRIBUTION_GRAPH:END -->

<!-- DYNAMIC:INSIGHT_CHARTS:START -->
<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/upstream.dark.svg?v=9759d401d6f2" /><img width="49%" alt="Upstream PR outcomes: 24 merged, 4 open, 70 closed unmerged." src="./assets/generated/upstream.light.svg?v=a2d678f8697e" /></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/languages.dark.svg?v=0762870d81e9" /><img width="49%" alt="GitHub language bytes across original public repositories; forks and archived repositories excluded. Byte share is not skill proficiency." src="./assets/generated/languages.light.svg?v=e7826dee42c0" /></picture>
</p>
<!-- DYNAMIC:INSIGHT_CHARTS:END -->

<sub>**How to read these:** merged means accepted upstream; in review means still open. Language share is
repository bytes, not skill. The calendar counts public activity only. The date on the first chart is when
the data was collected — the badge shows whether the workflow that collects it is healthy.</sub>

---

<a id="method"></a>

## How I work — and where the claims stop

**Reproduce first, patch second.**

1. Start from a failing case: a command, a link, an input that shows the bug.
2. Make the smallest change that fixes it. No drive-by refactors in someone else's repository.
3. Add a test where the project has a harness, and say what the fix does *not* cover.
4. Stay on the thread — answer review, rebase, and don't disappear when CI turns red.

That method has been the same in a shader transpiler (backend lowering and resource binding), a trainer
lifecycle bug in an MCP server, a Go lint workflow and a YOLOv3 requirements pin. Different languages,
same four steps.

**Where the claims stop.** Half the work of a good README is saying what the thing is not:

- **CardioLens 3D** is a research visualisation with a [documented model card](https://github.com/RANJITHROSAN17/cardiolens-3d-risk/blob/main/docs/model-card.md) — not a clinical tool.
- **FleetMedic** recovery is simulated on synthetic telemetry; **ClinicLoop** runs on a fictional timetable.
- **PixelProof** reviews need your own API keys ([example review](https://github.com/RANJITHROSAN17/pixelproof-demo-app/pull/3)); **AYASKANT / PARAKH** results are synthetic and not flight-validated.
- **Wrytrove** is an unsigned early preview — verify the release before installing it.
- **Vexar-MCP** findings and coverage are static analysis, not a security certification.

---

<a id="contribute"></a>

## Contribute

Each of these three projects has a small, well-scoped task with the file, the reproduction and the test
command written down:

<!-- DYNAMIC:COMMUNITY:START -->
| Project | First issue | Stable release | Community |
|---|---|---|---|
| Vexar-MCP | [#88 test config : document mixed-type ignore lists before changi](https://github.com/RANJITHROSAN17/Vexar-MCP/issues/88) | [v0.3.0 · 2026-11-01](https://github.com/RANJITHROSAN17/Vexar-MCP/releases/latest) | [Merged PRs](https://github.com/RANJITHROSAN17/Vexar-MCP/pulls?q=is%3Apr+is%3Amerged+sort%3Aupdated-desc) |
| Quasnooze | [#440 feat desktop : high-contrast Signal Ribbon palette following](https://github.com/Quasynvo/Quasnooze/issues/440) | [v1.0.0 · 2026-12-28](https://github.com/Quasynvo/Quasnooze/releases/latest) | [Merged PRs](https://github.com/Quasynvo/Quasnooze/pulls?q=is%3Apr+is%3Amerged+sort%3Aupdated-desc) |
| Wrytrove | [#162 feat i18n : complete the command. catalog so the 13 shortcut](https://github.com/RANJITHROSAN17/Wrytrove/issues/162) | [Releases](https://github.com/RANJITHROSAN17/Wrytrove/releases) | [Merged PRs](https://github.com/RANJITHROSAN17/Wrytrove/pulls?q=is%3Apr+is%3Amerged+sort%3Aupdated-desc) |
<!-- DYNAMIC:COMMUNITY:END -->

- **[Three starter tasks in TypeScript, JavaScript and Python](./docs/FIRST_CONTRIBUTIONS.md)** — read the
  function, confirm the current behaviour, then propose the smallest patch.
- **[Unassigned good first issues across all three projects](https://github.com/search?type=issues&q=is%3Aissue+is%3Aopen+no%3Aassignee+label%3A%22good+first+issue%22+repo%3ARANJITHROSAN17%2FVexar-MCP+repo%3AQuasynvo%2FQuasnooze+repo%3ARANJITHROSAN17%2FWrytrove)**
- **Contributor graphs:** [Vexar-MCP](https://github.com/RANJITHROSAN17/Vexar-MCP/graphs/contributors) · [Quasnooze](https://github.com/Quasynvo/Quasnooze/graphs/contributors) · [Wrytrove](https://github.com/RANJITHROSAN17/Wrytrove/graphs/contributors)
- Guides: [Vexar-MCP](https://github.com/RANJITHROSAN17/Vexar-MCP/blob/main/CONTRIBUTING.md) asks for a **Quantifiable Impact** section in every PR · [Quasnooze](https://github.com/Quasynvo/Quasnooze/blob/main/CONTRIBUTING.md) · [Wrytrove](https://github.com/RANJITHROSAN17/Wrytrove/blob/main/CONTRIBUTING.md)

**First contribution?** Open a demo, find a mismatch with the docs, and report the steps, the expected
result and the actual result. Remove private code, credentials and personal details from examples.
Want release notes only? **Watch → Custom → Releases** on any repository.

---

<a id="experience"></a>

## Background

| Role | Organisation | Focus |
|---|---|---|
| **Analyst** | **Accenture** | Machine learning and computer vision |
| **Computer Vision Intern** | **SeeWise.AI** | Detecting protective equipment, people and machinery |
| **Open-source contributor** | Independent | Backend lowering, MCP servers, CI pipelines and conformance harnesses — [what landed](#open-source) |

<a id="stack"></a>

### Tools I actually use

- **Python and ML** — FastAPI, NumPy, pandas, PyTorch, OpenCV
- **Applications** — TypeScript, React, Vite, C++, SQL
- **Shipping and testing** — GitHub Actions, Docker, Linux, Kubeflow, pytest, SARIF

---

<a id="contact"></a>

## Say hello

**[Message me on LinkedIn](https://www.linkedin.com/in/ranjithrosan17)** — it is the one inbox I check.
Good reasons to write: a Python or developer-tooling problem, an MCP server you want reviewed, applied
computer vision, or a bug in one of the projects above. If you opened an issue and did not hear back,
ping me there with the link.

<a id="last-refresh"></a>

<!-- DYNAMIC:UPDATED:START -->
<sub>Scheduled to refresh **daily at 00:17 UTC** by [GitHub Actions](https://github.com/RANJITHROSAN17/RANJITHROSAN17/actions/workflows/update-profile.yml). Last successful data snapshot: **29 Dec 2026, 16:01 UTC**. On GitHub since 2021 · 23 public repositories (including forks and this profile). Charts use GitHub REST + GraphQL; no third-party chart service.</sub>
<!-- DYNAMIC:UPDATED:END -->

[![Back to top](./assets/footer.svg)](#profile-top)
