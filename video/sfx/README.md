# Библиотека звуков

- `mixkit/<категория>/<id>-<название>.mp3`: SFX с mixkit.co (Mixkit Free License: можно в Reels, без указания автора). Список в `mixkit/index.csv`.
- `music/`: отобранные фоновые треки Mixkit (Mixkit Stock Music Free License).
- Докачать: `python3 video/sfx/fetch_mixkit.py sfx <категория...>`, музыку: `LIMIT=12 python3 video/sfx/fetch_mixkit.py music tag/<тег> mood/<настроение>`.
- Премиум-паки от пользователя класть в `video/sfx/premium/<пак>/`.
