# ЛР4. Оформлення видачі примірника

Одна Activity-діаграма для процесу UC-05 з попередніх лабораторних робіт. Вихідний код зберігається у `process.puml`, а SVG і PNG є двома форматами перегляду однієї діаграми.

## Вміст

- [Діаграма процесу](process.puml)
- [SVG](render/process.svg)
- [Специфікація](spec.md)
- [DEFENSE](DEFENSE.md)
- [Аудит](ai/audit.md)

## Побудова рендеру

SVG і PNG згенеровано з актуального `process.puml` офіційним PlantUML у GitHub Actions. При зміні вихідного файлу автоматичний процес перевіряє синтаксис, оновлює обидва формати та зберігає результат у репозиторії. За потреби рендер можна відтворити локально за допомогою Java та PlantUML:

```bash
java -jar plantuml.jar -charset UTF-8 -tsvg -o render process.puml
```

Перевірка структури без додаткових Python-бібліотек:

```bash
python ai/check.py
```

Вимоги до моделі взято з [ЛР2](https://github.com/Alex9011/Lab2-KPI2) та звірено зі [Sequence-діаграмами ЛР3](https://github.com/Alex9011/KPI2-Lab3).
