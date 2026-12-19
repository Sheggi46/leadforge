<p align="center"><img src="cover.png" width="480" alt="LeadForge"></p>

Собирает заявки в Telegram. Владелец видит детали и меняет статус сделки.

<p align="center"><a href="README.md">English</a> · <a href="https://github.com/Sheggi46">Все проекты</a></p>

![Две заявки поступают в очередь. Владелец меняет статус первой и проверяет список.](media/demo.gif)

Анимация иллюстрирует локальный пример. Открой `media/replay.html` в браузере для пошагового просмотра. Две заявки поступают в очередь. Владелец меняет статус первой и проверяет список.

## Быстрый запуск

Нужен Python 3.11 или новее. Выполни команды из корня проекта в отдельном окружении.

```sh
python -m pip install -r requirements.txt
python leadforge.py --demo
```

## Скриншоты

<a href="media/terminal.png"><img width="49%" src="media/terminal.png" alt="Local command output"></a>
<a href="media/result.png"><img width="49%" src="media/result.png" alt="Final replay step"></a>

## Как пользоваться

Укажи `BOT_TOKEN` и числовой `OWNER_ID`, запусти `python leadforge.py` и открой чат владельца. Посетитель отправляет `/apply` с описанием и контактом. Команды `/list`, `/show 1` и `/set 1 won` доступны владельцу. Для проверки используй вымышленные заявки.

## Тесты

Запусти `python -m unittest -v` из корня проекта. Для тестов не нужны токены.
