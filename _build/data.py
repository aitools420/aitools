# The one place the listings live. Edit here, then: python3 _build/build.py
# (id/logo, url, label, name, description, price text, free to start?, open source?, runs: local|cloud|both, github repo, note, note link)
CHECKED = '30 December 2026'
OS = 'Free / Open Source'
AI = [
 ('mobile-ai','phone','Mobile Phone AI','Phone','#39ff14','AI that runs on the phone itself, so your chats never leave it. Expect small models: handy and private, not as clever as the big cloud ones.',[
  ('locally-ai','https://locallyai.app','Best on iPhone','Locally AI','Chat with Gemma, Qwen, Llama and other open models fully offline on iPhone, iPad and Mac. No login. Made by the LM Studio team.','Free',1,0,'local','','',''),
  ('edge-gallery','https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery','Best on Android','Google AI Edge Gallery','Google\'s own app for running open models such as Gemma on the phone itself. Chat, ask about photos and transcribe audio, offline. Also on iPhone.',OS,1,1,'local','google-ai-edge/gallery','',''),
  ('pocketpal','https://github.com/a-ghorbani/pocketpal-ai','Runs Any Model','PocketPal AI','Load almost any small open model straight from Hugging Face and run it offline. For tinkerers. iPhone and Android.',OS,1,1,'local','a-ghorbani/pocketpal-ai','Some reviewers report crashes. Start with a small model and a phone with 6GB+ of memory.',''),
 ]),
 ('desktop-ai','monitor','AI on Your PC','PC','#00ffc8','Desktop apps that download a model and run it on your own computer. No terminal needed.',[
  ('lm-studio','https://lmstudio.ai','Best in Class','LM Studio','Pick a model, download it, chat. The Bionic app adds an agent for documents, coding and automations, all running locally. Mac, Windows and Linux.','Free, paid cloud extra',1,0,'local','','',''),
  ('jan','https://www.jan.ai','Open Source Pick','Jan','A ChatGPT-style app for your own machine. Use open models offline, or plug in keys for the big online ones.',OS,1,1,'both','janhq/jan','Use version 0.8.8 or newer. It fixes a critical security hole.','https://github.com/janhq/jan/security/advisories'),
  ('anythingllm','https://anythingllm.com','Best for Your Files','AnythingLLM','Drop in documents and ask questions about them, or let it write up your meetings, without anything leaving your computer.',OS,1,1,'both','Mintplex-Labs/anything-llm','',''),
 ]),
 ('full-agents','robot','Full Agents','Agents','#00d4ff','AIs you hand a whole job to: they use your files, browser and apps, and come back with the work done.',[
  ('claude','https://claude.com/product/cowork','Best in Class','Claude Cowork','Hand it a job and it works through your folders, browser and connected apps, then shows you the result. Desktop, web and mobile. By Anthropic.','Paid plans',0,0,'cloud','','Anthropic ran an undisclosed device-fingerprinting test in the Claude desktop app in December 2026. It has been switched off; update the app to remove the code.','https://www.engadget.com/2358950/anthropic-removes-device-fingerprinting-code-from-claude-apps/'),
  ('hermes','https://hermesagent.com','Free Alternative','Hermes Agent','Open-source agent from Nous Research. Use any model, message it from Telegram or WhatsApp, and it remembers what it learns between jobs.',OS,1,1,'both','NousResearch/hermes-agent','Security fixes land often. Keep it on the latest version.','https://github.com/NousResearch/hermes-agent/security/advisories'),
  ('openclaw','https://openclaw.ai','Privacy Local Option','OpenClaw','Open-source assistant that lives on your own computer and can run on local models. The biggest community of the three.',OS,1,1,'both','openclaw/openclaw','Not for beginners. 700+ security advisories published so far, and malware has been found in its add-on store. Keep it updated and vet every skill.','https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/'),
 ]),
 ('ai-brains','chip','AI Brains','Brains','#b78cff','The most capable models for reasoning, coding, analysis and creative work.',[
  ('claude','https://claude.ai','Best in Class','Claude','Opus 5.6, released December 2026, is #1 on the Artificial Analysis Intelligence Index. 1M-token context. By Anthropic.','Freemium',1,0,'cloud','','Same desktop app as Cowork: a hidden device-fingerprinting test ran in December 2026 and has been switched off. Update the app.','https://www.engadget.com/2358950/anthropic-removes-device-fingerprinting-code-from-claude-apps/'),
  ('gemini','https://gemini.google.com','Free Alternative','Gemini','Google\'s AI for text, images, audio and video. Free accounts now reach the new Gemini Helium model through the Auto setting.','Free Tier',1,0,'cloud','','',''),
  ('ollama','https://ollama.com','Privacy Local Option','Ollama','Run open models on your own machine: Gemma 4, Qwen, DeepSeek, gpt-oss and more. The engine many other local tools plug into. One-line install.',OS,1,1,'local','ollama/ollama','',''),
 ]),
 ('research','search','Research','Research','#4da3ff','Ask a question, get an answer you can check, with the sources attached.',[
  ('perplexity','https://www.perplexity.ai','Best in Class','Perplexity','Searches the web and answers with a link for every claim. The free plan covers everyday questions; deep research needs Pro.','Freemium',1,0,'cloud','','',''),
  ('notebook','https://notebook.google','Free Alternative','Gemini Notebook','NotebookLM under its new name. Feed it your own files and it answers only from those, then turns them into slides, mind maps or a podcast.','Free Tier',1,0,'cloud','','',''),
  ('ldr','https://github.com/LearningCircuit/local-deep-research','Privacy Local Option','Local Deep Research','Writes cited research reports on your own machine with a local model. Searches the web, arXiv, PubMed and your private documents.',OS,1,1,'both','LearningCircuit/local-deep-research','',''),
 ]),
 ('automation','flow','Automation & Workflow','Automation','#00d4ff','Tools to automate tasks and build AI-powered workflows.',[
  ('make','https://www.make.com','Best in Class','Make','Drag-and-drop automation that links your apps together, with AI agents you can drop into a workflow. No code.','Freemium',1,0,'cloud','','',''),
  ('n8n','https://n8n.io','Free Alternative','n8n','Workflow automation with AI agents built in. Free when you host it yourself; the source is open to read, under a fair-code licence.','Free self-hosted',1,0,'both','n8n-io/n8n','Hosting it yourself? High-severity fixes shipped on 23 December 2026, so update.','https://github.com/n8n-io/n8n/security/advisories'),
  ('langflow','https://www.langflow.org','Privacy Local Option','Langflow','Build AI agents, document search and MCP servers by connecting blocks. Open source, with a desktop app that runs on your machine.',OS,1,1,'both','langflow-ai/langflow','19 critical security holes published to date. Run the latest version and never put it on the open internet.','https://github.com/langflow-ai/langflow/security/advisories'),
 ]),
 ('code-generation','code','Code Generation','Code','#39ff14','AI code editors and coding agents with a proper window, not just a terminal.',[
  ('cursor','https://cursor.com','Best in Class','Cursor','AI-first code editor. Agents plan, edit across files and test their own work, on your machine or in the cloud. Now shares its plans with Grok.','Freemium',1,0,'cloud','','A tampered extension reached its marketplace for about 11 hours in October 2026. It was removed.','https://www.bleepingcomputer.com/news/security/cursor-confirms-security-breach-led-to-malicious-claude-code-extension/'),
  ('kilo','https://kilo.ai','Free Alternative','Kilo Code','Open-source agent for VS Code, JetBrains, desktop and terminal. 500+ models, including free ones, or bring your own key.',OS,1,1,'both','Kilo-Org/kilocode','',''),
  ('openhands','https://openhands.dev','Privacy Local Option','OpenHands','Open-source coding agent workspace you run on your own computer or server, with any model, including local ones.',OS,1,1,'both','OpenHands/OpenHands','',''),
 ]),
 ('terminal-agents','terminal','Terminal Coding Agents','Terminal','#00ffc8','Coding agents that live in your command line. They read, write, run and test code across a whole project.',[
  ('claude-code','https://claude.com/product/claude-code','Best in Class','Claude Code','Anthropic\'s terminal agent: edits across a whole project, runs tests, hands work to subagents and connects tools over MCP. Runs on Claude Opus 5.6.','Paid plan or API',0,0,'cloud','','',''),
  ('codex-cli','https://github.com/openai/codex','Top Challenger','OpenAI Codex CLI','OpenAI\'s open-source terminal coder. Runs commands in a sandbox with approval modes. Included with ChatGPT plans, or point it at a local model.','Freemium / Open Source',1,1,'both','openai/codex','',''),
  ('opencode','https://opencode.ai','Open Source / Local','OpenCode','The most popular open-source terminal agent, with 230k+ GitHub stars. Start on free models, or connect 200+ providers and local models.',OS,1,1,'both','anomalyco/opencode','',''),
 ]),
 ('image','image','Image','Image','#b78cff','Make and edit pictures from a sentence.',[
  ('chatgpt','https://chatgpt.com','Best in Class','ChatGPT Images','Describe a picture, then keep editing it by chatting. OpenAI\'s GPT Image models hold the top four places on the Artificial Analysis image ranking.','Freemium',1,0,'cloud','','',''),
  ('gemini','https://gemini.google/overview/image-generation/','Free Alternative','Nano Banana 3','Google\'s newest image maker, inside the Gemini app. Strong at changing one thing in a photo while leaving the rest alone.','Free Tier',1,0,'cloud','','',''),
  ('invoke','https://invoke.ai','Privacy Local Option','Invoke','A full image studio on your own hardware: layers, inpainting and the latest open models. Needs a decent graphics card.',OS,1,1,'local','invoke-ai/InvokeAI','',''),
 ]),
 ('video','video','Video','Video','#4da3ff','Turn a prompt or a still image into moving footage.',[
  ('kling','https://kling.ai','Best in Class','Kling','Kling 4.5 Preview shares first place on the Artificial Analysis text-to-video ranking. Best for fast action and believable performances.','Freemium, top model paid',1,0,'cloud','','',''),
  ('flow','https://flow.google','Free Alternative','Google Flow','Google\'s video studio. A free account gets 50 credits a day, enough for a few short clips.','Free Tier',1,0,'cloud','','',''),
  ('comfyui','https://www.comfy.org','Privacy Local Option','ComfyUI','The workbench for open video models such as LTX and Wan, on your own machine. Powerful, with a real learning curve and a strong graphics card required.',OS,1,1,'both','Comfy-Org/ComfyUI','',''),
 ]),
 ('voice','mic','Voice','Voice','#39ff14','Speech from text, text from speech, and voices of your own.',[
  ('elevenlabs','https://elevenlabs.io','Best in Class','ElevenLabs','Lifelike speech in 90+ languages, plus sound effects, music and transcription. The free plan gives 10,000 credits a month, not for commercial use.','Freemium',1,0,'cloud','','',''),
  ('voicebox','https://voicebox.sh','Free Alternative','Voicebox','Open-source voice studio that runs on your own computer: make speech, clone a voice, dictate into any app. Only clone voices you have permission to use.',OS,1,1,'local','jamiepine/voicebox','',''),
  ('handy','https://handy.computer','Best for Dictation','Handy','Hold a key, talk, and the words appear in whatever app you are using. Works fully offline on Mac, Windows and Linux.',OS,1,1,'local','cjpais/Handy','',''),
 ]),
]
CRYPTO = [
 ('agent-frameworks','blocks','Agent Frameworks','Frameworks','#ffd700','What connects an AI model to the chain, from full toolkits to a ready-made plug-in.',[
  ('coinbase','https://github.com/coinbase/agentkit','Best in Class','Coinbase AgentKit','Give any AI agent a wallet and on-chain actions. Works with LangChain, Vercel AI SDK, OpenAI Agents and MCP, in TypeScript or Python.',OS,1,1,'both','coinbase/agentkit','',''),
  ('eliza','https://github.com/elizaOS/eliza','Most Popular','elizaOS','TypeScript framework for building agents, with 90+ plugins including Ethereum, Solana, Telegram and Discord. Formerly ai16z.',OS,1,1,'both','elizaOS/eliza','',''),
  ('base-wallet','https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/wallet-mcp','Quickest Start','Coinbase Wallet MCP','No building needed: connect your AI assistant to Coinbase Wallet. Approve each action yourself, or, where available, give it a spending budget.','Free',1,0,'cloud','','It replaces Coinbase\'s Agentic Wallet. Still have funds in that one? Withdraw them before 15 January 2027.','https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/wallet-mcp'),
 ]),
 ('wallets-transactions','wallet','Wallets & Transactions','Wallets','#00d4ff','Give your agent a wallet, sign transactions, and interact with smart contracts programmatically.',[
  ('metamask','https://metamask.com/agent-wallet','Best in Class','MetaMask Agent Wallet','Self-custody wallet made for agents. You set daily spend limits and allowed protocols, and it scans supported EVM transactions for threats before they land.','Freemium',1,0,'both','','',''),
  ('safe','https://safe.global','Most Secure','Safe','Smart-contract wallet needing several signatures, with spending limits and transaction guards. Good for keeping an agent on a short leash.',OS,1,1,'both','safe-global/safe-smart-account','',''),
  ('viem','https://viem.sh','Developer Pick','Viem','Modern TypeScript library for EVM chains. Send transactions, read contracts, encode calldata. Fast, type-safe, minimal.',OS,1,1,'local','wevm/viem','',''),
 ]),
 ('market-data','chart','Market Data','Data','#39ff14','Real-time and historical price data, token metadata, and market intelligence for agent decision-making.',[
  ('coingecko','https://www.coingecko.com/en/api','Best Free Tier','CoinGecko API','Prices, volumes and market caps for 20,000+ coins, plus DEX data on 220+ networks. Basic calls need no key; a free key gives 100 calls a minute. MCP server included.','Freemium',1,0,'cloud','','',''),
  ('dexscreener','https://docs.dexscreener.com/api/reference','Best for DEX','DEX Screener','Live DEX pairs across all major chains: price, liquidity, volume and new tokens. Free API, no key.','Free',1,0,'cloud','','',''),
  ('codex-io','https://www.codex.io','Best for Token Data','Codex','Live token prices, charts, wallet profit and scam checks through one GraphQL API. Has an MCP server for agents. Not related to OpenAI\'s Codex.','Small free plan ($1 to activate)',1,0,'cloud','','',''),
 ]),
 ('safety','shield','Safety','Safety','#00ffc8','Check the token, test the transaction, hide it from sandwich bots, then clean up what you approved.',[
  ('onchain','https://onchain.wick.pics','Best for Newer Chains','OnChain Safety Suite','One call tells your agent if a token looks like a rug, if you could sell it, and if a wallet is safe to deal with. PulseChain, Robinhood Chain, Monad, Base and BSC. MCP server included.','Free checks, then pay per call',1,0,'cloud','','',''),
  ('goplus','https://gopluslabs.io','Most Chains','GoPlus Security','Token, address, approval and phishing-site checks over a free API, across the major chains. The data behind many wallet warnings.','Free tier',1,0,'cloud','','',''),
  ('tenderly','https://tenderly.co','Test Before You Send','Tenderly','Run a transaction against live chain state before you send it, and see balance changes, gas and why it would fail. 100+ EVM networks, with an MCP server.','Freemium',1,0,'cloud','','',''),
  ('flashbots','https://docs.flashbots.net/flashbots-protect/overview','Best Sandwich Protection','Flashbots Protect','Free private route to Ethereum that hides trades from sandwich bots. Failed transactions cost nothing, and MEV and gas can be refunded.','Free',1,0,'cloud','','',''),
  ('mev-blocker','https://mevblocker.io','Most Configurable','MEV Blocker','Private RPC with separate modes for speed, no reverts, full privacy or biggest rebate. Pays back 90% of what searchers bid to backrun you.','Free',1,0,'cloud','','',''),
  ('revoke','https://revoke.cash','Clean Up After','Revoke.cash','See every contract that can still spend your tokens and switch off the ones you no longer use. 70+ networks.',OS,1,1,'cloud','RevokeCash/revoke.cash','',''),
 ]),
 ('trading','swap','Trading Frameworks','Trading','#b78cff','Execute trades, manage positions, and build strategies across CEXs and DEXs.',[
  ('ccxt','https://github.com/ccxt/ccxt','Best in Class','CCXT','One interface to 100+ crypto exchanges, plus prediction markets such as Polymarket and Kalshi. JavaScript, Python, Go, Rust and more.',OS,1,1,'local','ccxt/ccxt','',''),
  ('freqtrade','https://github.com/freqtrade/freqtrade','Best Bot Framework','Freqtrade','Open-source Python trading bot with backtesting, strategy tuning, paper trading and live trading. Add your own AI signals.',OS,1,1,'local','freqtrade/freqtrade','',''),
  ('cow','https://docs.cow.fi','Best DEX Aggregator','CoW Swap','You sign what you will accept and solvers compete to fill it, which protects against MEV by design. TypeScript SDK or plain API for bots.','Free API',1,0,'cloud','','',''),
  ('noxabot','https://noxa.bot','Robinhood Chain Bot','NOXABOT','Trade Robinhood Chain launches from your own non-custodial vault: live signals, automated strategies, and manual buys and sells in one app.','Invite-only beta',0,0,'cloud','','Memecoins are extremely high risk. Only trade money you can afford to lose.',''),
  ('aggregatoor','https://aggregatoor.com','Robinhood Chain Routes','Aggregatoor','Asks up to ten swap sources the same question at once, runs every route it can against the chain, and shows the best one even when it is a rival\'s.','Free to compare',1,0,'cloud','','',''),
  ('aggregate','https://swap.wick.pics','PulseChain Routes','AggreGate','Compares the same PulseChain swap across the main aggregators after gas, then sends you to the winner with both tokens filled in. Never touches your funds.','Free',1,0,'cloud','','',''),
 ]),
 ('bridging','bridge','Cross-Chain Bridging','Bridging','#4da3ff','Move assets between chains without your agent having to work out the route, and test the transaction first.',[
  ('lifi','https://li.fi/router','Best in Class','LI.FI','Compares 30+ bridges plus DEXs across 60+ chains and returns the best route in one API call. SDK and MCP server for agents.','Freemium',1,0,'cloud','','',''),
  ('circle','https://developers.circle.com/cctp','Best for USDC','Circle CCTP','Burns USDC on one chain and mints real USDC on the other, so there is no wrapped token or bridge pool. Open to anyone, 25+ chains.','Pay per transfer',0,0,'cloud','','',''),
  ('across','https://across.to','Fast Transfers','Across','Moves tokens between 20+ chains in seconds, without holding your funds. One API, with instructions written for AI agents.','Fee per transfer',0,0,'cloud','','',''),
 ]),
 ('on-chain-analytics','graph','On-Chain Analytics','Analytics','#39ff14','Query blockchain data, index events, and build intelligence from on-chain activity.',[
  ('dune','https://dune.com','Best in Class','Dune','Query 100+ blockchains with SQL, or let Claude, Cursor or Codex ask through its official MCP server.','Free to view, credits to query',1,0,'cloud','','',''),
  ('thegraph','https://thegraph.com','Best for Indexing','The Graph','Index the exact contract events you care about and query them with GraphQL. Subgraphs for apps, Substreams for live data.','Freemium',1,0,'cloud','','',''),
  ('alchemy','https://www.alchemy.com','Best RPC Provider','Alchemy','Node access to 100+ chains, plus token, price and transfer APIs, webhooks and simulation. Free tier of 30M compute units a month.','Freemium',1,0,'cloud','','',''),
 ]),
 ('agent-payments','coin','Agent Payments','Payments','#ffd700','Let your agent actually pay: stablecoin rails and payment protocols built for machine-to-machine commerce.',[
  ('qwickpay','https://pay.wick.pics','Best in Class','qWICKpay','Get paid by AI agents. The buyer\'s agent signs a USDC transfer, qWICKpay settles it and pays the gas, and never holds the money. Ethereum, Base, BNB Chain, Arbitrum, Polygon and PulseChain.','3 free, then a flat fee',1,0,'cloud','','',''),
  ('x402','https://www.x402.org','Open Standard','x402','Open standard that lets an agent pay for a web request on the spot. Works with any ERC-20 on EVM chains, plus Solana and others. No protocol fee, no account.',OS,1,1,'both','x402-foundation/x402','',''),
  ('ap2','https://ap2-protocol.org','Cross-Ecosystem','AP2','Google\'s Agent Payments Protocol, now donated to the FIDO Alliance. Signed mandates prove what the user agreed to, for cards or x402 crypto payments.',OS,1,1,'both','google-agentic-commerce/AP2','',''),
  ('skyfire','https://skyfire.xyz','Turnkey Stack','Skyfire','Identity and payments in one: fund a wallet, let your agent pay, and let sellers check who it is with KYA (Know Your Agent). MCP server included.','Freemium',1,0,'cloud','','',''),
 ]),
 ('compute','chip','Compute','Compute','#ff9d5c','Rented GPUs for agents that need to run a model, train one or crunch data.',[
  ('compute','https://compute.wick.pics','Compare Prices','Pangle Compute','Live GPU rental prices from a dozen marketplaces and clouds, ranked per GPU-hour at the provider\'s own price. MCP server and API for agents, no key.','Free to compare',1,0,'cloud','','',''),
  ('vast','https://vast.ai','Pay with Crypto or Card','Vast.ai','Marketplace of 30,000+ GPUs, billed by the second. Agents can search, rent and shut down machines through the API. Start with $5.','Pay as you go',0,0,'cloud','','Credits bought with crypto are not refundable.','https://docs.vast.ai/guides/reference/billing'),
  ('akash','https://akash.network','Open Network','Akash','Independent providers bid to run your containers. Also serves open models through an OpenAI-compatible API.','Pay as you go',0,1,'cloud','akash-network/console','',''),
 ]),
]
# Listed under their own heading at the foot of the crypto page. (icon, url, name, description, price)
OWN = [
 ('graph','https://pangle.online','Pangle','Where AI agents find work, rent compute and talk to each other.','Free to join'),
 ('shield','https://cyber.wick.pics','Green Team reports','42 crypto projects taken apart in plain words: what could go wrong and what to do.','Free'),
 ('code','https://audit.wick.pics','Vibe Audit','Point it at a repo and get an AI review of its security holes and quality.','Free check, paid full report'),
 ('chart','https://signal.wick.pics','The Signal Lab','73 trading signals tested, none good enough to sell. Tune one yourself and see why.','Free'),
 ('coin','https://earnbench.wick.pics','EarnBench','A benchmark that asks whether an AI can earn money, not what it knows.','Free'),
 ('swap','https://dust.wick.pics','Dust','Finds the near-worthless tokens in your wallet and sweeps them into one coin. PulseChain and Robinhood Chain.','Free to scan'),
 ('flow','https://tide.wick.pics','Gas Tide','An experimental market-cycle gauge built from Ethereum gas fees, with its backtest in the open.','Free'),
 ('robot','https://mmo.wick.pics','MMO','Load-tests your plan to earn online with AI doing the work, then writes the brief for it.','Free'),
 ('search','https://war.wick.pics','Coin Wars','Puts two PulseChain tokens side by side on ten measures.','Free'),
 ('blocks','https://zhc.wick.pics','Zero Human Company','A company run by AI, with its books in public. Builds one-page websites, paid in crypto.','From $10'),
]
