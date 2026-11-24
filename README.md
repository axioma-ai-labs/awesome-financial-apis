# Awesome Financial APIs [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of financial APIs for developers, with the free tier and pricing model for each entry where the vendor publishes it.

Market data, crypto, on-chain, fundamentals, news, macro, FX, brokerage and AI research APIs in one place, including MCP servers you can connect to an AI agent. Every entry is a real, documented API that is maintained today. Scrapers, unofficial wrappers and dead services are left out.

**Pricing notes** come from each vendor's own pricing page and were checked in November 2026. Prices change, so confirm on the vendor's site before you build. An entry without a pricing note means the vendor does not publish one, or it could not be confirmed.

**Disclosure:** this list is maintained by the NeuroAPI team at [Neurobro](https://neurobro.ai). NeuroAPI is listed alongside its alternatives and meets the same criteria as every other entry.

## Contents

- [Market Data](#market-data)
- [Crypto Market Data](#crypto-market-data)
- [On-chain and DeFi](#on-chain-and-defi)
- [Fundamentals and Filings](#fundamentals-and-filings)
- [News and Sentiment](#news-and-sentiment)
- [Macro and Economic](#macro-and-economic)
- [FX and Commodities](#fx-and-commodities)
- [Brokerage and Trading](#brokerage-and-trading)
  - [Stocks, Options and Multi-asset](#stocks-options-and-multi-asset)
  - [Crypto Exchanges and Prediction Markets](#crypto-exchanges-and-prediction-markets)
- [AI and Research](#ai-and-research)
  - [Research APIs](#research-apis)
  - [MCP Servers](#mcp-servers)

## Market Data

Stocks, ETFs, options and indices.

- [Alpaca Market Data API](https://docs.alpaca.markets/docs/about-market-data-api) - US stock, options and crypto market data via REST and WebSocket. Pricing: free Basic plan, paid upgrades.
- [Alpha Vantage](https://www.alphavantage.co/documentation/) - Stock, forex, crypto, commodity and fundamental data with technical indicators via REST. Pricing: free tier (25 requests/day), paid from $49.99/mo.
- [Barchart OnDemand](https://www.barchart.com/ondemand) - Market data web services for equities, futures, options and forex.
- [Cboe DataShop](https://datashop.cboe.com/) - Cboe equities, options, futures and index data via APIs and downloads.
- [Databento](https://databento.com/) - Historical and live market data for equities, futures and options via API and flat files. Pricing: $125 in free credits on sign-up.
- [EODHD](https://eodhd.com/financial-apis/) - End-of-day, intraday, fundamental and options data for global exchanges via REST. Pricing: free plan, paid from $19.99/mo.
- [Financial Modeling Prep](https://site.financialmodelingprep.com/developer/docs) - Stock prices, financial statements, ratios and market data via REST.
- [Finnhub](https://finnhub.io/docs/api) - Stock quotes, company fundamentals, estimates and alternative data via REST and WebSocket.
- [Intrinio](https://intrinio.com/) - US stock, options and fundamentals data via REST, WebSocket and bulk downloads. Pricing: free trial, paid from $150/mo.
- [Marketstack](https://marketstack.com/) - End-of-day, intraday and historical stock data for 70+ exchanges via REST. Pricing: free tier (100 requests/mo), paid from $9.99/mo.
- [Massive](https://massive.com/docs) - Real-time and historical US stock, options, index, forex and futures data via REST and WebSocket, formerly Polygon.io. Pricing: free Basic tier (5 calls/min), paid from $29/mo per asset class.
- [Nasdaq Data Link](https://data.nasdaq.com/) - Financial, economic and alternative datasets via API and downloads.
- [ORATS](https://orats.com/data-api) - Options analytics, implied volatility and historical options data via REST. Pricing: paid, from $199/mo.
- [StockData.org](https://www.stockdata.org/) - Real-time, intraday and historical stock data and financial news via REST. Pricing: free tier (100 requests/day), paid from $29/mo.
- [ThetaData](https://www.thetadata.net/) - Real-time and historical options, stock and index data via REST and WebSocket. Pricing: options plans from $40/mo.
- [Tiingo](https://www.tiingo.com/documentation/general/overview) - End-of-day and IEX intraday prices, fundamentals, news, crypto and forex via REST and WebSocket. Pricing: free Starter (1,000 requests/day), paid from $30/mo.
- [Twelve Data](https://twelvedata.com/docs) - Stock, forex, crypto and ETF time series, quotes and indicators via REST and WebSocket. Pricing: free Basic (800 credits/day), paid from $29/mo.
- [Unusual Whales API](https://unusualwhales.com/public-api) - Options flow, dark pool, congressional trades and market data via REST and WebSocket. Pricing: paid, from $99/mo with a 7-day trial.

## Crypto Market Data

Prices, order books and derivatives data for digital assets.

- [Blockworks API](https://docs.blockworks.com/introduction) - Asset, market, onchain, news and fundraising data via REST, an event feed and MCP, successor to the Messari API.
- [CoinAPI](https://www.coinapi.io/) - Historical and real-time data from many exchanges via REST, WebSocket and FIX. Pricing: pay as you go with $25 free credits, plans from $79/mo.
- [CoinDesk Data](https://developers.coindesk.com/) - Spot, futures and options market data, indices and news via REST and WebSocket, formerly CryptoCompare.
- [CoinGecko API](https://www.coingecko.com/en/api) - Prices, market data, exchange and on-chain DEX data for coins via REST. Pricing: free Demo plan (10,000 credits/mo), paid from $35/mo.
- [CoinGlass API](https://www.coinglass.com/CryptoApi) - Derivatives data such as open interest, funding rates and liquidations via REST. Pricing: paid plans only.
- [CoinMarketCap API](https://coinmarketcap.com/api/) - Crypto and DEX market data, listings and historical prices via REST and WebSocket. Pricing: free Basic plan, paid from $29/mo.
- [CoinPaprika API](https://docs.coinpaprika.com/) - Prices, tickers, OHLCV and exchange data for thousands of coins via REST. Pricing: free for personal use (20,000 calls/mo), commercial from $99/mo.
- [Kaiko](https://www.kaiko.com/) - Tick-level trades, order books, reference rates and indices from 100+ exchanges. Pricing: enterprise, contact sales.
- [Tardis.dev](https://docs.tardis.dev/) - Tick-level historical and real-time order book, trade and derivatives data. Pricing: paid, from $350/mo.

## On-chain and DeFi

Blockchain data, indexers, wallet analytics and DEX data.

- [Alchemy](https://www.alchemy.com/) - Node RPC, token, NFT and transaction APIs across many chains. Pricing: free tier (30M compute units/mo), pay as you go above that.
- [Allium](https://www.allium.so/) - Blockchain data platform with APIs and warehouse access across many chains.
- [Artemis](https://www.artemis.ai/docs/welcome/overview) - Onchain and financial metrics for chains and protocols via API.
- [Birdeye API](https://data.birdeye.so/docs/getting-started) - Token, pair, wallet and OHLCV data for Solana and other chains via REST and WebSocket. Pricing: free account and API key, paid packages.
- [Bitquery](https://bitquery.io/) - Real-time and historical on-chain data via GraphQL, streams and Kafka. Pricing: 7-day free trial, paid plans.
- [Codex](https://docs.codex.io/) - Real-time and historical token, pair and wallet data across chains via GraphQL. Pricing: free tier (10,000 units/mo), Growth from $360/mo.
- [CryptoQuant API](https://docs.cryptoquant.com/) - On-chain, exchange flow and market indicators for crypto assets via REST.
- [DefiLlama API](https://api-docs.defillama.com/) - TVL, yields, stablecoin, volume and price data for DeFi protocols via REST. Pricing: free endpoints, Pro plan for more.
- [DexScreener API](https://docs.dexscreener.com/api/reference) - DEX pair, token and trading data across chains via REST.
- [Dune API](https://docs.dune.com/api-reference/overview/introduction) - Run SQL queries over indexed onchain data and fetch the results. Pricing: free and paid plans.
- [Etherscan API](https://docs.etherscan.io/) - Block explorer data for Ethereum and other EVM chains via REST. Pricing: free tier (100,000 calls/day), paid from $49/mo.
- [GeckoTerminal API](https://api.geckoterminal.com/docs/index.html) - DEX pool, token and OHLCV data across networks via REST.
- [Glassnode API](https://docs.glassnode.com/) - On-chain and market metrics for Bitcoin, Ethereum and other assets via REST.
- [GoldRush](https://goldrush.dev/) - Multichain balances, transactions and token data across 100+ chains via REST, formerly Covalent. Pricing: 14-day free trial, paid from $10/mo.
- [Helius](https://www.helius.dev/) - Solana RPC, enhanced transaction and streaming APIs. Pricing: free plan (1M credits), paid from $49/mo.
- [Moralis](https://moralis.com/api/) - Wallet, token, NFT and DeFi data APIs across multiple chains. Pricing: paid, from $10/mo.
- [Nansen API](https://docs.nansen.ai/) - Labeled-address, smart-money flow and token analytics via REST. Pricing: free plan with trial credits, Pro $49/mo, x402 pay-per-call.
- [Santiment API](https://api.santiment.net/) - On-chain, social and development metrics for crypto assets via GraphQL. Pricing: free API key, paid plans for more calls.
- [The Graph](https://thegraph.com/docs/en/) - Indexed on-chain data queried through GraphQL subgraphs. Pricing: 100,000 free queries/mo, then $2 per 100,000 queries.
- [Token Terminal](https://tokenterminal.com/docs) - Financial and usage metrics for protocols and chains. Pricing: API access on paid tiers, contact sales.

## Fundamentals and Filings

Financial statements, regulatory filings and reference data.

- [Daloopa](https://docs.daloopa.com/docs/mcp) - Fundamental company data for analysts via API and an MCP server.
- [Financial Datasets](https://www.financialdatasets.ai/) - US company fundamentals, insider trades and filing excerpts via REST, with an MCP server. Pricing: $20 in one-time credits, paid from $200/mo.
- [Fiscal.ai](https://fiscal.ai/) - Company financials and market data via API and MCP connectors, formerly FinChat.
- [GLEIF API](https://www.gleif.org/en/lei-data/gleif-api) - Legal Entity Identifier (LEI) records and relationship data via REST.
- [OpenFIGI API](https://www.openfigi.com/api/overview) - Map financial instrument identifiers to FIGI codes via REST. Pricing: free.
- [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) - US company filings and XBRL financial data from data.sec.gov via REST. Pricing: free, no key.
- [sec-api.io](https://sec-api.io/) - SEC filing search, full-text search and XBRL-to-JSON APIs. Pricing: first 100 calls free, paid from $49/mo.
- [SimFin](https://www.simfin.com/en/fundamental-data-download/) - Financial statements and share prices via REST and bulk download. Pricing: free tier, paid from $15/mo billed annually.
- [UK Companies House API](https://developer.company-information.service.gov.uk/) - UK company registry data such as profiles, officers and filings via REST.
- [XBRL US API](https://xbrl.us/xbrl-api/) - Standardized XBRL financial data from US public filings via REST. Pricing: free account for non-commercial use, with query limits.

## News and Sentiment

Financial news, social data and sentiment.

- [Benzinga APIs](https://www.benzinga.com/apis/) - Financial news, calendars, analyst ratings and market data feeds.
- [CryptoPanic API](https://cryptopanic.com/developers/api/) - Aggregated crypto news with community voting via REST.
- [Elfa AI](https://docs.elfa.ai/) - Crypto social data via REST, SDK and MCP, with x402 pay-per-call. Pricing: credit-based.
- [Finlight](https://finlight.me/) - Financial news via REST, WebSocket and webhooks. Pricing: free tier (5,000 requests/mo, 12h delay), paid from $29/mo.
- [GDELT Project](https://www.gdeltproject.org/) - Global news event and knowledge graph database via BigQuery and file downloads. Pricing: free and open.
- [LunarCrush API](https://lunarcrush.com/en/developers/api) - Social metrics for crypto and stocks via REST. Pricing: free plan (10 requests/min), paid tiers.
- [Marketaux](https://www.marketaux.com/) - Global financial news with entity tagging and sentiment via REST. Pricing: free tier (100 requests/day), paid from $29/mo.
- [NewsAPI.ai](https://newsapi.ai/) - Global news articles and event clustering via REST, also known as Event Registry. Pricing: 2,000 free tokens, paid from $90/mo.
- [NewsAPI.org](https://newsapi.org/) - Worldwide news article search and headlines via REST. Pricing: free for development (100 requests/day), paid from $449/mo.
- [Stock News API](https://stocknewsapi.com/) - Ticker-level stock news with sentiment via REST. Pricing: 5-day trial, paid from $19.99/mo.

## Macro and Economic

Official statistics from central banks, governments and international organizations.

- [BEA API](https://apps.bea.gov/API/signup/) - US national, regional and international economic accounts via REST. Pricing: registration required.
- [BIS Data Portal](https://data.bis.org/help/tools) - Banking, credit and FX statistics from the Bank for International Settlements via SDMX REST.
- [BLS Public Data API](https://www.bls.gov/developers/) - US labor, price and employment statistics via REST. Pricing: v1 without registration, v2 with a registration key.
- [DBnomics](https://db.nomics.world/) - Economic data aggregated from statistical agencies via REST. Pricing: free.
- [ECB Data Portal API](https://data.ecb.europa.eu/help/api/overview) - European Central Bank statistics such as rates, FX and monetary data via SDMX REST.
- [Eurostat API](https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-getting-started) - EU statistics via a JSON-stat Statistics API and SDMX APIs. Pricing: open for public use.
- [FRED API](https://fred.stlouisfed.org/docs/api/fred/) - US and international economic time series from the St. Louis Fed via REST.
- [IMF Data API](https://data.imf.org/en/Resource-Pages/IMF-API) - IMF datasets via SDMX 2.1 and 3.0.
- [OECD Data API](https://data-explorer.oecd.org/) - OECD statistics via an SDMX REST API.
- [Trading Economics API](https://tradingeconomics.com/api/) - Economic indicators, forecasts, calendar and market quotes via REST. Pricing: subscription, priced by features and volume.
- [US Census Data API](https://www.census.gov/data/developers/data-sets.html) - US Census Bureau demographic and economic datasets via REST.
- [US Treasury Fiscal Data API](https://fiscaldata.treasury.gov/api-documentation/) - US federal fiscal data such as debt, interest rates and spending via REST. Pricing: free, no key.
- [World Bank Indicators API](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation) - About 16,000 development indicators from 45+ databases via REST. Pricing: no key required.

## FX and Commodities

Exchange rates, metals and energy.

- [ExchangeRate-API](https://www.exchangerate-api.com/) - Currency exchange rates and conversion via REST. Pricing: free tier (1,500 requests/mo), paid from $10/mo.
- [Fixer](https://fixer.io/) - Foreign exchange rates and currency conversion via REST. Pricing: free tier (100 requests/mo), paid from $14.99/mo.
- [Frankfurter](https://frankfurter.dev/) - Open-source API for reference exchange rates. Pricing: free, no key.
- [GoldAPI.io](https://www.goldapi.io/) - Gold, silver, platinum and palladium spot prices via REST. Pricing: free tier (150 requests/mo), paid from $99/mo.
- [Metals-API](https://metals-api.com/) - Precious and industrial metals spot prices and historical rates via REST. Pricing: paid, from $19.99/mo.
- [OANDA Exchange Rates API](https://developer.oanda.com/exchange-rates-api/) - Historical and current exchange rates for currencies and metals via REST.
- [Open Exchange Rates](https://openexchangerates.org/) - Live and historical exchange rates for 200+ currencies via REST. Pricing: free tier (1,000 requests/mo), paid from $12/mo.
- [US EIA Open Data API](https://www.eia.gov/opendata/) - US energy data for oil, gas and electricity from the Energy Information Administration via REST. Pricing: free, key required.

## Brokerage and Trading

APIs that place orders. Most need an account with the broker or exchange.

### Stocks, Options and Multi-asset

- [Alpaca Trading API](https://docs.alpaca.markets/us/) - US stock, options and crypto trading with paper trading.
- [Charles Schwab Trader API](https://developer.schwab.com/) - Trading and account API for Schwab clients.
- [E*TRADE API](https://developer.etrade.com/home) - Market data, accounts and orders on E*TRADE.
- [Interactive Brokers API](https://www.interactivebrokers.com/campus/ibkr-api-page/webapi-doc/) - REST and WebSocket brokerage API for IBKR accounts, alongside the TWS API.
- [OANDA v20 REST API](https://developer.oanda.com/rest-live-v20/introduction/) - Forex and CFD trading, pricing and account management via REST.
- [Public API](https://public.com/api) - Stock and options trading on Public brokerage accounts. Pricing: no commissions on API trades.
- [Saxo OpenAPI](https://www.developer.saxo/openapi/learn) - Multi-asset trading, portfolio and reference data via REST and streaming.
- [tastytrade API](https://developer.tastytrade.com/) - Trading for equities, options, futures and crypto.
- [TradeStation API](https://api.tradestation.com/docs/) - Stock, options and futures trading via REST and HTTP streaming, with a simulation environment.
- [Tradier](https://docs.tradier.com/) - Brokerage and market data API with options chains and streaming quotes.
- [Webull OpenAPI](https://developer.webull.com/apis/docs/) - Trading and market data for US stocks, options, futures, crypto and event contracts.

### Crypto Exchanges and Prediction Markets

- [Binance API](https://developers.binance.com/en) - Spot, futures and options trading and market data via REST and WebSocket.
- [Coinbase Advanced Trade API](https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/overview) - Orders, accounts and market data via REST and WebSocket.
- [dYdX API](https://docs.dydx.xyz/) - Indexer, WebSocket and node APIs for the dYdX decentralized perpetuals exchange.
- [Hyperliquid API](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api) - Perpetuals and spot trading, exchange info and market data via REST and WebSocket.
- [Kalshi API](https://docs.kalshi.com/welcome) - Event-contract market data and trading via REST and WebSocket.
- [Kraken API](https://docs.kraken.com/) - Spot and futures trading and market data via REST and WebSocket.
- [Polymarket API](https://docs.polymarket.com/) - Prediction market data, order books and trading via REST and WebSocket.
- [Robinhood Crypto Trading API](https://docs.robinhood.com/crypto/trading/) - Programmatic crypto trading and market data on Robinhood.

## AI and Research

APIs built for AI agents and LLM apps, and official MCP servers for financial data.

### Research APIs

- [AIXBT API](https://docs.aixbt.tech/) - Crypto market intelligence via REST.
- [Bigdata.com](https://docs.bigdata.com/getting-started/home) - Financial content, knowledge graph and research API with MCP and CLI access, from RavenPack.
- [Exa](https://exa.ai/docs) - Web search API for agents, usable for company and market research, with an MCP server. Pricing: free credits to start, then usage-based.
- [NeuroAPI](https://neuroapi.neurobro.ai/docs) - Financial market research agent via REST and Server-Sent Events, with a remote MCP server and runnable [cookbook](https://github.com/axioma-ai-labs/neuroapi-cookbook). Pricing: paid, from $49/mo.
- [Octagon AI](https://github.com/OctagonAI/octagon-mcp-server) - Market research across public markets, prediction markets, SEC filings and earnings calls, via MCP.
- [Perplexity Agent API](https://docs.perplexity.ai/docs/agent-api/tools/finance-search) - LLM API with a `finance_search` tool for structured company and market data.

### MCP Servers

Official servers from the data provider. Pricing follows the provider's API plan.

- [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) - Trade stocks, ETFs, options and crypto and read account data through Alpaca.
- [Alpha Vantage MCP](https://github.com/alphavantage/alpha_vantage_mcp) - Alpha Vantage stock, forex, crypto and fundamental data for LLM clients.
- [CoinGecko MCP Server](https://docs.coingecko.com/ai-integration/mcp-server) - Crypto prices, market data and coin metadata from CoinGecko.
- [CoinMarketCap MCP](https://coinmarketcap.com/api/mcp/) - CoinMarketCap crypto data, also available pay-per-call via x402.
- [Dune MCP](https://docs.dune.com/mcp) - Query and explore Dune onchain data.
- [EODHD MCP Server](https://eodhd.com/financial-apis/mcp-server-for-financial-data-by-eodhd) - EODHD historical, real-time and fundamental data.
- [Financial Datasets MCP Server](https://docs.financialdatasets.ai/mcp-server) - Stock prices, financial statements and market data from Financial Datasets.
- [Helius MCP](https://www.helius.dev/docs/agents/mcp) - Solana data and Helius services.
- [LunarCrush MCP](https://lunarcrush.com/products/lunarcrush-mcpserver) - Social and market data on crypto and stocks from LunarCrush.
- [Massive MCP Server](https://github.com/massive-com/mcp_massive) - Stock, options, forex and futures data from Massive, formerly Polygon.io.
- [Nansen MCP](https://docs.nansen.ai/mcp/overview) - Onchain analytics and smart-money data from Nansen, billed in API credits.
- [Twelve Data MCP](https://github.com/twelvedata/mcp) - Twelve Data market data for LLM clients.

## Related Lists

- [awesome-quant](https://github.com/wilsonfreitas/awesome-quant) - Libraries, packages and resources for quantitative finance.
- [public-apis](https://github.com/public-apis/public-apis) - Free APIs across many categories, including finance and cryptocurrency.

## Contributing

Contributions are welcome. Read the [contribution guidelines](CONTRIBUTING.md) first.

