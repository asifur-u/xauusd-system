"""One cancel per signal id. Stage 1 NO TRADE skips. No order."""

from xauusd.delivery.cancel_alert import NO_TRADE, send_cancel

_CHAT = 7
_ALLOW = frozenset({_CHAT})
_TOKEN = "t"  # noqa: S105


def test_stage_one_no_trade_does_not_send() -> None:
    posted: list[str] = []
    assert (
        send_cancel(
            signal_id="sig-1",
            reason="price left the zone",
            live_decision=NO_TRADE,
            chat_id=_CHAT,
            whitelist=_ALLOW,
            token=_TOKEN,
            send=posted.append,
        )
        is False
    )
    assert posted == []


def test_one_cancel_per_signal_id() -> None:
    posted: list[str] = []
    kwargs = {
        "signal_id": "sig-2",
        "reason": "H1 close beyond invalidation",
        "live_decision": "SETUP",
        "chat_id": _CHAT,
        "whitelist": _ALLOW,
        "token": _TOKEN,
        "send": posted.append,
    }
    assert send_cancel(**kwargs) is True
    assert send_cancel(**kwargs) is False
    assert len(posted) == 1
    text = posted[0]
    assert "CANCELLED" in text
    assert "sig-2" in text
    assert "order_send" not in text
    assert "api_key" not in text.lower()


def test_outside_whitelist_does_not_send() -> None:
    posted: list[str] = []
    assert (
        send_cancel(
            signal_id="sig-3",
            reason="left zone",
            live_decision="SETUP",
            chat_id=1,
            whitelist=_ALLOW,
            token=_TOKEN,
            send=posted.append,
        )
        is False
    )
    assert posted == []
