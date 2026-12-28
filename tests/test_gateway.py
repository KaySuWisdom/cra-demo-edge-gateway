import pytest
from gateway import normalize_endpoint, render_health_banner, build_telemetry_payload


def test_normalize_endpoint_valid():
    """驗證合法 HTTPS 閘道端點網址能正確標準化並補齊根路徑。"""
    assert normalize_endpoint("https://edge.internal.local") == "https://edge.internal.local/"
    assert normalize_endpoint("http://10.0.0.5:8080/api") == "http://10.0.0.5:8080/api"


def test_normalize_endpoint_rejects_oversized_host():
    """驗證超過 253 字元之主機名稱會被預先阻擋（緩解 IDNA 資源耗盡風險）。"""
    long_host = "a" * 260 + ".example.com"
    with pytest.raises(ValueError, match="253"):
        normalize_endpoint(f"https://{long_host}/v1")


def test_render_health_banner():
    """驗證 Edge Gateway 健康狀態標語渲染結果符合格式規範。"""
    assert render_health_banner("edge-gw", "ok") == "[edge-gw] status=OK"


def test_build_telemetry_payload_threshold():
    """驗證設備溫度達 85 度以上時正確觸發告警旗標。"""
    normal = build_telemetry_payload("ECU-01", 42.345)
    hot = build_telemetry_payload("ECU-01", 86.1)
    assert normal == {"device_id": "ECU-01", "temperature_c": 42.34, "alert": False}
    assert hot["alert"] is True
