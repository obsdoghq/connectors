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
  --openai "$AUTHORIZE_URL" "$TOKEN_URL" "$OPENAI_PUBLIC_CLIENT_ID"
```

Inspect **obsdog-openai-candidate.zip** for root mcp.json and OAuth mode provided. Verify the exact portal callback, domain challenge, server scan, reviewer account access and walkthrough video before submission. Keep the review account isolated and use the portal for private details.

## Claude

Submit the hosted OAuth server through [Manage directory](https://claude.ai/directory/manage). Verify each tool title, read or destructive annotations and actual consent scope. Check that a fresh Claude conversation can find the decision and respects read-only scope. Confirm the permanent slug before publication. The Claude Code skill archive is a separate install. [Submission checklist](https://claude.com/docs/connectors/building/submission)

## Grok

Use the [Grok Bot form](https://grok.com/marketplace/submit-a-plugin) with the verified remote MCP URL for the connected experience. The repository by itself distributes skills. Verify publisher name, work email, organization and handle availability. Test OAuth and tool invocation in the actual Bot and locally before attesting. The Grok Build package is distinct. [MCP support](https://docs.grok.com/grok-bot/mcp)

Run `python3 -m unittest test_review` for offline checks with synthetic inputs. These checks do not establish live compatibility or marketplace acceptance.
