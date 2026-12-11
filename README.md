# TinyFish × n8n: a live pricing check

An importable n8n workflow asks TinyFish to visit [Notion's live pricing page](https://www.notion.com/pricing), extract the displayed plans and billing options, and return a source-linked report. The [public demo](https://tinyfish-demo-gilt.vercel.app) walks through the four nodes and replays a **saved, successful run**. The demo page itself does not call TinyFish or claim to show current prices.

## Why n8n

n8n is a practical partner because its users already build workflows across apps. They can place a TinyFish browser step between an existing trigger and a destination such as a sheet, database, or alert. n8n handles scheduling, routing, and downstream actions; TinyFish handles the live website where an API is absent or insufficient. This is more directly useful to n8n's automation audience than a standalone agent showcase. A visual workflow also makes the integration easy to understand in a short partner demo.

The workflow uses n8n's built-in HTTP Request node, so it imports without installing a community node. TinyFish [also publishes an official n8n node](https://github.com/tinyfish-io/tinyfish-web-agent-integrations/tree/main/n8n); that is a sensible follow-up for teams standardizing on it.

## Run it

1. Run n8n 2.x locally or use an instance that allows environment variables.
2. Set `TINYFISH_API_KEY` **on the n8n server**. Keep it out of the workflow JSON and browser. For a local PowerShell session:

   ```powershell
   $env:TINYFISH_API_KEY = 'your-key-here'
   npx n8n start
   ```

   The workflow's `X-API-Key` header reads `{{ $env.TINYFISH_API_KEY }}`. If your n8n instance blocks environment variable access from nodes, create a Header Auth credential with `X-API-Key` and replace that header expression with the credential.
3. In n8n, choose **Import from file** and select [`workflow.json`](workflow.json).
4. Click **Execute workflow**. The TinyFish request can take several minutes while it works on the live page. Read the final **Validate and format report** node for the structured `plans` and `markdown` fields.

The nodes are: **Run live check** → **Define research task** → **TinyFish: browse live page** → **Validate and format report**. The last node rejects a non-completed TinyFish response, an empty plan list, or a source URL outside Notion's domain. It is a small example, not a full change-detection or price-normalization service. Production use should add retries, alerts, human review, and a destination.

## Evidence and limitations

[`examples/live-run.json`](examples/live-run.json) and [`examples/live-run.md`](examples/live-run.md) are the actual formatted output of a successful n8n CLI execution on **December 11, 2026 at 06:57 UTC**. TinyFish returned four plans from the live Notion page. The synchronous endpoint did not return a run ID, so the report says `null`; we do not invent one. Prices can change; open the linked source before relying on them.

The workflow sends the URL and task to `https://agent.tinyfish.ai/v1/automation/run`. It does not contain an API key. The public site contains only the saved run and the importable workflow.

## Demo assets

- **Uncut run recording:** [link to be added after capture]
- **60–90 second partner demo:** [link to be added after edit]
- **Public click-through demo:** [tinyfish-demo-gilt.vercel.app](https://tinyfish-demo-gilt.vercel.app)

The short video should open with the problem in the first seconds, show the n8n canvas and TinyFish doing real web work, then end on the validated output and a clear partnership callout. Captions should carry the story without sound. The uncut recording must show a fresh run from start through final result; the saved JSON alone is not a substitute.

## Source

- [TinyFish API](https://docs.tinyfish.ai/)
- [TinyFish n8n integration](https://github.com/tinyfish-io/tinyfish-web-agent-integrations/tree/main/n8n)
- [n8n documentation](https://docs.n8n.io/)

