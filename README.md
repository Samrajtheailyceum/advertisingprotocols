# advertisingprotocols.com

**The universal protocol checker for advertising technology.**

Enter any domain. See what protocols they support. Instantly.

## What is this?

advertisingprotocols.com is a free, open-source tool that scans any domain in the advertising ecosystem and shows which advertising protocols they support. Think of it as a "protocol lookup" for adtech.

It checks for:
- **adprotocols.txt** — universal protocol capability declaration (new standard)
- **ads.txt** — authorized digital sellers
- **sellers.json** — seller identity and transparency
- **app-ads.txt** — mobile app authorized sellers
- **adagents.json** — ADCP agent discovery

And declares support for: ADCP, AAMP, ARTF, OpenRTB, OpenDirect, Deals API, AdCOM, VAST, MCP, A2A, OpenAdTrace, and more.

## The adprotocols.txt Standard

`adprotocols.txt` is a new open standard proposed by this project. Any entity in advertising publishes a simple file at:

```
https://yourdomain.com/.well-known/adprotocols.txt
```

This declares which protocols the entity supports — like ads.txt but for protocol capabilities.

### Example:
```
# adprotocols.txt — ExamplePub Inc.
entity=ExamplePub Inc.
type=publisher
domain=examplepub.com

adcp, 1.0, seller, https://adcp.examplepub.com/v1, active
openrtb, 2.6, seller, , active
artf, 1.0, seller, , testing
openadtrace, 0.1.0, participant, https://traces.examplepub.com/ingest, active
```

### Why this matters:
- Any AI agent can look up any domain and know what protocols to speak
- Build a crawlable directory of the industry's protocol capabilities
- Network effect: every new adopter makes the directory more valuable
- Protocol-neutral — benefits everyone equally

## Quick start

```bash
# Clone
git clone https://github.com/[user]/advertisingprotocols.git
cd advertisingprotocols

# Install
pip install flask

# Run
python run.py

# Open http://localhost:5000
```

## Latest News & Updates

Stay up to date with the latest advertising protocol news, standards updates, and platform API developments.

**[View Latest News](NEWS.md)** - Updated 2026-07-19

Recent highlights:
- TikTok launches MCP server for AI agent campaign management (May 2026)
- Meta's one-click Conversions API now live (July 2026)
- IAB announces SupplyChain v1.1 transparency upgrade (2026)
- Google eliminates Privacy Sandbox (2026)
- Amazon Marketing Cloud extends lookback to 25 months (Nov 2025)

## API

```bash
# Scan a single domain
curl http://localhost:5000/api/scan?domain=example.com

# Get list of known protocols
curl http://localhost:5000/api/protocols

# Health check
curl http://localhost:5000/health
```

## Related projects

- [OpenAdTrace](https://github.com/Samrajtheailyceum/open-ad-trace) — the open audit trail for agentic advertising
- [ADCP](https://docs.adcontextprotocol.org/) — Ad Context Protocol by AgenticAdvertising.org
- [AAMP](https://iabtechlab.com/standards/aamp-agentic-advertising-management-protocols/) — IAB Tech Lab's agentic advertising initiative
- [ARTF](https://iabtechlab.com/press-releases/iab-tech-lab-announces-agentic-rtb-framework-artf-v1-0-for-public-comment/) — IAB Tech Lab's real-time framework

## License

Apache 2.0

---

*A project of [advertisingprotocols.com](https://advertisingprotocols.com)*
