# Bufferbloat Comparison Audit

Created and owned by Shoukhin.

Compare idle and loaded round-trip latency samples to quantify extra delay, packet loss and measurement coverage.

## Usage

Python 3.10+; standard library only.

Save this synthetic input as input.json:

```json
{
  "idle": [
    10,
    12,
    11,
    null,
    10
  ],
  "download": [
    25,
    28,
    30,
    21,
    27
  ],
  "upload": [
    18,
    20,
    19,
    null,
    22
  ],
  "minimum_successes": 4
}
```

```sh
python tool.py input.json
python -m unittest -v
```

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Idle, download-loaded and upload-loaded arrays of nonnegative RTT milliseconds or null for loss, plus minimum successful sample count. |
| Output | Per-phase sample count, losses, median, nearest-rank p95 and loaded-minus-idle delays with a sufficiency flag. |
| Limitations | Offline comparison of supplied observations, not active traffic generation or a standardized bufferbloat grade. Results depend on comparable probe targets, sampling intervals and test conditions. Negative excess latency is retained; missing phases are not treated as zero delay. |

Use synthetic or authorized inputs. Read actual source and examples before integrating. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Bufferbloat #Latency #NetworkPerformance #Speedtest #PacketLoss #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

## License
MIT. See LICENSE.
