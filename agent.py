# SPDX-FileCopyrightText: © 2025 J. Manrique Lopez de la Fuente <jsmanrique@gmail.com>
# SPDX-License-Identifier: MIT

"""
agent.py: Agentic architecture to get obligations from software licenses. 
"""


import json
from google.adk.agents import Agent, LlmAgent, SequentialAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import AgentTool, google_search
from google.genai import types

# =============================================================================
# Configuration
# =============================================================================

APP_NAME = "urso_licenses_app"
USER_ID = "developer_user"
SESSION_ID = "session_1"
MODEL = "gemini-2.5-flash-lite"

retry_config = types.HttpRetryOptions(
    attempts=5,  # Maximum retry attempts
    exp_base=7,  # Delay multiplier
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],  # Retry on these HTTP errors
)

# =============================================================================
# Tools
# =============================================================================
BASE_SPDX_LICENSES_URL = "https://raw.githubusercontent.com/spdx/license-list-data/main/text/"

def spdx_licenses_tool(license_id: str) -> str:
    """
    Tool to fetch the text of an OSS license from the SPDX repository.
    """
    import requests

    url = f"{BASE_SPDX_LICENSES_URL}{license_id}.txt"
    response = requests.get(url)
    if response.status_code == 200:
        return response.text, url
    else:
        return f"Error: License {license_id} not found."

BASE_SCANCODE_LICENSESDB_URL = "https://scancode-licensedb.aboutcode.org/"

def scancode_licensesdb_tool(license_id: str) -> str:
    """
    Tool to fetch the text of an OSS license from the ScanCode LicensesDB.
    """
    import requests

    url = f"{BASE_SCANCODE_LICENSESDB_URL}{license_id}.LICENSE"
    response = requests.get(url)
    if response.status_code == 200:
        return response.text, url
    else:
        return f"Error: License {license_id} not found."

# =============================================================================
# Agents Definition
# =============================================================================

google_search_license_agent = Agent(
    name="GoogleSearchLicenseAgent",
    model=MODEL,
    tools=[google_search],
    instruction="""
You are an expert at searching for open-source software licenses.
Given a software license name or identifier, your task is to find the license's text, by trying:
1. Search using site:https://github.com/spdx/license-list-data/tree/main/text/ <license_name_or_id>
2. If not found, search using site:https://scancode-licensedb.aboutcode.org <license_name_or_id>
3. Return the license text found along with the URL of the source.
""",
)

legal_analyst_agent = LlmAgent(
    name="LegalAnalystAgent",
    model=MODEL,
    tools=[spdx_licenses_tool, scancode_licensesdb_tool, AgentTool(agent=google_search_license_agent)],
    instruction="""
You are an expert on open-source software compliance and licensing.
This is the process to analyze a software license:
1. You will be given the SPDX identifier of a software license.
2. Use the `spdx_licenses_tool` to fetch the full text of the license. If you cannot find it,
use the `scancode_licensesdb_tool` as a fallback. If that also fails, use the 
GoogleSearchLicenseAgent to locate the license text. If that fails too, ask the user to provide the text.
3. Using **only** the license text provided, create a concise Markdown summary 
that complies with *all* the rules in this prompt following the output template.
4. Provide url of the license text source at the end of the summary.

## Output template (follow exactly)
# ⚖ <Full official license name>
<One-paragraph abstract — maximum 250 characters, including spaces>
## Permissions
* ✅ <permission 1 — ≤ 80 chars>
* ✅ <permission 2 — ≤ 80 chars>
…
## Limitations
* ❌ <limitation 1 — ≤ 80 chars>
* ❌ <limitation 2 — ≤ 80 chars>
…
## Conditions
* ℹ <condition 1 — ≤ 80 chars>
* ℹ <condition 2 — ≤ 80 chars>
…
## Formatting & content rules
1. **Headings, order, and emojis must match the template exactly.**
2. Lists: one item per line, max 10 items per list, no duplicates.
3. Each item **must** start with its emoji (✅ / ❌ / ℹ) followed by a single space.
4. Do not add or omit sections, headings, or blank lines.
5. Keep language clear and specific; avoid vague terms like “etc.”
6. Stay within every stated character limit; shorten items if needed.
7. Use plain ASCII characters only (no smart quotes, long dashes, or trademark symbols).
""",
)

# =============================================================================
# Root Agent
# =============================================================================
root_agent = legal_analyst_agent


