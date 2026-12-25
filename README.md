# Vacay Vitals

**Is this the right place, at the right time, for your passport?**

Vacay Vitals is an open-source travel skill for ChatGPT and Claude. Give it a city or country, rough dates, and the passport each person will travel on. It looks up what could change your plans, then suggests what to see and eat.

[**Download the skill**](https://github.com/sindhunaydu/vacay-vitals/raw/refs/heads/main/dist/vacay-vitals.zip) · [Read the instructions](skills/vacay-vitals/SKILL.md) · [Try the scenarios](tests/scenarios.md)

## Try it

> @vacay-vitals Kyoto for a week in early April 2027. Canadian passport. I like quiet gardens and street food.

Or give it a decision to help with.

> We're going from Boston to Québec City for six days in September. I have a Brazilian passport and a valid US visitor visa. Does it matter if we fly or drive?

In the second example, the brief should check the rules for each mode of arrival before suggesting what to do in town. If you only know the country, it can compare a few possible bases. If you only know the month, that's enough to start.

## Install

Download **vacay-vitals.zip** using the link above. GitHub's green Code button downloads the whole project, including the tests. The installer needs just the skill folder in the ZIP.

| App | Set up once | Start a trip |
| --- | --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Open **Plugins → Skills → Add → Upload from your computer** and select the skill package. If your workspace offers the editor instead, use the name, description and instructions from [SKILL.md](skills/vacay-vitals/SKILL.md). | Type `@`, select **Vacay Vitals**, and add your trip details. |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Enable **Create and edit files** under Settings → Capabilities. Open **Plugins → Add → Upload plugin**, upload the ZIP, and enable it. Older layouts offer **Customize → Skills → + → Create skill → Upload a skill**. | Type `/` and select the skill, or ask “Use Vacay Vitals for…” |

**No skill menu?** Availability varies by account and workspace. Open [SKILL.md](skills/vacay-vitals/SKILL.md), copy from the “Vacay Vitals” heading onward, and paste it into a chat followed by your trip details. This works for that conversation.

Turn on web search for up-to-date checks. The skill consists of instructions. It needs no API key, server, browser extension or paid travel-data feed. Your chat provider's own access rules still apply.

## What you get

The brief starts with the biggest thing to resolve before spending money and ends with a short checklist.

| What you'll learn | What the skill looks for |
| --- | --- |
| Can everyone enter? | Passport-specific visa rules, electronic authorizations, stay limits, exemptions and known transit or return requirements. |
| What should I pack? | Daily lows and highs in °C and °F, rain and humidity. Forecasts only for dates the provider covers. |
| Could the season disrupt plans? | Local hurricane, tornado, flood, heat, snow or wildfire patterns, with active warnings identified separately. |
| What about altitude and air? | Sleeping elevation in meters and feet, local pollution patterns and a dated air-quality reading when relevant and available. |
| Should I visit a travel clinic? | Mandatory vaccine certificates, recommended vaccines and preventive medication to discuss with a clinician. |
| What's worth seeing? | Two to five popular places that fit the route, season and time available. |
| What should I order? | Two local specialties, including ingredients and dietary considerations. |

## Trust and privacy

The skill asks the assistant to check primary sources and link them beside the claims. When it cannot verify something, it should say what remains open and where to check. A forecast cannot tell you what will happen months from now. A seasonal risk alone cannot tell you a storm will hit your trip.

Use the brief to plan. Confirm entry and transit with the relevant authorities before paying for nonrefundable travel. Ask a travel clinician about personal health decisions. The skill does not book travel, apply for visas or monitor changes after your chat.

Share the passport country and any relevant document type and validity. Leave out document numbers, scans, medical records and other identifiers. The project has no backend or analytics. The chat provider processes your messages and may use web search. Use fictional details in public issues.

## Contribute

[The skill](skills/vacay-vitals/SKILL.md) follows the [Agent Skills format](https://agentskills.io/specification). Keep rules and observations out of the code so the assistant checks them at trip time. If a brief misses something, add a fictional prompt and expected behavior to [the scenarios](tests/scenarios.md).

Use Python 3.9+ from the project root to rebuild the checked-in download and run the checks. No third-party packages are required.

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -m unittest discover -s tests -v
```

The build includes only the instructions, optional OpenAI display metadata and license. Commit the rebuilt ZIP with any source changes. Tests check the file structure and that the download matches the source. Run the scenarios in a fresh chat to evaluate actual responses.

[MIT license](LICENSE)
