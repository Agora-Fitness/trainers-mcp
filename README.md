# Agora Fitness for Trainers

For personal trainers who coach clients through [Agora Fitness](https://agora.fitness). Sign in with your Agora trainer email and ask Claude about the clients of your Agora coaches: who is active, who has gone quiet, and how each one is doing over any period.

An Agora trainer account is required.

## What you can ask

- "List my clients and when each one last talked to their coach."
- "Which clients haven't talked to their coach in two weeks?"
- "How did Ana do last month? Training, nutrition and weight."
- "Make me a 90-day progress report for Ben."

## What's in the plugin

**MCP server.** `.mcp.json` connects Claude to Agora's remote MCP server at `https://trainer-mcp.agora.fitness/mcp`. You sign in with OAuth: Agora emails you a sign-in code. Every tool is read-only:

| Tool | What it returns |
|---|---|
| `whoami` | The signed-in trainer and their coaches |
| `list_clients` | Clients of your coaches, with last activity |
| `get_client_activity` | One client's training adherence, strength trends, how they felt in sessions, nutrition against their plan, weight against their goal, and coach conversations over a period |

**Skill.** `client-report` tells Claude how to turn `get_client_activity` into a one-page visual progress report with a short coach's read, ready for a client check-in. It includes a short Python script, `scripts/build_report.py`, that Claude runs to fill the report template (`assets/report.html`) with the tool's result. The script only reads the template and the data Claude gives it and writes one HTML file. It makes no network calls, and the report loads nothing from the internet.

## Data and privacy

- Claude calls the Agora server above, and nothing else, over HTTPS. The only code the plugin runs is the report script described above, which works offline.
- It only reads clients subscribed to coaches you own or are on the team of. It never changes anything in Agora and never sends anything to your clients.
- What it returns is your clients' personal health information. Share it only with the client, or with people the client agreed to.
- Privacy policy: https://agora.fitness/privacy. Terms: https://agora.fitness/terms.

## Support

Help page: https://trainer-mcp.agora.fitness/support. Email: hello@agora.fitness.

## License

MIT. See [LICENSE](LICENSE).
