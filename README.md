<p align="center"><img src="docs/logo.png" alt="Lime carry-on wearing sunglasses" width="130"></p>

# Vacay Vitals

**Know before you go.** An open-source skill for ChatGPT and Claude that helps you decide where to go, when to visit and what to check before paying for the trip.

[**Download the skill**](https://github.com/sindhunaydu/vacay-vitals/raw/refs/heads/main/dist/vacay-vitals.zip) · [Build a prompt](https://sindhunaydu.github.io/vacay-vitals/) · [Read examples](docs/examples.md) · [Releases](https://github.com/sindhunaydu/vacay-vitals/releases)

> @vacay-vitals compare Bali, Phuket and the Maldives in early September. Six nights, two Indian passports, leaving from Mumbai. USD 5,000 total including flights. We want to snorkel and avoid long transfers.

The skill compares the same trip in three places. It checks entry for both travelers, separates seasonal risk from active warnings, and flags missing costs such as resort transfers. Change one detail in a follow-up to see how the recommendation changes.

## Eight ways to start

Select the skill and type a mode followed by your question, or just ask naturally. These are prompts for the assistant. They work without installing a command-line tool.

| Mode | Try saying | What you get |
| --- | --- | --- |
| **standard** | Kyoto in April for a week. Canadian passports. We’re vegetarian. | A readiness table, practical details, 2–5 sights and two local foods. |
| **quick** | I have 30 seconds. Is September a good time for San Juan? | Main trade-off, one highlight and the first action. |
| **compare** | Lisbon or Porto in October with a wheelchair? | Side-by-side costs, access, timing, paperwork and what could flip the choice. |
| **discover** | Find warm beach trips within eight hours nonstop from San Francisco. USD 4,000 for two. | Up to five ranked matches and a clear explanation when a limit rules them out. |
| **budget** | Six nights in Seoul for three in two rooms. Compare comfort levels in CAD. | Daily ranges, party totals and a list of missing costs. |
| **visa** | Boston to Québec City on a Brazilian passport with a US visitor visa. Drive or fly? | Entry, connections and return checks by traveler and route. |
| **checklist** | Flying to Nairobi via Addis Ababa in seven weeks from Toronto. Canadian passport. | A dated list with the earliest deadlines first. |
| **best-time** | Move Kyoto from March 23–29 two weeks later. Would the gardens be quieter? | Same-length windows compared for weather, holidays, crowds and likely cost. |

Start with a city, country or wish list. Rough dates are fine. Mention passport countries and any relevant visas or residence permits for each person. Add the departure city, party size, rooms, budget, currency, airfare inclusion and constraints when they matter. A must-have like step-free transit changes which places qualify.

## Inside a full brief

- **Readiness** covers entry, temperature ranges, seasonal hazards, elevation, air quality, vaccinations and medication to discuss, daily costs, crowd levels, holidays and government advisories.
- **Practicalities** include water and food safety, payments, tipping, transport, accessibility, local laws including LGBTQ+ considerations, language, etiquette, time difference, plugs, voltage and mobile data.
- **The fun part** pairs local sights and specialties with your interests, pace and dietary preferences. If different dates could help, the brief suggests another window.

Each readiness row separates the decision (**Fits**, **Plan ahead**, **Blocker**, **Unknown**) from its evidence (**Official**, **Estimate**, **Unverified**, **Conflict**). A confirmed requirement can still be a blocker. The [source directory](skills/vacay-vitals/references/sources.md) provides a starting point for 20 countries and a research method for other destinations. The skill looks up rules when you ask.

## Install

Download **vacay-vitals.zip** using the link above. GitHub's green Code button downloads the whole project, including the tests. The installer needs just the skill folder in the ZIP.

| App | Set up once | Start a trip |
| --- | --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Open **Plugins → Skills → Add → Upload from your computer** and select the skill package. If your workspace offers the editor instead, use the name, description and instructions from [SKILL.md](skills/vacay-vitals/SKILL.md). | Type `@`, select **Vacay Vitals**, and add your trip details. |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Enable **Create and edit files** under Settings → Capabilities. Open **Plugins → Add → Upload plugin**, upload the ZIP, and enable it. Older layouts offer **Customize → Skills → + → Create skill → Upload a skill**. | Type `/` and select the skill, or ask “Use Vacay Vitals for…” |

**No skill menu?** Availability varies by account and workspace. Open [SKILL.md](skills/vacay-vitals/SKILL.md), copy from the “Vacay Vitals” heading onward, and paste it into a chat followed by your trip details. This works for that conversation.

Turn on web search for up-to-date checks. The skill consists of instructions. It needs no API key, server, browser extension or paid travel-data feed. Your chat provider's own access rules still apply.

## Trust and privacy

The skill asks the assistant to check primary sources and link them beside the claims. When it cannot verify something, it should say what remains open and where to check. A forecast cannot tell you what will happen months from now. A seasonal risk alone cannot tell you a storm will hit your trip.

Use the brief to plan. Confirm entry and transit with the relevant authorities before paying for nonrefundable travel. Ask a travel clinician about personal health decisions. The skill does not book travel, apply for visas or monitor changes after your chat.

Share the passport country and any relevant document type and validity. Leave out document numbers, scans, medical records and other identifiers. The project has no backend or analytics. The chat provider processes your messages and may use web search. Use fictional details in public issues.

## Contribute

Read the [contribution guide](CONTRIBUTING.md) and [skill instructions](skills/vacay-vitals/SKILL.md). You can add an official source, try a [scenario](tests/scenarios.md), or improve the [landing page](docs/index.html). The package follows the [Agent Skills format](https://agentskills.io/specification).

Run the following from the repository root with Python 3.9 or later. The build uses the standard library.

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -m unittest discover -s tests -v
```

[GitHub Actions](https://github.com/sindhunaydu/vacay-vitals/actions) checks the packaged files and test data, rebuilds the ZIP and publishes versioned downloads when the version changes on main. Real conversations still need review in each app.

[MIT license](LICENSE)
