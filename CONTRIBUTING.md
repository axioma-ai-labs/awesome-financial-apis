# Contribution Guidelines

Thanks for helping keep this list useful. Please read this page before you open a pull request.

## Scope

APIs that give developers access to financial markets: market data, crypto, on-chain and DeFi data, fundamentals and filings, news and sentiment, macro and economic data, FX and commodities, brokerage and trading, and AI or MCP interfaces to any of these. Banking, payments and accounting APIs are out of scope.

## Inclusion criteria

An entry is accepted only if all of these hold:

1. **Real API.** A documented REST, WebSocket, GraphQL, FIX, SDMX or MCP interface run or published by the provider. No scrapers, unofficial wrappers or client libraries for someone else's API.
2. **Public documentation.** Anyone can read the docs without signing a contract or booking a call.
3. **Actively maintained.** The docs or changelog show activity in the last 12 months, and the service responds today.
4. **Honest pricing.** Any pricing note must match the provider's own pricing page at the time of the pull request. If pricing is not public, leave the note out. Link the pricing page in the pull request description.
5. **No affiliate or tracking links.** Link to the provider's docs or API page directly, without referral codes or UTM parameters.
6. **MCP servers** go in [MCP Servers](README.md#mcp-servers) only if they are official, meaning published by the data provider itself.

Providers may add their own API. Say so in the pull request, and the same criteria apply.

## Format

- One pull request per entry, so each one can be reviewed and discussed on its own.
- Use this format:

  ```markdown
  - [Name](https://link-to-docs) - Neutral description of the data and interface. Pricing: free tier (limit), paid from $X/mo.
  ```

- The description is one sentence: what data, which interface. No marketing words such as "best", "leading" or "powerful".
- The pricing note is optional and short. Use "free, no key", "free tier (limit), paid from $X/mo", "paid, from $X/mo" or "enterprise, contact sales".
- Keep entries in alphabetical order within their section.
- Pick the single best-fitting section. Don't list the same API twice.
- Check your link before you submit. CI runs a link check and [awesome-lint](https://github.com/sindresorhus/awesome-lint) on every pull request.

## Updating or removing entries

Prices change and services shut down. Pull requests that fix a pricing note, a broken link or a rebrand are always welcome, as are pull requests that remove a dead API. Include a link that shows the change.
