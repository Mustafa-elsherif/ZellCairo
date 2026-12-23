# Data provenance

Transport for Cairo (TfC), [Cairo GTFS for Public Road-Transport](https://data.transportforcairo.com/data/cairo/gtfs-for-public-road-transport/), Bronze release. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Historical survey and published schedules, with no live vehicle or passenger feeds.

Adaptations in lab/ingest.py. Run python -m lab.ingest path/to/gtfs_gcr_bronze.zip against the verified archive. Count distinct routes and join each stop once per trip. Each frequency contributes the fraction of its trip-origin time interval overlapping a window divided by the headway in seconds. Missing frequencies contribute zero. Windows cover 06–10, 10–15 and 15–19. These are template weights, without calendar exceptions, arrival offsets or passenger estimates. Names use the Arabic field translation where available. Coordinates in decimal degrees are rounded to six places.

[Publisher links and extraction metadata](../data/sources.json). The MIT license covers original code only. Preserve upstream attribution and review applicable terms before redistribution or commercial reuse.
