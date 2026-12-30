<img src="plugins/obsdog/assets/icon.png" alt="ObsDog" width="96" height="96">

# ObsDog connectors

**Knowledge, made observable.**

Search prior project decisions, team conventions and known fixes in ObsDog. Save corrections and handoffs with permission.

이전에 내린 결정과 그 이유, 팀 규칙, 해결한 오류를 찾아 다음 작업에 활용하세요. 저장 권한이 있을 때만 변경 사항을 반영합니다.

## Connect

Use **ObsDog** as the display name and **`obsdog`** as the connector ID, slug and MCP server name. Copy your HTTPS endpoint from the ObsDog MCP connections screen. Authorize only the Space and actions needed.

| Client | Setup | Package |
| --- | --- | --- |
| ChatGPT / Codex | [App and plugin](docs/setup.md#chatgpt-and-codex) | [Portable manifest](plugins/obsdog/plugin.json) |
| Claude / Claude Code | [Connector and plugin](docs/setup.md#claude-and-claude-code) | [Claude manifest](plugins/obsdog/.claude-plugin/plugin.json) |
| Grok Bot / Grok Build | [Bot connection and Build plugin](docs/setup.md#grok-bot-and-grok-build) | [Build manifest](plugins/obsdog/.cursor-plugin/plugin.json) |

These packages provide skills for an authorized remote connection. Marketplace review and live host testing are pending. Install one copy of the skills per host. The [CLI workflows](https://github.com/obsdoghq/skills) are maintained separately.

## Try it

- **find** · “우리 Atlas에서 큐를 분리한 이유가 뭐였지?” Open the relevant decision and cite the source.
- **remember** · “Atlas 배포 주기를 주 2회로 정정해서 저장해.” Check the existing note before editing.
- **maintain** · “중복된 운영 노트 두 개를 비교해 줘.” Preview differences without modifying either note.
- **documentify** · “지난 장애 조사 결과로 복구 가이드 초안을 작성해.” Keep a draft in chat until authorized.

Use the [shared instructions](docs/guide.md) on hosts without plugin skills. Each [skill](plugins/obsdog/skills) also works independently. The [listing copy](metadata.json) is for registration and server metadata review.

## Verify and package

Run `python3 build.py --check` with Python 3.10+ for offline checks. Run `python3 build.py --out ../review` to create three review ZIPs in a new directory. Add `--url "$OBSDOG_MCP_URL"` to generate a private Claude Code configuration and connection guide alongside the ZIPs. Keep this output outside Git. See [evaluation criteria](docs/evaluation.md).

For a connected release, follow the [directory review kit](docs/review.md) and use the separate OAuth candidate build. Never upload the base skills ZIP as the first OpenAI submission.

[Registration worksheet](docs/registration.md) · [Connector support](docs/support.md)
