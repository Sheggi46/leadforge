<p align="center"><img src="cover.png" width="480" alt="LeadForge"></p>

<p align="center"><strong>Turn Telegram requests into a sales pipeline. The owner can review each lead and update its stage.</strong></p>

<p align="center">Python 3.11+ · Telegram · SQLite</p>

<p align="center"><a href="#quick-start">Quick start</a> &nbsp; · &nbsp; <a href="#screenshots">Screenshots</a> &nbsp; · &nbsp; <a href="README.ru.md">Русский</a></p>

![Two visitors send requests. The owner marks the florist as contacted and reviews both leads.](media/demo.gif)

*Illustrated replay of local sample data.* Two visitors send requests. The owner marks the florist as contacted and reviews both leads.

## Quick start

Use Python 3.11 or later in a fresh virtual environment. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python leadforge.py --demo
```

## Screenshots

<a href="media/terminal.png"><img width="49%" src="media/terminal.png" alt="Local command output"></a>
<a href="media/result.png"><img width="49%" src="media/result.png" alt="Final replay step"></a>

The first image shows formatted output from a local run. The second shows the last step of the replay.

Open [media/replay.html](media/replay.html) locally to move through the example with the arrow keys. This walkthrough uses fixed data and makes no network requests.

## Connect Telegram

Set `BOT_TOKEN` and numeric `OWNER_ID` in the process environment. Run `python leadforge.py` and start the bot from the owner's private chat first. A visitor sends `/apply Website redesign · @example`. The owner gets an alert and can use `/list`, `/show 1` and `/set 1 contacted`.

Stages are `new`, `contacted`, `won` and `lost`. `/list` displays the 20 most recent entries.

Create a dedicated bot using [BotFather](https://t.me/BotFather). Keep tokens in process environment variables. The script does not read .env files.

### Limits

The bot stores Telegram IDs, requests and UTC timestamps in `pipeline.db`. Use fictional leads in trials. Notifications are best effort and the record stays in SQLite if delivery fails. No retention policy or spam moderation is configured.

## Tests

Run `python -m unittest -v` from the repository root. [View tests](test_app.py)

**Covered scenarios**
Owner commands, restricted guest access and invalid stages.

---

[All projects](https://github.com/Sheggi46) · [Source](leadforge.py) · [Report an issue](https://github.com/Sheggi46/leadforge/issues)
