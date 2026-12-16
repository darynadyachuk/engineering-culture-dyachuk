# Журнал code review (ЛР3)

## Огляд 1 — Пагінація списку записів

- **Посилання на PR:** https://github.com/LyahovchukSergiy/engineering-culture-2026-template/pull/3
- **Автор:** LyahovchukSergiy (запасний PR шаблону курсу, оскільки у призначених сусідів за списком ще немає відкритих PR)
- **Дата рев'ю:** 2026-12-13
- **Ключові зауваження:**
  - `blocker:` неправильна межа зрізу `items[offset:limit]` у `src/app/main.py` — при `offset > 0` повертається неповна або порожня сторінка; потрібно `items[offset : offset + limit]`.
  - `suggestion:` відсутня валідація query-параметрів `limit` і `offset` через `FastAPI.Query(ge=...)`, через що від'ємні значення не відхиляються зі статусом `422`.
  - `nit:` відлагоджувальний виклик `print(...)` у `list_items` варто прибрати або замінити на структуроване логування через `logging`.

## Огляд 2 — Часткове оновлення запису

- **Посилання на PR:** https://github.com/LyahovchukSergiy/engineering-culture-2026-template/pull/4
- **Автор:** LyahovchukSergiy (запасний PR шаблону курсу, оскільки у призначених сусідів за списком ще немає відкритих PR)
- **Дата рев'ю:** 2026-12-13
- **Ключові зауваження:**
  - `blocker:` ендпойнт `PATCH /items/{item_id}` не повертає `404 Not Found` для неіснуючого `item_id` і напряму мутує приватний словник `storage._items[item_id]`.
  - `suggestion:` значення за замовчуванням `created=datetime.now(UTC)` у `build_item` обчислюється один раз під час імпорту модуля, а для `PATCH` варто використовувати окрему схему `ItemUpdate` зі збереженням оригінального `created_at`.
  - `nit:` відлагоджувальні виклики `print(...)` в обробнику `update_item` варто прибрати або замінити на логер.
