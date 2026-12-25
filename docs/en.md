![Resume · Website & business card](banner.png)

[Русский](../README.md) · **English**

**[Current résumé at schmdtt.ru](https://schmdtt.ru/)**

This repository holds an early student project that pairs a résumé website with a business card. Details on the original page may be outdated. The current website is maintained separately.

## Website and card

Open [index.html](../index.html) locally to view the page or [visitka.html](../visitka.html) to print the card. The site runs in a browser without a build step.

The [print layout](../assets/business-card.png) measures 90 × 50 mm at 300 dpi. Its QR code points to the original GitHub Pages site.

## Rebuild the artwork

Set `URL` in [make_card.py](../make_card.py). The script expects Segoe UI in the Windows Fonts directory. Run these commands from the repository root in a Python virtual environment.

```bash
python -m pip install segno Pillow
python make_card.py
```

The script overwrites `assets/business-card.png`. Scan the QR code to verify the destination before printing.
