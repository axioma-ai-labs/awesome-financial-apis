# Contribution Guidelines

Every entry on this list is an official financial API that you can read the docs for today. Read this page before you open a pull request, so yours can be merged on the first pass.

## Scope

The list covers APIs that give developers access to financial markets: market data, crypto, on-chain and DeFi data, fundamentals and filings, news and alternative data, macro and economic data, FX and commodities, brokerage and trading, and AI or MCP interfaces to any of these. Banking, payments and accounting APIs are out of scope.

## What gets in

An entry is accepted only if all of these hold:

1. **Official API.** The provider runs or publishes a documented REST, WebSocket, GraphQL, FIX, SDMX or MCP interface. Scrapers, unofficial wrappers and client libraries for someone else's API don't qualify.
2. **Public docs.** Anyone can read the API reference without signing a contract, booking a call or logging in.
3. **Maintained.** The docs or changelog show activity in the last 12 months, and the service responds today.
4. **Accurate pricing.** A pricing note matches the vendor's own pricing page on the day you open the pull request. If the vendor doesn't publish prices, leave the note out.
5. **Plain links.** Link straight to the docs, with no referral codes or tracking parameters.
6. **Official MCP servers only.** An entry in [MCP Servers](README.md#mcp-servers) must be published by the data provider itself.

## Vendors

Vendors can add their own API. Declare the affiliation in the pull request template. One vendor gets one entry per section, and a series of pull requests promoting one vendor is closed.

This list is maintained by the team behind NeuroAPI at Neurobro. NeuroAPI follows the same rules, gets no special placement, and is re-checked on the same schedule as every other entry.

## Entry format

- One pull request per entry, titled "Add Name", "Fix Name" or "Remove Name".
- Use this format:

  ```markdown
  - [Name](https://link-to-docs) - What data, through which interface. Pricing: free tier (limit), paid from $X/mo.
  ```

- The description is one sentence of 150 characters or fewer. It doesn't start with the API's name, and it contains no links.
- State facts, without words such as "best", "leading" or "powerful".
- Keep entries in alphabetical order, in the one section that fits best. A new section needs at least 3 entries.

The pricing note is optional. When you add one, use one of these forms:

| Form | Use it when |
| --- | --- |
| `Pricing: free, no key.` | Anyone can call the API without signing up |
| `Pricing: free, API key required.` | It's free, but you register for a key |
| `Pricing: free tier (limit), paid from $X/mo.` | There's a permanent free tier. Put the vendor's own limit in brackets |
| `Pricing: free trial, paid from $X/mo.` | Free access is time-limited |
| `Pricing: paid, from $X/mo.` | There's no free access |
| `Pricing: enterprise, contact sales.` | The vendor only quotes prices on request |

Small factual variants are fine, such as "free plan" where that's the vendor's word, or "billed annually" where that's the only way to get the price.

CI checks every pull request with [awesome-lint](https://github.com/sindresorhus/awesome-lint) and [`scripts/check_list.py`](scripts/check_list.py), which checks the format, order, duplicates and pricing wording. A pull request that changes the README also gets a link check. Run `python3 scripts/check_list.py` before you push.

## How the list is kept accurate

- A maintainer checks every new entry against the vendor's docs and pricing page before merging it. Research tools, including AI, can help find candidates, but they never add an entry or set a price.
- Pricing is re-checked every month. Prices change often, so confirm them on the vendor's site before you build.
- A weekly link check opens an issue for every broken link.
- Maintainers reply to pull requests within 7 days. A pull request that waits on its author for more than 15 days may be closed.

## Corrections and removals

Prices change, and services get renamed or shut down. Pull requests that fix a price, a broken link or a rename are always welcome. Include a link that shows the change.

An entry is removed when its docs move behind a login, it shows no activity for 12 months, or the service shuts down. A renamed service keeps its entry under the new name, with "formerly" and the old name in the description, so you can still search for it.
