# f*ck_data_brokers.py

[![Tests](https://github.com/gary23w/f-ck_data_brokers/actions/workflows/tests.yml/badge.svg)](https://github.com/gary23w/f-ck_data_brokers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/gary23w/f-ck_data_brokers?style=flat)](https://github.com/gary23w/f-ck_data_brokers/stargazers)
[![Forks](https://img.shields.io/github/forks/gary23w/f-ck_data_brokers?style=flat)](https://github.com/gary23w/f-ck_data_brokers/forks)
[![License](https://img.shields.io/github/license/gary23w/f-ck_data_brokers)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/gary23w/f-ck_data_brokers)](https://github.com/gary23w/f-ck_data_brokers/commits/main)

[![Join the Agent Garrett Discord](https://img.shields.io/badge/Discord-Join%20Agent%20Garrett-5865F2?logo=discord&logoColor=white)](https://agent.garrettstimpson.ca/discord)

> **Free and open source, for anyone to use. By using it you accept the [policy](policy.md):** you send the letters and you are responsible for them. The people who make this tool are not responsible for how anyone uses it.

I remove people's data from data brokers. It is one of my main part-time jobs, and it has been a wild ride.

All I want to do is help people. In the world of AI, that has become next to impossible. From where I sit, data brokers have ramped up production almost 1000x since GPT-4 came out. Every scraper got smarter, every profile got fatter, and every "people search" site got a hundred cousins.

Then it hit me: I do not have a trillion dollars. By my rough estimate that is what it would cost in compute to clean up everyone's data for them, properly and automatically. I cannot do it for everyone.

I am fed up with what everyone is put through. So here is my response:

**`f*ck_data_brokers.py`**

Python. No dependencies. Free. It runs on your computer and helps you send deletion and opt-out requests to data brokers.

## Star this repository

Every star is one more person these companies have to answer. The more stars, the sooner they learn their lesson.

It costs you one click. It costs them a compliance department.

## The platinum option: let Agent Garrett do it

This tool is free and always will be. It is also work. There are the companies, their excuses, their forms, their silence, and then next month they collect you again.

[Agent Garrett](https://agent.garrettstimpson.ca/remove) is the service I built to do all of it for you. Set it and forget it (you can do it for free with this tool if you cannot afford the subscription!).

Agent Garrett does not get bored or get tired. It keeps following up when a broker stalls.

## Quick start

You need Python 3.8 or newer and an email address you can send from. The tool has no Python dependencies and runs without an AI account or subscription.

Install with pip to get the script and its bundled lists.

```sh
python -m pip install fuck-data-brokers
fuck-data-brokers
```

You can also clone the repository or choose **Code → Download ZIP** on GitHub. Keep the full checkout or extracted folder together, then run `python fuck_data_brokers.py` from its root.

The examples below use the script. If you installed with pip, replace `python fuck_data_brokers.py` with `fuck-data-brokers`.

1. Choose **Set up or edit my details**. Enter your name and email address, then pick the jurisdiction for your request. Other profile details are optional.
2. Choose **Browse brokers by region** to load the broker list and look through it. Start with a broker you recognise or have reason to think holds your information.
3. Choose **Prepare deletion letters for review**. Enter part of a broker’s name to narrow the drafts, or press Enter to prepare up to 20 eligible letters. Review the recipients and letter text in `send.html`.

If you prefer commands, set up your profile first and then try one draft.

```sh
python fuck_data_brokers.py brokers
python fuck_data_brokers.py find "broker name"
python fuck_data_brokers.py letters --match "broker name" --limit 1
```

Replace `broker name` with a distinctive part of the name shown in the list. `--match` searches for text within names, so check the recipient before sending. Run `python fuck_data_brokers.py --help` for the full command list.

## Regional coverage

**Your jurisdiction** sets the wording of the letters and the complaint guidance.

**Browse brokers by region** shows brokers whose recorded coverage includes a jurisdiction in that group. To draft for a broker you found while browsing, filter by its name.

The setup menu has 19 jurisdiction-specific options, plus **Anywhere else**.

| Browse region | Countries and jurisdictions |
|---|---|
| Africa | South Africa |
| Asia | Japan<br>Israel |
| Europe | European Union, Norway, Iceland or Liechtenstein<br>United Kingdom<br>Switzerland |
| North America | California<br>Another US state<br>Quebec<br>Canada, outside Quebec<br>Mexico |
| Oceania | Australia |
| South America | Argentina<br>Brazil<br>Chile<br>Colombia<br>Ecuador<br>Peru<br>Uruguay |

<details>
<summary>Request templates and complaint guidance by jurisdiction</summary>

Whether a template applies depends on the broker and the circumstances.

| Jurisdiction | Request template | Complaint guidance |
|---|---|---|
| South Africa | Protection of Personal Information Act (POPIA) | Information Regulator |
| Japan | Act on the Protection of Personal Information (APPI) | Personal Information Protection Commission |
| Israel | Protection of Privacy Law | Privacy Protection Authority |
| European Union, Norway, Iceland or Liechtenstein | GDPR | National data protection authority |
| United Kingdom | UK GDPR | Information Commissioner’s Office |
| Switzerland | Federal Act on Data Protection (FADP) | Federal Data Protection and Information Commissioner |
| California | California Consumer Privacy Act (CCPA) | California Privacy Protection Agency |
| Another US state | General state privacy law template | State attorney general |
| Quebec | Law 25 | Commission d’accès à l’information |
| Canada, outside Quebec | Personal Information Protection and Electronic Documents Act (PIPEDA) | Office of the Privacy Commissioner of Canada, with provincial guidance where applicable |
| Mexico | LFPDPPP | Secretaría Anticorrupción y Buen Gobierno |
| Australia | Privacy Act 1988 and Australian Privacy Principles 7 and 11 | Office of the Australian Information Commissioner |
| Argentina | Law 25,326 | Agencia de Acceso a la Información Pública |
| Brazil | Lei Geral de Proteção de Dados (LGPD) | Autoridade Nacional de Proteção de Dados |
| Chile | Law 19.628 | Civil court |
| Colombia | Law 1581 of 2012 | Superintendencia de Industria y Comercio |
| Ecuador | Organic Law on Personal Data Protection | Superintendencia de Protección de Datos Personales |
| Peru | Law 29733 and its regulation | Autoridad Nacional de Protección de Datos Personales |
| Uruguay | Law 18,331 | Unidad Reguladora y de Control de Datos Personales |

</details>

**Anywhere else** requests deletion under the broker’s own privacy policy. The tool has no configured complaint route for that option.

The browser also offers **Region unspecified** for entries without coverage recorded under one of the six groups, and **All brokers** for the combined list. Many entries fall under **Region unspecified**.

A jurisdiction can have a template even when the bundled list has no brokers tagged specifically for it. The registry where a broker appears is a source for its listing. Regional coverage is recorded separately.

The Australian template asks for a direct marketing opt-out and for information the broker no longer needs to be destroyed or de-identified. The **Another US state** option uses general wording because state laws vary.

In California, you can also use the state’s free [Delete Request and Opt-out Platform (DROP)](https://privacy.ca.gov/drop/).

## Send and track requests

**Send by hand.** Open the generated `send.html` page. Each draft has buttons to open it in your mail app or Gmail, and to copy the recipient, subject and message. Review the draft and press Send in your mailbox. Use the reference shown on the send page to record what you actually sent.

```sh
python fuck_data_brokers.py sent req-1a2b3c4d
```

Replace the example reference with your own. You can pass several references in one command.

Use `sent all` only if you’ve sent every pending email on the page. It records the pending email drafts as sent and clears the queued email. Record submitted forms by reference.

**Send through the tool.** Run `python fuck_data_brokers.py send` after reviewing the queue. It sends pending messages through your mailbox over SMTP and records the ones it sends.

For mail providers that support app passwords, use an app password. The tool accepts it at the prompt or through `FDB_SMTP_PASS` and keeps it out of the saved profile.

**Use a broker’s web form.** Run `python fuck_data_brokers.py forms` to open the workflow for form-only brokers and requests referred to a form. The generated `forms.html` gives you the link and text to paste. Fill in the form, complete any CAPTCHA, submit it yourself, then record the request by reference with `sent`.

Before opening the form, you can run `python fuck_data_brokers.py checkform req-1a2b3c4d` with your reference. It reads the form from the broker’s site or a recognised form provider and reports the fields it finds. It sends no profile details and submits nothing.

If the form asks for government ID and you choose to decline, run `python fuck_data_brokers.py noid req-1a2b3c4d` with your reference. The tool can draft a follow-up when it has an email address, or show the complaint guidance available for your jurisdiction.

**Handle replies and follow-ups.** Choose **A broker answered. What now?** or run `python fuck_data_brokers.py reply` and paste the reply. The tool classifies it and drafts an answer when needed.

Use `status` to check progress and `chase` to prepare reminders or show complaint guidance.

When a broker says it deleted your data or found no record, the tool records the broker’s response. Independent verification is up to you.

## Put it on a schedule

```sh
python fuck_data_brokers.py auto
```

`auto` refreshes the broker list, prepares the next batch of letters and forms, drafts overdue reminders, and rebuilds the review pages. It prepares up to 20 new email drafts by default.

Existing requests are tracked across runs. After 180 days from sending, a request closed as deleted or no record found may be eligible for a new email request.

You can run `auto` from Task Scheduler on Windows or cron on Linux and macOS.

Sending is optional. Add `--send` to send queued mail with the app password in `FDB_SMTP_PASS`. Add `--inbox` to check for replies over IMAP using that password. To check replies on demand, run `python fuck_data_brokers.py inbox`.

## Where your data goes

- **On your computer.** Your details and request history are stored in `state.json` under `.fuck_data_brokers` in your home folder. Drafts and generated review pages are in the `outbox` subfolder. Set `FDB_HOME` to use a different folder or keep separate profiles.
- **To the broker and your mail provider.** A letter contains your name and email address, plus any second email, locality, region, and country or territory you entered. The template asks the broker to use these details only to handle your request. A broker might receive your details for the first time when you contact it, so review who gets each letter.
- **When you enable inbox access.** The tool opens your inbox read-only over IMAP, checks message headers and downloads candidate broker replies or delivery failures. You can also paste individual replies with `reply`.
- **When you use an AI client.** MCP runs the script locally. Details you give the AI and data returned by its tool calls may be processed or retained by your AI provider under its own settings and terms.

## Use it with your AI

The script can run as an MCP server. Here’s an example configuration for a compatible client. Replace the path with the location of your script.

```json
{
  "mcpServers": {
    "fuck_data_brokers": {
      "command": "python",
      "args": ["/path/to/fuck_data_brokers.py", "mcp"]
    }
  }
}
```

Ask the AI to find a broker and prepare one letter for review. The MCP tool descriptions tell the AI to ask before sending. Check the recipient and message before approving a send.

## The broker list

The bundled list, `brokers.json`, draws from three public registries.

- [California Privacy Protection Agency](https://cppa.ca.gov/data_broker_registry/)
- [Oregon Division of Financial Regulation](https://dfr.oregon.gov/business/licensing/data-broker-registry)
- [Texas Secretary of State](https://texas-sos.appianportalsgov.com/data-broker-registry)

It also includes reviewed international additions from `more_brokers.json`. The project checks California’s registry on an hourly schedule, refreshes Oregon and Texas from manually downloaded files, and combines duplicate listings.

The tool tries to fetch California’s live registry when you load brokers and can fall back to the bundled data.

You can add a broker to your own list without waiting for a repository update.

```sh
python fuck_data_brokers.py add "Some Broker" privacy@somebroker.example
```

For privacy and account controls at social networks, shops and other platforms, use `python fuck_data_brokers.py apps`. Platform requests are prepared when you target one by name.

## Contributing

- **Report a missing broker** with its name, a privacy contact or page, and a source showing that it sells or shares personal information. [Open a broker report](https://github.com/gary23w/f-ck_data_brokers/issues/new?template=report-a-broker.yml).
- **Suggest a missing registry** by opening an issue with a link to the official list.
- **Add a jurisdiction** by updating the setup options, letter template, response timing, complaint route and regional mapping. Link to the official law and complaint guidance and include a test.

Run the test suite with `python -m unittest`.

## License and policy

The software is released under the [MIT License](LICENSE). The [project policy](policy.md) covers use, privacy and the source material in the broker lists.

[![f-ck_data_brokers MCP server](https://glama.ai/mcp/servers/gary23w/f-ck_data_brokers/badges/score.svg)](https://glama.ai/mcp/servers/gary23w/f-ck_data_brokers)
