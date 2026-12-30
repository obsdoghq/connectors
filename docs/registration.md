# ObsDog registration worksheet

Draft for a release owner. No submission, terms acceptance, account authorization or live test is implied. Use the [listing and test prompts](review.md) for shared fields and the [support page](support.md) for troubleshooting.

| Field | Proposed value |
| --- | --- |
| Name and requested slug | ObsDog · `obsdog` |
| Website | https://obsdog.ai |
| Help | https://github.com/obsdoghq/connectors/blob/main/docs/support.md |
| Privacy | https://obsdog.ai/privacy/ |
| Terms | https://obsdog.ai/terms/ |
| Documentation | https://github.com/obsdoghq/connectors/blob/main/docs/setup.md |
| Square logo | https://raw.githubusercontent.com/obsdoghq/connectors/main/plugins/obsdog/assets/icon.png |

Before release, check public link accessibility and confirm the policy covers the deployed connector. Keep legal names, publisher contact details and review credentials in the appropriate private portal. Copy the approved hosted MCP URL for each connection. The slug is not a server address.

## ChatGPT

Select the verified publishing identity and owning project. The [candidate build](review.md#openai) supplies the presentation fields, five positive and three negative cases, and release notes. Record the walkthrough with a dedicated synthetic account. Keep the login URL, account access instructions and workspace details in Review details. Confirm the reviewer can sign in independently. Add the accessible video URL in the dashboard. Check the domain challenge and automated findings. [OpenAI submission](https://developers.openai.com/plugins/deploy/submission)

**Recording plan**

1. Show the installed connector and the isolated Atlas Space after authorization. Keep login screens, secrets and browser account menus out of frame.
2. Show Tuesday releases, the queue decision, the migration handoff and the E_QUEUE_42 fix in separate conversations. Open sources so reviewers can compare the facts.
3. Show the approved correction and read the same note back. Verify one revised note. Restore the fictional data before reviewer access.
4. Show the general and offline prompts with no calls. Switch to a read-only connection and demonstrate that the correction is declined. End with the unchanged source. Confirm the recording link works for an external reviewer.

## Claude

**Primary uses** · Recover the reason for a decision, resume a project from a handoff, or check an earlier fix against the current context. When authorized, correct the matching note and verify the change.

**Prerequisites** · An ObsDog account, a hosted Space with accessible notes and a compatible OAuth registration. Reading requires access to that Space. Changes also require write permission and the user's authorization.

**Data access** · Read and write. Search terms identify matching notes. Source content supports answers. Explicitly authorized changes can update notes. The connector uses the ObsDog API. Confirm API ownership, data categories and collection practices with the publisher before signing any declarations.

Use [the Claude compatibility guide](review.md#claude). Record each advertised tool's name, actual access scope, test outcome and redacted evidence in a private test log. The eight sample cases alone do not demonstrate coverage of every tool. Leave all seven compliance acknowledgments unchecked until reviewed. Confirm the permanent slug. [Claude submission](https://claude.com/docs/connectors/building/submission)

## Grok Bot

**What it does** · ObsDog brings earlier decisions, handoffs and verified fixes into a conversation. It links back to the notes behind each answer and can save a correction when the user permits it.

**How to test it** · Connect an authorized Atlas test Space. Ask why the project split its queues. Check that the Architecture source explains how slow exports affected sign-in. Ask for the next migration step and expect staging replay. With write permission, request two releases per week and reopen Deployment. Repeat with a read-only connection and verify the note stays unchanged.

Select Grok Bot. Confirm the organization handle separately from the connector slug. Enter the publisher's approved business contact in the form. Use the verified hosted MCP URL for the connected experience. Keep the local and in-app test confirmation blank until both runs pass. [Grok submission](https://grok.com/marketplace/submit-a-plugin)
