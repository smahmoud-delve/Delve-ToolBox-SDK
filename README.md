# Delve Toolbox Python SDK

Python client for the Delve Toolbox API (ECG, gait, activity, signal processing, glucose).

## Installation

### From local source

```bash
pip install .
```

### From PyPI (after publishing)

```bash
pip install delve-toolbox-sdk
```

## Quick Start

```python
from delve_toolbox_sdk import DelveToolboxClient

client = DelveToolboxClient(
    base_url="http://localhost:8000",
    api_key="YOUR_API_KEY",
)

health = client.health()
print(health)

result = client.ecg.r_peaks_detector(
    {
        "data": [0.1, 0.2, 0.15, 0.3, 0.25],
        "fs": 250.0,
        "lowcut": 0.05,
        "highcut": 150.0,
        "order": 4,
    }
)
print(result)

client.close()
```

## Endpoint Groups

The SDK exposes endpoint groups:

- `client.ecg`
- `client.gait`
- `client.activity`
- `client.signal`
- `client.glucose`

Each operation is a method on the group and accepts one `dict` payload.

Example:

```python
client.signal.psd({"data": [0.1, -0.2, 0.4], "fs": 100.0})
client.glucose.time_in_range({"data": [90, 120, 180], "lower": 70, "upper": 180})
```

You can inspect available operation names:

```python
print(client.ecg.available_operations().keys())
print(client.signal.available_operations().keys())
```

## Error Handling

```python
from delve_toolbox_sdk import DelveToolboxAPIError, DelveToolboxConnectionError

try:
    client.health()
except DelveToolboxAPIError as exc:
    print(exc.status_code, exc.detail)
except DelveToolboxConnectionError as exc:
    print(exc)
```

## Context Manager

```python
from delve_toolbox_sdk import DelveToolboxClient

with DelveToolboxClient(base_url="http://localhost:8000", api_key="YOUR_API_KEY") as client:
    print(client.health())
```

## Notes

- Authentication uses the `x-api-key` header.
- Payload schemas match the API models in the main project documentation.
- For full endpoint behavior and request bodies, see `../API_DOCUMENTATION.md`.
