![Resume · Website & business card](docs/banner.png)

**Русский** · [English](docs/en.md)

**[Актуальное резюме на schmdtt.ru](https://schmdtt.ru/)**

Здесь хранится ранняя учебная версия сайта и визитки. Сведения на старой странице могут быть неактуальны. Исходники нынешнего сайта находятся в отдельном проекте.

## Сайт и визитка

Откройте [index.html](./index.html) локально для просмотра страницы или [visitka.html](./visitka.html) для печати визитки. Для сайта достаточно браузера.

[Макет визитки](./assets/business-card.png) рассчитан на печать 90 × 50 мм при 300 dpi. Встроенный QR-код ведёт на старую страницу GitHub Pages.

## Пересборка макета

В [make_card.py](./make_card.py) измените `URL` на нужный адрес. Скрипт ищет Segoe UI в папке шрифтов Windows. Запустите из корня проекта в отдельном окружении Python.

```bash
python -m pip install segno Pillow
python make_card.py
```

Скрипт перезапишет `assets/business-card.png`. Перед печатью проверьте, куда ведёт QR-код.
