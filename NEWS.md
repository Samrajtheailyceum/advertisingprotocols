# Advertising Protocols News & Updates

**Last Updated:** 2026-07-19

A curated collection of the latest advertising technology protocol news, standards updates, and platform API developments.

---

## Table of Contents

- [TikTok MCP](#tiktok-mcp)
- [Meta MCP / Conversions API](#meta-mcp--conversions-api)
- [IAB Tech Lab Standards](#iab-tech-lab-standards)
- [ADCP (Ad Context Protocol)](#adcp-ad-context-protocol)
- [Google Privacy Sandbox](#google-privacy-sandbox)
- [Platform MCPs](#platform-mcps)
  - [Amazon Marketing Cloud](#amazon-marketing-cloud)
  - [LinkedIn Conversions API](#linkedin-conversions-api)
  - [Snapchat Conversions API](#snapchat-conversions-api)
  - [Pinterest Conversions API](#pinterest-conversions-api)

---

## TikTok MCP

### [TikTok launches MCP server to let AI agents run campaigns](https://digiday.com/marketing/tiktok-launches-mcp-server-to-let-ai-agents-run-campaigns/)
**Source:** Digiday | **Date:** 2026-05-13 | **Category:** tiktok-mcp
**Tags:** #mcp #ai-agents #campaign-automation #tiktok-world-2026

**Summary:** TikTok announced its official Ads MCP Server at TikTok World 2026, joining Google and Meta in shipping platform-official Model Context Protocol servers. The system enables AI agents to create, manage, optimize, and analyze campaigns without requiring advertisers to manually operate through TikTok Ads Manager. This announcement follows Google (April 28) and Meta (April 29) in providing vendor-blessed bridges that let AI agents read and act on advertising accounts.

**Key Takeaways:**
- Official TikTok Ads MCP server announced May 13, 2026 at TikTok World
- Enables AI agents like Claude and ChatGPT to connect directly to TikTok's ad platform
- Companion developer toolkit called "TikTok Ads Skills" also announced
- As of early June 2026, this is an announcement without public documentation or GA date
- Third-party MCP servers already available for TikTok Marketing API integration

**Related Resources:**
- [TikTok Ads MCP Server GitHub - AdsMCP](https://github.com/AdsMCP/tiktok-ads-mcp-server)
- [Official TikTok Agentic Hub Documentation](https://ads.tiktok.com/help/article/about-tiktok-for-business-agentic-hub-and-mcp-server?lang=en)

---

### [TikTok introduces AI agent infrastructure and new ad formats at TikTok World 2026](https://www.mobilemarketingreads.com/tiktok-introduces-ai-agent-infrastructure-and-new-ad-formats-at-tiktok-world-2026/)
**Source:** Mobile Marketing Reads | **Date:** 2026-05-13 | **Category:** tiktok-mcp
**Tags:** #tiktok-world #ai-infrastructure #ad-formats

**Summary:** At TikTok World 2026, TikTok unveiled comprehensive AI agent infrastructure alongside new advertising formats, positioning itself as a major player in agentic advertising. The company's approach combines direct API access through MCP servers with pre-built "skills" that abstract common campaign workflows, lowering the barrier to entry for advertisers looking to automate their TikTok advertising operations.

**Key Takeaways:**
- Comprehensive AI agent infrastructure announced
- New ad formats designed for AI-driven campaign creation
- Focus on making agentic advertising accessible to broader advertiser base
- Integration with popular AI assistants like Claude and ChatGPT

---

## Meta MCP / Conversions API

### [Meta's free one-click Conversions API is now live - no developer needed](https://ppc.land/metas-free-one-click-conversions-api-is-now-live-no-developer-needed/)
**Source:** PPC Land | **Date:** 2026-07 | **Category:** meta-mcp
**Tags:** #conversions-api #capi #server-side-tracking #measurement

**Summary:** Meta has rolled out what it calls the Meta-enabled Conversions API, a no-cost, one-click path to server-side tracking that requires no developer, no custom code, and no ongoing maintenance. This significantly lowers the barrier to implementing server-side conversion tracking, which Meta data shows delivers an average 17.8% lower cost per result versus advertisers without Conversions API setups for web events.

**Key Takeaways:**
- One-click Conversions API setup now live for eligible accounts
- No developer or custom code required
- Advertisers with CAPI see 17.8% lower cost per result on average
- Removes major technical barrier to server-side tracking adoption

---

### [Meta launches Ads AI Connectors with MCP and CLI](https://commonthreadco.com/blogs/coachs-corner/meta-ai-mcp-cli-ads-connectors-ecommerce)
**Source:** Common Thread Collective | **Date:** 2026-06-30 | **Category:** meta-mcp
**Tags:** #mcp #ai-connectors #cli #api-access

**Summary:** Meta launched Meta Ads AI Connectors in open beta, providing advertisers with a direct bridge between their ad accounts and third-party AI tools like ChatGPT and Claude. The launch includes two key components: a Model Context Protocol (MCP) server and a command-line interface (CLI) that lets AI agents operate inside Meta ad accounts with full read and write access. Additionally, Meta shipped a Developer Tools MCP that allows AI coding agents to query Meta's developer platform for API discovery, error troubleshooting, app health, and compliance deadlines.

**Key Takeaways:**
- Meta Ads AI Connectors launched in open beta
- Includes both MCP server and CLI for AI agent access
- Full read and write access to Meta ad accounts
- Separate Developer Tools MCP for API management and troubleshooting
- Enables direct integration with Claude, ChatGPT, and other AI assistants

---

### [Meta upgrades Pixel and Conversions API to close the gap for small advertisers](https://ppc.land/meta-upgrades-pixel-and-conversions-api-to-close-the-gap-for-small-advertisers/)
**Source:** PPC Land | **Date:** 2026-04-15 | **Category:** meta-mcp
**Tags:** #meta-pixel #ai-enhancement #conversions-api #measurement

**Summary:** On April 15, 2026, Meta announced two significant updates to its advertising measurement infrastructure: an AI-assisted upgrade to the Meta Pixel and a simplified one-click setup path for the Conversions API. The AI-enhanced Pixel automatically attaches product names, availability, and business details to events, removing the need for developers to maintain that metadata manually. As of July 2026, the one-click Conversions API is live for eligible accounts and the AI Pixel's 30-day review windows have largely closed, making the feature active by default on most existing Pixels.

**Key Takeaways:**
- AI-enhanced Pixel auto-attaches product metadata (names, availability, business details)
- Removes need for manual developer metadata maintenance
- One-click CAPI setup eliminates technical barriers
- Features specifically designed to level playing field for small advertisers
- Both features now generally available as of July 2026

---

## IAB Tech Lab Standards

### [IAB Tech Lab Announces SupplyChain v1.1 Transparency Upgrade](https://www.prnewswire.com/news-releases/iab-tech-lab-announces-supplychain-v1-1-transparency-upgrade-to-strengthen-trust-in-the-open-internet-302806931.html)
**Source:** PR Newswire / IAB Tech Lab | **Date:** 2026 | **Category:** iab-standards
**Tags:** #supplychain #openrtb #transparency #supply-path-optimization

**Summary:** IAB Tech Lab announced SupplyChain v1.1, a significant proposed upgrade to the OpenRTB SupplyChain Object designed to give advertisers and buyers a more complete view of how programmatic bid requests are generated and handled. The update strengthens supply path transparency and aims to improve trust in the open internet advertising ecosystem. Public comment is open until August 21, 2026.

**Key Takeaways:**
- SupplyChain v1.1 proposed upgrade to OpenRTB SupplyChain Object
- Enhanced transparency for programmatic bid request generation and handling
- Provides more complete view for advertisers and buyers
- Public comment period open through August 21, 2026
- Part of broader industry effort to strengthen trust and transparency

**Related Standards:**
- Works in conjunction with sellers.json and ads.txt
- Complements OpenRTB SupplyChain Object

---

### [IAB Tech Lab Releases 2026 OpenRTB Roadmap](https://iabtechlab.com/resolve-to-update-your-tech-lab-standards-in-2026/)
**Source:** IAB Tech Lab | **Date:** 2026-01 | **Category:** iab-standards
**Tags:** #openrtb #roadmap #live-content #standards-updates

**Summary:** IAB Tech Lab released its 2026 roadmap for OpenRTB and related standards, emphasizing a bi-annual release cycle for GPP (Global Privacy Platform) updates to provide companies with a more predictable roadmap for development aligned with evolving privacy regulations. The roadmap includes new Attributes standards and Substitution Macros for programmatic auctions focused on live content, introducing standardized bid stream signals that help define whether content is a livestream, real-time, or first broadcast.

**Key Takeaways:**
- Bi-annual release cycle for GPP updates in 2026
- New OpenRTB attributes for live content programmatic buying
- Standardized bid stream signals for livestream identification
- Campaign Data Standards released for public comment (deadline July 6, 2026)
- More predictable update schedule for industry planning

---

### [IAB Tech Lab's Agentic roadmap: AAMP - Agentic Advertising Management Protocols](https://iabtechlab.com/resolve-to-update-your-tech-lab-standards-in-2026/)
**Source:** IAB Tech Lab | **Date:** 2026 | **Category:** iab-standards
**Tags:** #aamp #agentic-advertising #ai-agents #standards

**Summary:** IAB Tech Lab consolidated its agentic advertising standards initiatives under a single framework called AAMP (Agentic Advertising Management Protocols). This unified initiative brings together various Standards for Agentic Advertising that were previously scattered across multiple working groups, providing a cohesive framework for AI agents operating in advertising environments.

**Key Takeaways:**
- AAMP consolidates agentic advertising standards into single initiative
- Provides unified framework for AI agent operations in advertising
- Part of IAB's broader push to standardize agentic advertising infrastructure
- Complements ADCP and other emerging agent-focused protocols

**Related Initiatives:**
- [ARTF (Agentic RTB Framework)](https://iabtechlab.com/standards/aamp-agentic-advertising-management-protocols/)

---

### [IAB releases standardized definitions for six core CTV ad formats](https://www.streamtvinsider.com/advertising/iab-tech-lab-releases-standards-six-ctv-ad-formats)
**Source:** Stream TV Insider | **Date:** 2026 | **Category:** iab-standards
**Tags:** #ctv #ad-formats #connected-tv #programmatic

**Summary:** IAB Tech Lab released standardized definitions for six core CTV (Connected TV) ad formats alongside updated programmatic connected TV guidance. The standardization effort aims to make buying and selling new CTV ad formats more efficient and consistent at scale across the industry, reducing fragmentation and improving interoperability.

**Key Takeaways:**
- Six core CTV ad formats now standardized
- Updated programmatic CTV guidance published
- Aims to reduce format fragmentation across platforms
- Improves efficiency and consistency for CTV ad buying and selling
- Supports growing CTV advertising market

---

### [Data Deletion Request Framework Version 2 introduces enhanced security and interoperability](https://iabtechlab.com/resolve-to-update-your-tech-lab-standards-in-2026/)
**Source:** IAB Tech Lab | **Date:** 2026 | **Category:** iab-standards
**Tags:** #privacy #gdpr #ccpa #data-deletion #compliance

**Summary:** Version 2 of the Data Deletion Request Framework introduces standardized object formats, encoding methods, and security enhancements designed to improve interoperability and reduce compliance risk. The update makes it easier for companies to handle data deletion requests across the advertising ecosystem in compliance with GDPR, CCPA, and other privacy regulations.

**Key Takeaways:**
- Version 2 of Data Deletion Request Framework released
- Standardized object formats and encoding methods
- Enhanced security features
- Improved interoperability across platforms
- Reduces compliance risk for privacy regulation adherence

---

## ADCP (Ad Context Protocol)

### [Ad Context Protocol plans 2026 expansion to creative generation and attribution](https://digiday.com/media-buying/wtf-ad-context-protocol/)
**Source:** Digiday | **Date:** 2026 | **Category:** adcp
**Tags:** #adcp #creative-generation #attribution #open-standard

**Summary:** The consortium behind AdCP (Ad Context Protocol) plans to expand its scope in 2026 to cover creative generation and performance attribution as AI systems take on a greater share of the advertising workflow. AdCP is an open standard that enables AI agents to discover inventory, buy media, build creatives, activate audiences, manage accounts, and activate pre-negotiated packages at serve time across advertising platforms. The group is launching as an open-source initiative with a non-profit governing entity to follow, including representation from publishers, advertisers, agencies, and ad tech platforms.

**Key Takeaways:**
- 2026 expansion to cover creative generation and performance attribution
- Open standard for AI agent operations in advertising
- Complements (not replaces) OpenRTB
- Open-source initiative with transparent governance model
- Documentation available at docs.adcontextprotocol.org
- GitHub repository: adcontextprotocol/adcp

**Protocol Capabilities:**
- Inventory discovery
- Media buying
- Creative building
- Audience activation
- Account management
- Package activation at serve time

---

## Google Privacy Sandbox

### [Google eliminates Privacy Sandbox and remaining 10 technologies](https://www.emarketer.com/content/google-s-privacy-sandbox-elimination-ends-quest-cookieless-chrome)
**Source:** eMarketer | **Date:** 2026 | **Category:** privacy-sandbox
**Tags:** #privacy-sandbox #third-party-cookies #chrome #google

**Summary:** Google has officially eliminated its Privacy Sandbox and removed the remaining 10 Sandbox technologies that were still available, marking an end to its yearslong plan to pivot away from third-party cookies on Chrome. The company cited limited uptake as a major reason for retiring parts of the project, along with regulatory scrutiny from the U.S., U.K., and EU investigating whether changes would hurt competition in ad tech.

**Key Takeaways:**
- Privacy Sandbox officially eliminated
- Remaining 10 technologies removed
- Third-party cookies will remain in Chrome
- Limited adoption cited as key factor
- Regulatory concerns played significant role
- CHIPS (Cookies Having Independent Partitioned State) will be retained
- Attribution Reporting API and other tools being deprecated

**Technologies Being Eliminated:**
- IP protection
- Attribution Reporting API for Chrome and Android
- Private Aggregation
- Protected Audience API

**Technologies Being Retained:**
- CHIPS (Cookies Having Independent Partitioned State)

---

### [Google simplifies Analytics and Ads data sharing with Consent Mode requirement](https://segwise.ai/blog/google-privacy-sandbox-shutdown-reason)
**Source:** Segwise | **Date:** 2026-06-15 | **Category:** privacy-sandbox
**Tags:** #google-analytics #google-ads #consent-mode #privacy

**Summary:** Starting June 15, 2026, Google is simplifying how data is shared between Google Analytics and Google Ads. Google Ads will only collect advertising data if the user explicitly grants permission via the 'ad_storage' signal in Consent Mode. This change represents a shift toward more explicit consent-based data collection practices.

**Key Takeaways:**
- Effective June 15, 2026
- Google Ads requires explicit 'ad_storage' consent signal
- Simplifies data sharing between Analytics and Ads
- Moves toward explicit consent-based model
- Part of broader privacy-focused changes

---

## Platform MCPs

### Amazon Marketing Cloud

#### [Amazon Marketing Cloud extends lookback window to 25 months](https://ppc.land/amazon-extends-marketing-cloud-lookback-window-from-13-to-25-months/)
**Source:** PPC Land | **Date:** 2025-11-11 | **Category:** platform-mcps
**Tags:** #amc #amazon-marketing-cloud #data-retention #year-over-year-analysis

**Summary:** Amazon Marketing Cloud expanded its advertising data lookback window from 13 months to 25 months, enabling more comprehensive year-over-year performance analysis and historical insights. The expansion became available in the United States and Canada on November 11, 2025, with additional regional rollouts scheduled for Q1 2026.

**Key Takeaways:**
- Lookback window extended from 13 to 25 months
- Enables better year-over-year comparisons
- Available in US and Canada as of November 11, 2025
- Additional markets rolling out in Q1 2026
- Supports more comprehensive historical analysis

---

#### [Amazon Ads enhances AI agent AMC skills with query editor capabilities](https://advertising.amazon.com/resources/whats-new/enhanced-ads-agent-interactivity-for-amazon-marketing-cloud)
**Source:** Amazon Ads | **Date:** 2026-03-31 | **Category:** platform-mcps
**Tags:** #amc #ai-agents #query-editor #sql-development

**Summary:** As of March 31, 2026, Amazon Ads enhanced Ads Agent's Amazon Marketing Cloud (AMC) skills with new query editor capabilities that streamline SQL development workflows. AI-powered controls are now accessible directly from a right-click context menu in the query editor, and the updated "Edit" feature sends selected SQL directly to the Ads Agent chat window, allowing users to add custom prompts and refine queries conversationally.

**Key Takeaways:**
- Enhanced query editor with AI-powered controls
- Right-click context menu for quick AI access
- Conversational SQL query refinement
- Streamlined workflow for AMC query development
- Available as of March 31, 2026

---

#### [Amazon Ads launches MCP server for direct AI agent integration](https://mcpplaygroundonline.com/blog/amazon-ads-mcp-claude-automation-guide)
**Source:** MCP Playground | **Date:** 2026-02-02 | **Category:** platform-mcps
**Tags:** #mcp #amazon-ads #api #ai-automation

**Summary:** On February 2, 2026, Amazon Ads officially launched its MCP server into open beta, giving any Amazon Ads API partner the ability to connect Claude or any other MCP-compatible AI directly to their live ad account data. A recent addition allows advertisers to run saved Amazon Marketing Cloud (AMC) queries through the MCP server using their own large language models.

**Key Takeaways:**
- Amazon Ads MCP server in open beta as of February 2, 2026
- Direct integration with Claude and other MCP-compatible AI tools
- Access to live ad account data through AI agents
- Can execute saved AMC queries through MCP
- Available to all Amazon Ads API partners

---

### LinkedIn Conversions API

#### [LinkedIn adds new user identifiers for improved conversion matching](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api?view=li-lms-2026-06)
**Source:** Microsoft Learn / LinkedIn | **Date:** 2026 | **Category:** platform-mcps
**Tags:** #linkedin-capi #conversions-api #user-matching #attribution

**Summary:** LinkedIn has added new optional user identifiers in the userIds object in the Conversion Event User Schema for /rest/conversionEvents to improve match rates and attribution performance, available on all active API versions. The new identifiers include PLAINTEXT_IP_ADDRESS (IPv4 only) and GOOGLE_AID (Google Advertising ID for Android devices). Additionally, starting March 16, 2026, webhook validation is being enforced while sending push events for LEAD_ACTION type.

**Key Takeaways:**
- New user identifiers: PLAINTEXT_IP_ADDRESS and GOOGLE_AID
- Improves match rates and attribution accuracy
- Available across all active API versions
- Webhook validation required starting March 16, 2026 for lead actions
- IPv4 addresses only for IP matching (IPv6 not yet supported)

---

#### [LinkedIn introduces Qualified Lead Optimization for lead gen campaigns](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/recent-changes?view=li-lms-2026-06)
**Source:** Microsoft Learn / LinkedIn | **Date:** 2026-02 | **Category:** platform-mcps
**Tags:** #linkedin-ads #lead-generation #optimization #qualified-leads

**Summary:** Starting with the 202602 API version, LinkedIn introduced MAX_QUALIFIED_LEAD as a supported value for optimizationTargetType field in the /adCampaigns and /adBudgetPricing endpoints when using LEAD_GENERATION as campaign objectiveType. This allows advertisers to optimize lead generation campaigns to target high-quality leads rather than maximizing lead volume.

**Key Takeaways:**
- MAX_QUALIFIED_LEAD optimization target introduced
- Available in API version 202602 and later
- Optimizes for lead quality over quantity
- Available for LEAD_GENERATION objective type campaigns
- Improves efficiency of B2B lead generation

---

#### [New Lead Sync API consolidates LinkedIn lead syncing capabilities](https://www.linkedin.com/developers/news/featured-updates/conversions-and-leadsync-api)
**Source:** LinkedIn Developers | **Date:** 2026 | **Category:** platform-mcps
**Tags:** #lead-sync-api #linkedin-ads #lead-generation #api-consolidation

**Summary:** The new Lead Sync API simplifies LinkedIn lead syncing capabilities by consolidating the Ads and Events Lead Sync APIs into a single API and provides the ability to collect leads from additional organic sources, with customized form field mapping to ensure lead information gets mapped to the right system fields.

**Key Takeaways:**
- Consolidates Ads and Events Lead Sync APIs into single API
- Supports organic lead sources in addition to paid
- Customized form field mapping
- Improved lead data accuracy and system integration
- Simplifies implementation and maintenance

---

### Snapchat Conversions API

#### [Snapchat CAPI now available on Databricks Marketplace](https://www.databricks.com/blog/snapchat-conversions-api-databricks-marketplace)
**Source:** Databricks Blog | **Date:** 2026 | **Category:** platform-mcps
**Tags:** #snapchat-capi #databricks #data-lakehouse #event-matching

**Summary:** Snapchat's Conversions API (CAPI) is now available on Databricks Marketplace, enabling teams to send web, app, and offline events from the Lakehouse directly to Snapchat to improve Event Match Quality and campaign measurement. This integration allows data teams to leverage their existing Databricks infrastructure for conversion tracking without additional data pipeline development.

**Key Takeaways:**
- Snapchat CAPI available on Databricks Marketplace
- Direct integration from Databricks Lakehouse to Snapchat
- Supports web, app, and offline events
- Improves Event Match Quality
- Reduces need for custom data pipeline development

---

#### [Snapchat expands placement bundling options for lower funnel optimization](https://web.swipeinsight.app/topics/snapchat-ads)
**Source:** Swipe Insight | **Date:** 2026-05-06 | **Category:** platform-mcps
**Tags:** #snapchat-ads #placements #optimization #lower-funnel

**Summary:** From May 6, 2026, the FEED placement can be bundled with the CHAT_FEED for lower funnel optimization goals (Pixel, App events), meaning that placements like INTERSTITIAL_CONTENT, INTERSTITIAL_USER and FEED can be bundled with the CHAT_FEED. This provides advertisers with more flexibility in placement strategies for conversion-focused campaigns.

**Key Takeaways:**
- Effective May 6, 2026
- FEED and CHAT_FEED can be bundled for lower funnel goals
- Applies to Pixel and App event optimization
- More placement flexibility for conversion campaigns
- Expands reach for performance-focused advertisers

---

### Pinterest Conversions API

#### [Pinterest Conversions API enables server-side tracking without Pinterest Tag](https://www.socialmediatoday.com/news/pinterest-provides-new-insights-for-marketers-updated-conversions-api/634209/)
**Source:** Social Media Today | **Date:** 2026 | **Category:** platform-mcps
**Tags:** #pinterest-capi #conversions-api #server-side-tracking

**Summary:** Pinterest's Conversions API enables advertisers to send their off-platform conversion data directly to Pinterest via a server-to-server process, without requiring a Pinterest Tag. This provides an alternative tracking method that's less susceptible to browser-based tracking limitations and provides more reliable conversion data.

**Key Takeaways:**
- Server-to-server conversion tracking
- No Pinterest Tag required
- More reliable than browser-based tracking only
- Reduces impact of tracking prevention technologies
- Complements existing Pinterest Tag implementation

---

## Related Resources

### Official Documentation
- [TikTok Agentic Hub](https://ads.tiktok.com/help/article/about-tiktok-for-business-agentic-hub-and-mcp-server?lang=en)
- [Meta Conversions API](https://developers.facebook.com/documentation/ads-commerce/conversions-api)
- [IAB Tech Lab Standards](https://iabtechlab.com/)
- [ADCP Documentation](https://docs.adcontextprotocol.org/)
- [Amazon Ads](https://advertising.amazon.com/)
- [LinkedIn Marketing API](https://learn.microsoft.com/en-us/linkedin/marketing/)

### GitHub Repositories
- [TikTok Ads MCP Server](https://github.com/AdsMCP/tiktok-ads-mcp-server)
- [Ad Context Protocol](https://github.com/adcontextprotocol/adcp)

### Industry News Sources
- [Digiday](https://digiday.com/)
- [AdExchanger](https://www.adexchanger.com/)
- [PPC Land](https://ppc.land/)
- [Social Media Today](https://www.socialmediatoday.com/)
- [eMarketer](https://www.emarketer.com/)

---

## Contributing

To submit news updates or corrections:
1. Ensure the source is publicly accessible and properly cited
2. Include publication date, source, and relevant tags
3. Write an original 2-4 sentence summary
4. Add key takeaways in bullet format
5. Submit via pull request with supporting links

## License

This news compilation is maintained as part of the [advertisingprotocols.com](https://advertisingprotocols.com) project and is licensed under Apache 2.0.

---

*Maintained by [advertisingprotocols.com](https://advertisingprotocols.com) - The universal protocol checker for advertising technology*
