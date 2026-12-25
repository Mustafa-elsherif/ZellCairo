# ظِلّ · ZellCairo

[افتح المنصة بالعربي](https://mustafa-elsherif.github.io/ZellCairo/) · [English dashboard](https://mustafa-elsherif.github.io/ZellCairo/?lang=en)

المنصة بتفتح بالعربي. تقدر تغيّر اللغة من غير ما تفقد السيناريو أو ترتيب الجدول أو بحثك. ابحث باسم المحطة أو المنطقة بأي من اللغتين. ملف CSV بيتنزّل بلغة العرض.

**[Locate suggested shade stops on the Greater Cairo network](https://mustafa-elsherif.github.io/ZellCairo/)** · Change a scenario, inspect the paired values and export the matching records.

Photo for context only · <a href="https://commons.wikimedia.org/wiki/File:Public_Bus,_Cairo_02.JPG">Faris knight</a> · <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a> · اقتصاص للعرض. The figures below use the documented data and scenario assumptions.

Budgeted shade coverage for Greater Cairo public transport stops using the Transport for Cairo GTFS feed.

**[Open the Arabic dashboard](https://mustafa-elsherif.github.io/ZellCairo/)** · [Methods](docs/METHOD.md) · [Data provenance](docs/DATA.md) · [Reproduction](docs/RUNBOOK.md) · [Releases](https://github.com/Mustafa-elsherif/ZellCairo/releases)

أنهي محطات تستفيد من مظلات جديدة؟ جرّب ميزانية للمظلات وقارن اختيار محطات متباعدة بترتيب المحطات حسب كثافة الخدمة. التغطية بتتحسب مرة واحدة لكل محطة.

![Arabic planning dashboard](docs/images/live.png)

## Default scenario

At 250 metres the first 20 sites cover 131 stops and 10.86% of the midday service proxy. Selecting the 20 highest individual weights covers 6.69%. These are schedule weights, not passenger counts.

الوزن تقدير لانطلاقات الرحلات المارة بالمحطة حسب وقت بداية الرحلة، أو عدد الخطوط. الدائرة تقريب هندسي ولا تثبت مسار المشي أو أعداد الركاب أو احتياج الظل.

## How it works

![How it works. Transit feed: Stops and trips of Greater Cairo. Weight: How many midday services pass a stop. Circles: Each shade covers stops within 250 metres. Budget: The next site is the one that adds the most. 60 scenarios: Radius, hours and number of sites.](docs/diagrams/how-it-works.webp)

![Twenty shades, placed two ways. Share of the midday service that is covered.](docs/diagrams/results.webp)

## Explore the evidence

- [Audit the source](notebooks/01-source.ipynb) and inspect [the data checks](results/audit.json).
- [Run the model comparison](notebooks/02-models.ipynb) and examine [full diagnostics](results/models.json).
- [Replay the decisions](notebooks/03-planning.ipynb) across [all 60 scenarios](results/scenarios.json). Change a control, share the URL or filter and download a CSV.
- [Read the optimizer](lab/design.py) and [its regression tests](tests/test_design.py).

## Quick start

    python -m http.server 8000 --bind 127.0.0.1 --directory web

Visit http://127.0.0.1:8000/. The interface runs on static files. The analysis uses Python, NumPy, pandas, SciPy and scikit-learn. [Rebuild everything](docs/RUNBOOK.md) to change the assumptions.

Independent research prototype by [Mustafa ElSherif](https://github.com/Mustafa-elsherif). No institutional endorsement. [MIT](LICENSE) for original software. See [data terms](docs/DATA.md) for source material.
