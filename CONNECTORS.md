# Connectors

The seats work best when they can read the company's real systems. The plugin connects to nothing itself: the seats use whichever connectors you have in Claude. These official, vendor-hosted MCP servers work well with them, and they're the same ones Anthropic's own plugins use. Connect only the ones your company uses. The skills name the kind of system ("the work tracker", "the data warehouse"), so any server of that kind works.

| Kind of system | Official servers | Other options |
|---|---|---|
| Work tracking and wiki | Atlassian (Jira, Confluence), Linear, Asana, monday.com, ClickUp, Notion | Azure DevOps |
| Code and pipelines | GitHub (read-only URL) | GitLab |
| Incidents and observability | PagerDuty, Datadog | Grafana, Sentry |
| Data warehouse | BigQuery, Snowflake, Databricks | Power BI and Fabric, dbt |
| Product analytics and customers | Amplitude (US and EU), Pendo, Intercom, HubSpot | Mixpanel, PostHog, Salesforce, Stripe |
| Documents and mail | Google Drive | Claude's Microsoft 365 and Google Workspace connectors |
| Chat | | Slack, through Claude's Slack connector |

## Connect them

- **In the Claude apps**, add them under Customize > Connectors. Most are in Claude's connector directory.
- **In Claude Code**, add a server with its address, for example `claude mcp add --transport http github https://api.githubcopilot.com/mcp/readonly`, then sign in with `/mcp`.

| Server | Address |
|---|---|
| Atlassian (Jira, Confluence) | `https://mcp.atlassian.com/v1/mcp` |
| Linear | `https://mcp.linear.app/mcp` |
| Asana | `https://mcp.asana.com/v2/mcp` |
| monday.com | `https://mcp.monday.com/mcp` |
| ClickUp | `https://mcp.clickup.com/mcp` |
| Notion | `https://mcp.notion.com/mcp` |
| GitHub (read-only) | `https://api.githubcopilot.com/mcp/readonly` |
| PagerDuty | `https://mcp.pagerduty.com/mcp` |
| Datadog | `https://mcp.datadoghq.com/api/unstable/mcp-server/mcp` |
| BigQuery | `https://bigquery.googleapis.com/mcp` |
| Amplitude (US) | `https://mcp.amplitude.com/mcp` |
| Amplitude (EU) | `https://mcp.eu.amplitude.com/mcp` |
| Pendo | `https://app.pendo.io/mcp/v0/shttp` |
| Intercom | `https://mcp.intercom.com/mcp` |
| HubSpot | `https://mcp.hubspot.com/anthropic` |
| Google Drive | `https://drivemcp.googleapis.com/mcp/v1` |

Snowflake and Databricks servers live at an address of your own account: take it from the vendor's documentation.

## Keep it read-only

- **GitHub** uses the `/readonly` URL, so it can read code, pull requests and pipelines but not change them.
- **HubSpot** acts with your own HubSpot permissions and has no read-only switch: sign in with an account that can only view the CRM.
- **Amplitude, Pendo, Datadog and PagerDuty** can change dashboards, alerts or incidents: grant read permission only. A seat never acknowledges, resolves or silences an alert on its own.
- **Google Drive** acts with your own permissions: the seats change and send nothing without your explicit approval.
- **Data warehouses:** use a role that can only read curated, documented schemas (finance marts, delivery facts, aggregated people views), never raw HR or customer tables.

## People data

No HR system is included on purpose. For leadership questions, the seats work from an aggregated, anonymised view in the warehouse with small groups suppressed. In Germany and the Netherlands, connecting tools to employee data can need the works council's agreement.

What the plugin does with your data: see [PRIVACY.md](plugins/the-human-c-suite/PRIVACY.md).
