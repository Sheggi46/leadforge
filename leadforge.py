"""Telegram intake and a small SQLite sales pipeline."""
import os
import sqlite3
import sys

STAGES = ("new", "contacted", "won", "lost")


class Pipeline:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("""CREATE TABLE IF NOT EXISTS leads(
            id INTEGER PRIMARY KEY AUTOINCREMENT, sender INTEGER, request TEXT,
            stage TEXT DEFAULT 'new', created TEXT DEFAULT CURRENT_TIMESTAMP)""")

    def handle(self, sender, text, owner):
        cmd, _, body = text.strip().partition(" ")
        if cmd == "/apply" and 0 < len(body.strip()) <= 500:
            with self.db:
                row = self.db.execute("INSERT INTO leads(sender,request) VALUES(?,?)",
                                      (sender, body.strip()))
            return f"Request #{row.lastrowid} received."
        if sender != owner:
            return "Use /apply followed by your request and contact. Your message and ID will be stored."
        if cmd == "/list":
            rows = self.db.execute("SELECT id,stage,request FROM leads ORDER BY id DESC LIMIT 20")
            return "\n".join(f"#{i} [{stage}] {note[:100]}" for i, stage, note in rows) or "No leads."
        if cmd == "/show" and body.isdecimal():
            row = self.db.execute("SELECT * FROM leads WHERE id=?", (body,)).fetchone()
            return f"#{row[0]} [{row[3]}] {row[4]} UTC\n{row[2]}" if row else "Unknown lead."
        if cmd == "/set":
            key, _, stage = body.partition(" ")
            if key.isdecimal() and stage in STAGES:
                with self.db:
                    edit = self.db.execute("UPDATE leads SET stage=? WHERE id=?", (stage, key))
                return f"#{key} → {stage}" if edit.rowcount else "Unknown lead."
        return "/list · /show 1 · /set 1 contacted · stages: " + ", ".join(STAGES)


def main():
    from telegram.ext import Application, MessageHandler, filters
    owner = int(os.environ["OWNER_ID"])
    pipeline = Pipeline("pipeline.db")

    async def dispatch(update, context):
        message = update.message
        if message:
            reply = pipeline.handle(message.from_user.id, message.text, owner)
            await message.reply_text(reply)
            if reply.startswith("Request #") and message.from_user.id != owner:
                await context.bot.send_message(owner, reply + " Check /list.")

    app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & filters.TEXT, dispatch))
    app.run_polling(allowed_updates=["message"])


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo = Pipeline(":memory:")
        for user, command in [(2, "/apply Landing page for a florist"), (3, "/apply Store rebuild"),
                              (1, "/set 1 contacted"), (1, "/list")]:
            print(demo.handle(user, command, 1))
    else:
        main()
