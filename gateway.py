from urllib.parse import urlparse
from jinja2 import Template


def normalize_endpoint(url: str) -> str:
    """Normalize and validate an upstream gateway endpoint URL."""
    parsed = urlparse(url.strip())
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid endpoint URL: {url}")
    if len(parsed.hostname or "") > 253:
        raise ValueError("Hostname exceeds RFC 253-character limit")
    return f"{parsed.scheme}://{parsed.netloc}{parsed.path or '/'}"


def render_health_banner(service_name: str, status: str = "OK") -> str:
    """Render a simple gateway status banner."""
    tpl = Template("[{{ name }}] status={{ state }}")
    return tpl.render(name=service_name.strip(), state=status.strip().upper())


def build_telemetry_payload(device_id: str, temp_c: float) -> dict:
    """Build a structured telemetry payload for edge forwarding."""
    if not device_id or not device_id.strip():
        raise ValueError("device_id must not be empty")
    return {
        "device_id": device_id.strip(),
        "temperature_c": round(float(temp_c), 2),
        "alert": float(temp_c) >= 85.0,
    }
