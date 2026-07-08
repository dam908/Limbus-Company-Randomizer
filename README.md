# Limbus Company — Identity Randomizer

A slot-machine style randomizer for identities from the game **Limbus Company** by Project Moon.
Spin to get three random Identities from three different Sinners.

---

## Table of Contents

- [English](#english)
- [Русский](#русский)

---

## English

### Features

- Slot-machine animation with 3 simultaneous reels
- Displays character name and Identity name for each result
- Portrait card art loaded directly from the Limbus Company wiki
- Exclusion system — remove any specific Identity from the pool
- Settings saved automatically in the browser (`localStorage`)
- Runs fully offline after launching (images require internet)

### Requirements

- **Python 3.6+** (standard library only — no `pip install` needed)
- Internet connection (card images are served from `limbuscompany.wiki.gg`)

### Quick Start

```bash
python app.py
```

The launcher starts a local server bound to `localhost` only and opens
`index.html` in your default browser automatically.

### Usage

| Action | Description |
|---|---|
| **SPIN** | Spin all three reels — each reel stops one by one |
| **⚙ Exclusion Settings** | Open the panel to uncheck any Identity you don't own |
| Close the panel | Settings are saved automatically |

### File Structure

```
RandomizerLimbusCompany/
├── index.html        # Main application (HTML / CSS / JavaScript)
├── app.py            # Python launcher (local HTTP server)
├── ID/               # Identity image URL data for all 12 Sinners
│   ├── Yi sang.txt
│   ├── Faust.txt
│   └── ...
└── FrameLimbus/
    └── frame.txt     # Frame image reference
```

### Security Notes

- The server listens on `localhost:5050` only — not accessible from the LAN
- No data is sent anywhere; all logic runs in the browser
- No API keys, credentials, or sensitive data in the project
- Card images are loaded from the public Limbus Company wiki

### Credits

- **Game:** Limbus Company by [Project Moon](https://projectmoon.studio)
- **Identity images & frame:** [limbuscompany.wiki.gg](https://limbuscompany.wiki.gg)

---

## Русский

### Возможности

- Анимация слот-машины с тремя барабанами
- Показывает имя персонажа и название Identity для каждого результата
- Портретные карточки загружаются напрямую с вики Limbus Company
- Система исключений — убери любую Identity из пула
- Настройки сохраняются автоматически в браузере (`localStorage`)

### Требования

- **Python 3.6+** (только стандартная библиотека — `pip install` не нужен)
- Интернет-соединение (карточки загружаются с `limbuscompany.wiki.gg`)

### Быстрый старт

```bash
python app.py
```

Лаунчер запускает локальный сервер только на `localhost` и автоматически
открывает `index.html` в браузере по умолчанию.

### Использование

| Действие | Описание |
|---|---|
| **SPIN** | Запустить все три барабана — каждый останавливается по очереди |
| **⚙ Настройки исключений** | Открыть панель, снять галочку с любой ненужной Identity |
| Закрыть панель | Настройки сохраняются автоматически |

### Структура файлов

```
RandomizerLimbusCompany/
├── index.html        # Основное приложение (HTML / CSS / JavaScript)
├── app.py            # Python-лаунчер (локальный HTTP-сервер)
├── ID/               # Данные URL изображений для всех 12 Грешников
│   ├── Yi sang.txt
│   ├── Faust.txt
│   └── ...
└── FrameLimbus/
    └── frame.txt     # Ссылка на изображение рамки
```

### Безопасность

- Сервер слушает только `localhost:5050` — недоступен из локальной сети
- Никакие данные никуда не отправляются; вся логика работает в браузере
- В проекте нет API-ключей, паролей и чувствительных данных
- Изображения карточек загружаются с публичной вики Limbus Company

### Авторство

- **Игра:** Limbus Company от [Project Moon](https://projectmoon.studio)
- **Изображения и рамка:** [limbuscompany.wiki.gg](https://limbuscompany.wiki.gg)
