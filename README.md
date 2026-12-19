![LeadForge](cover.png)

# LeadForge

Turn Telegram requests into a sales pipeline. The owner can review each lead and update its stage.

**Telegram · SQLite**

[Русский](#ru) · [All projects](https://github.com/Sheggi46)

## Offline demo

Use Python 3.11+ in a fresh virtual environment. From this directory run

```sh
python -m pip install -r requirements.txt
python leadforge.py --demo
```

Sample run with fictional data

```text
Request #1 received.
Request #2 received.
#1 → contacted
#2 [new] Store rebuild
#1 [contacted] Landing page for a florist
```

## Try it yourself

Set `BOT_TOKEN` and numeric `OWNER_ID` in the process environment. Run `python leadforge.py` and start the bot from the owner's private chat first. A visitor sends `/apply Website redesign · @example`. The owner gets an alert and can use `/list`, `/show 1` and `/set 1 contacted`.

Stages are `new`, `contacted`, `won` and `lost`. `/list` displays the 20 most recent entries.

Create a dedicated bot using [BotFather](https://t.me/BotFather). Keep tokens in process environment variables. The script does not read .env files.

## Scope

The bot stores Telegram IDs, requests and UTC timestamps in `pipeline.db`. Use fictional leads in trials. Notifications are best effort and the record stays in SQLite if delivery fails. No retention policy or spam moderation is configured.

## Tests

Run `python -m unittest -v` locally. The tests use no live credentials.

<a id="ru"></a>

## По-русски

Собирает заявки в Telegram. Владелец видит детали и меняет статус сделки.

Укажи `BOT_TOKEN` и числовой `OWNER_ID`, запусти `python leadforge.py` и открой чат владельца. Посетитель отправляет `/apply` с описанием и контактом. Команды `/list`, `/show 1` и `/set 1 won` доступны владельцу. Для проверки используй вымышленные заявки.

Для демо установи зависимости из `requirements.txt` и выполни `python leadforge.py --demo`. Ключи и токены для примера не нужны.
