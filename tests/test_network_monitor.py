from unittest.mock import Mock

from telert.monitoring.network import NetworkMonitor


def test_http_check_honors_zero_expected_status(monkeypatch):
    monitor = NetworkMonitor(
        url="https://example.com/health",
        check_type="http",
        expected_status=0,
    )
    response = Mock(status_code=200, text="ok", content=b"ok")
    monkeypatch.setattr(
        "telert.monitoring.network.requests.request",
        lambda **kwargs: response,
    )

    result = monitor._check_http()

    assert result["success"] is False
    assert result["error"] == "Expected status 0, got 200"
