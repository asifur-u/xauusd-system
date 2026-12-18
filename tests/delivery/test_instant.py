"""Named instant events. Whitelist. Dedupe. No secrets. No order."""

from xauusd.delivery.instant import DATA_UNAVAILABLE, NO_TRADE, format_instant, send_instant

_CHAT = 42
_ALLOW = frozenset({_CHAT})
_TOKEN = "t"  # noqa: S105


def test_unknown_event_is_data_unavailable() -> None:
    assert format_instant("NOT_A_TRIGGER", {}) == DATA_UNAVAILABLE
    posted: list[str] = []
    assert (
        send_instant(
            event="NOT_A_TRIGGER",
            fields={},
            signal_id="s1",
            chat_id=_CHAT,
            whitelist=_ALLOW,
            token=_TOKEN,
            send=posted.append,
        )
        is False
    )
    assert posted == []


def test_named_event_sends_once_to_whitelist() -> None:
    posted: list[str] = []
    kwargs = {
        "event": "CPI",
        "fields": {"decision": NO_TRADE, "note": "print landed"},
        "signal_id": "s2",
        "chat_id": _CHAT,
        "whitelist": _ALLOW,
        "token": _TOKEN,
        "send": posted.append,
    }
    assert send_instant(**kwargs) is True
    assert send_instant(**kwargs) is False
    assert len(posted) == 1
    text = posted[0]
    assert "CPI" in text
    assert NO_TRADE in text
    assert "api_key" not in text.lower()
    assert "api_key" not in text.lower()
    assert "order_send" not in text
    assert "Place order" not in text


def test_outside_whitelist_or_blank_token_does_not_send() -> None:
    posted: list[str] = []
    assert (
        send_instant(
            event="NFP",
            fields={"decision": NO_TRADE},
            signal_id="s3",
            chat_id=99,
            whitelist=_ALLOW,
            token=_TOKEN,
            send=posted.append,
        )
        is False
    )
    assert (
        send_instant(
            event="NFP",
            fields={"decision": NO_TRADE},
            signal_id="s4",
            chat_id=_CHAT,
            whitelist=_ALLOW,
            token=None,
            send=posted.append,
        )
        is False
    )
    assert posted == []
