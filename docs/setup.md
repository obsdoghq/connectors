# Connect one host

Set the registration slug and server key to `obsdog`. Use **ObsDog** for the name and [the 512 px icon](../plugins/obsdog/assets/icon.png) for the listing. Copy the full HTTPS MCP endpoint from the signed-in ObsDog MCP connections screen. A slug alone is not a URL. Select OAuth through the host and verify the account and Space. Never paste tokens in chat. Reuse an existing connection. A skill ZIP alone cannot connect an account.

## ChatGPT and Codex
In supported ChatGPT developer mode create an app with the issued URL and OAuth, then enable it in a fresh chat. For an existing registered private app keep its mapping private. Use the guide as project instructions if plugin upload is unavailable. The portable plugin and .agents catalog provide skills for compatible clients. The metadata file contains copy for the service owner to review. It has no runtime effect until applied to the server or listing.
https://developers.openai.com/apps-sdk/deploy/connect-chatgpt/
https://developers.openai.com/plugins/guides/optimize-metadata

## Claude and Claude Code
**Claude web.** For a pre-registered public client, confirm that the operator assigned this connection a client ID with the exact callback `https://claude.ai/api/mcp/auth_callback`. If the custom connector offers manual OAuth settings, supply the issued ID and leave the optional secret empty. Stop if a secret is required or no registration exists. A successful custom connection still needs a separate [directory compatibility check](review.md#claude).

**Claude Code.** Install skills from this repository with `/plugin marketplace add .` then `/plugin install obsdog@obsdog-connectors`. Check `/obsdog:find` and ensure an authorized connection is available. The generated private `.mcp.json` describes transport only. Claude Code normally redirects to `http://localhost:PORT/callback`. A fixed port alone cannot make that URL match an IP-literal callback or the Claude web callback. Use an existing compatible connection or wait for a supported client profile. Never broaden the server's redirect allowlist to make this example work. [Claude Code callback behavior](https://code.claude.com/docs/en/mcp#use-a-fixed-oauth-callback-port)

## Grok Bot and Grok Build
Create a remote Streamable HTTP connector with OAuth in Grok Bot. Attach it to the intended Bot. Supply the guide through Bot instructions or supported plugin skills. Generic MCP prompts are not exposed. Check tool and skill events in developer logs. The .cursor-plugin catalog targets Grok Build separately. Verify discovery there independently.
https://docs.grok.com/grok-bot/mcp
https://docs.grok.com/build/agents-window/reference/plugins

## Before publishing
Verify the service URL, OAuth client registration and redirects, scope restrictions, revocation, support contact, privacy policy, branding and license. Test a fresh install, reconnect and removal per host. Review each directory's current submission format separately. Keep private app mappings outside Git. The base archives contain skills only. The [review kit](review.md) explains the separate OpenAI OAuth candidate build.
