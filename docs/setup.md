# Connect one host

Set the registration slug and server key to `obsdog`. Use **ObsDog** for the name and [the 512 px icon](../plugins/obsdog/assets/icon.png) for the listing. Copy the full HTTPS MCP endpoint from the signed-in ObsDog MCP connections screen. A slug alone is not a URL. Select OAuth through the host and verify the account and Space. Never paste tokens in chat. Reuse an existing connection. A skill ZIP alone cannot connect an account.

## ChatGPT and Codex
In supported ChatGPT developer mode create an app with the issued URL and OAuth, then enable it in a fresh chat. For an existing registered private app keep its mapping private. Use the guide as project instructions if plugin upload is unavailable. The portable plugin and .agents catalog provide skills for compatible clients. The metadata file contains copy for the service owner to review. It has no runtime effect until applied to the server or listing.
https://developers.openai.com/apps-sdk/deploy/connect-chatgpt/
https://developers.openai.com/plugins/guides/optimize-metadata

## Claude and Claude Code
Add a custom connector with the URL in Claude settings. In Claude Code use the generated private .mcp.json in a trusted project or run claude mcp add --transport http obsdog "$OBSDOG_MCP_URL" and authenticate via /mcp. From the source root run /plugin marketplace add . then /plugin install obsdog@obsdog-connectors. Verify /obsdog:find.
https://code.claude.com/docs/en/mcp

## Grok Bot and Grok Build
Create a remote Streamable HTTP connector with OAuth in Grok Bot. Attach it to the intended Bot. Supply the guide through Bot instructions or supported plugin skills. Generic MCP prompts are not exposed. Check tool and skill events in developer logs. The .cursor-plugin catalog targets Grok Build separately. Verify discovery there independently.
https://docs.grok.com/grok-bot/mcp
https://docs.grok.com/build/agents-window/reference/plugins

## Before publishing
Verify the service URL, OAuth client registration and redirects, scope restrictions, revocation, support contact, privacy policy, branding and license. Test a fresh install, reconnect and removal per host. Review each directory's current submission format separately. Keep private app mappings outside Git. The base archives contain skills only. The [review kit](review.md) explains the separate OpenAI OAuth candidate build.
