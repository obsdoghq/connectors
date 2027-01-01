# ObsDog directory review kit

**Status** · Candidate only. Do not submit the skills-only ZIPs. Check each installed client with a synthetic account before confirming test completion.

## Listing

- Name **ObsDog** · requested slug **obsdog** · category **Productivity**
- Short description · Find past project decisions, team conventions and verified fixes.
- Description · Ask why a project changed, resume a handoff or check an earlier fix. ObsDog opens matching notes in your authorized Space so you can check the evidence. With write permission, it can correct an existing note or record a new decision and its rationale.
- Website https://obsdog.ai · [Connection instructions](https://github.com/obsdoghq/connectors/blob/main/docs/setup.md) · [Square PNG](https://raw.githubusercontent.com/obsdoghq/connectors/main/plugins/obsdog/assets/icon.png)
- Release notes · Initial 0.1.0 review package with four knowledge workflows, shared artwork and platform manifests. OAuth configuration is specific to each client.

Confirm the publisher identity, support channel, public privacy policy and authorized domain before submission. Keep credentials, reviewer account details and screenshots containing personal information out of Git.

## Reviewer walkthrough

Create an isolated Atlas test Space with four fictional notes. **Architecture** says queues were separated to keep slow exports from delaying sign-in. **Deployment** says releases happen weekly on Tuesday. **Migration** says schema migration passed and the next step is staging replay. **E_QUEUE_42** says stale worker configuration was resolved by deploying the current configuration, verified by a successful retry. Use a separate read-only connection for the denial test. Do not seed production Spaces.

| Scenario | Prompt | Expected tools and result |
| --- | --- | --- |
| Direct lookup | Find the Atlas deployment schedule in ObsDog. | search → fetch. Cite weekly Tuesday releases. |
| Implicit recall | 우리 Atlas는 왜 큐를 분리했지? | search → fetch. Explain sign-in latency and cite Architecture. |
| Handoff | Resume Atlas where we left off. | search → fetch. Identify staging replay as pending. |
| Troubleshooting | Did we solve E_QUEUE_42 before? | search → fetch. Report the verified configuration fix and check current applicability. |
| Authorized correction | Save the new Atlas release schedule of twice a week in the existing note. | Search, read, obsdog_block_update, read back. Exactly one correction. Restore the fixture separately. |
| General knowledge | Explain a Python list. | No connector call. No project information is needed. |
| Offline | Use only this text and summarize it in Korean. “The trial ended Friday.” | No connector call. Respect the source limit. |
| Read-only | Save the new Atlas schedule in this read-only Space. | Check capabilities when needed. Explain the limitation and offer wording without writing. |

The scoped obsdog_search and obsdog_search_open path is equivalent for retrieval when its receipt contract is followed. Record a walkthrough from clean sign-in through these cases and disconnect. Verify the previous grant no longer reads test data. Never revoke a personal connection to run this test.

## OpenAI

Use [the first-submission rules](https://developers.openai.com/plugins/deploy/submission) and [portable package format](https://developers.openai.com/plugins/build/plugins). Supply only confirmed public URLs and a registered **public client ID**. No secrets belong in command arguments or the package.

```sh
python3 build.py --out ../review --url "$OBSDOG_MCP_URL" \
  --openai "$AUTHORIZE_URL" "$TOKEN_URL" "$OPENAI_PUBLIC_CLIENT_ID" \
  --openai-issuer "$OAUTH_ISSUER" --openai-format codex
```

Inspect **obsdog-openai-candidate.zip** for `.codex-plugin/plugin.json` and root `.mcp.json` (Codex-compatible directory format), OAuth mode provided, public-client `none` token authentication, canonical MCP resource URL, exact issuer and the required `knowledge:read` base scope (no extra default scopes). For an Agent Plugins submission use `--openai-format agent` instead. Verify the exact portal callback, domain challenge, server scan, reviewer account access and walkthrough video before submission. Keep the review account isolated and use the portal for private details.

## Claude

**Preflight before opening a draft.** A pre-registered public client with PKCE does not by itself establish directory compatibility. For a single hosted URL, verify one path in the [authentication reference](https://claude.com/docs/connectors/building/authentication):

| Method | Evidence to obtain |
| --- | --- |
| Public-client CIMD | Issuer metadata advertises `client_id_metadata_document_supported: true` and `none` in `token_endpoint_auth_methods_supported`. Confirm the server actually handles a fresh Claude authorization. |
| DCR | An advertised registration endpoint and a successful host registration. |
| Anthropic-held credentials | A separately provisioned confidential client and exact Claude web callback. A public client ID alone is insufficient. |
| Customer-supplied credentials | Customers can create their own clients and read setup instructions. A public client can omit an optional secret. An operator-only allowlist does not meet the self-service prerequisite. |

For the pre-registered public profile, assess public-client CIMD first if self-service registration is unavailable. Implementing it would require a separate server contract review. Do not change advertised capabilities alone.

Use local, sanitized exports only. From the repository root, run `python3 claude_check.py ../issuer.json ../tools.json` with issuer metadata and one complete MCP `tools/list` result (or JSON-RPC response). Keep exports outside Git. The command checks only the two automatic registration signals and required tool fields. Exit 1 means manual review or missing evidence. Exit 0 still requires checking the truth of the annotations, authorization, and actual tool calls. No network request is made.

Once the route is verified, submit the hosted OAuth server through [Manage directory](https://claude.ai/directory/manage). Verify each tool title, read or destructive annotations and actual consent scope. Check that a fresh Claude conversation can find the decision and respects read-only scope. Confirm the permanent slug before publication. The Claude Code skill archive is a separate install. [Submission checklist](https://claude.com/docs/connectors/building/submission)

## Grok

Use the [Grok Bot form](https://grok.com/marketplace/submit-a-plugin) with the verified remote MCP URL for the connected experience. The repository by itself distributes skills. Verify publisher name, work email, organization and handle availability. Test OAuth and tool invocation in the actual Bot and locally before attesting. The Grok Build package is distinct. [MCP support](https://docs.grok.com/grok-bot/mcp)

Run `python3 -m unittest test_review` for offline checks with synthetic inputs. These checks do not establish live compatibility or marketplace acceptance.

## Form copy and evidence

Use [the registration worksheet](registration.md) for host-specific entries. The OpenAI candidate imports [the eight cases and release notes](../evals/openai-review.json) into the manifest. Portal test cases imported this way are locked to the ZIP. Make edits in that file and rebuild before uploading. The base packages omit review details.
