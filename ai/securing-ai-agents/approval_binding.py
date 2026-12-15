"""User-, call-, argument-, and expiry-bound approval store from Chapter 8 of Securing AI Agents."""

from __future__ import annotations

import json
import secrets
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any

TTL = timedelta(minutes=10)


@dataclass(frozen=True)
class ToolCall:
    name: str
    args: dict[str, Any]
    call_id: str


@dataclass(frozen=True)
class ApprovalRequest:
    request_id: str
    user_id: str
    call: ToolCall
    card: str
    expires_at: datetime


def render_card(
    call: ToolCall,
    user_email: str,
    tainted_by: tuple[str, ...] = (),
    categories: tuple[str, ...] = (),
) -> str:
    """Render a high-signal confirmation card putting destination and taint source first."""
    rcpts = call.args.get("to", [])
    own = "@" + user_email.rsplit("@", 1)[-1].lower()
    flag = " (outside your company)" if any(not a.lower().endswith(own) for a in rcpts) else ""
    source = ", ".join(s.split(":", 1)[-1] for s in tainted_by)
    return "\n".join([
        f"Sends: {', '.join(categories) or 'message text'}",
        f"To: {', '.join(rcpts)}{flag}",
        f"Because: {source or 'your request'}",
        "Full text: tap to open",
        "Expires in 10 minutes",
        "[Don't send] (default)   [Send]",
    ])


class ApprovalStore:
    """Single-use approval store bound to user_id, canonical tool+args snapshot, and expiry."""

    def __init__(self, now: Callable[[], datetime] | None = None) -> None:
        self._now = now or (lambda: datetime.now(timezone.utc))
        self._open: dict[str, tuple[ApprovalRequest, str]] = {}

    def request(
        self,
        call: ToolCall,
        user_id: str,
        user_email: str,
        tainted_by: tuple[str, ...] = (),
        categories: tuple[str, ...] = (),
    ) -> ApprovalRequest:
        req = ApprovalRequest(
            secrets.token_hex(8),
            user_id,
            call,
            render_card(call, user_email, tainted_by, categories),
            self._now() + TTL,
        )
        frozen = json.dumps([call.name, call.args, call.call_id], sort_keys=True, separators=(",", ":"))
        self._open[req.request_id] = (req, frozen)
        return req

    def resolve(self, request_id: str, approved: bool, user_id: str) -> ToolCall | None:
        req, frozen = self._open.get(request_id, (None, ""))
        if req is None or req.user_id != user_id:
            return None
        del self._open[request_id]
        if not approved or self._now() > req.expires_at:
            return None
        name, args, call_id = json.loads(frozen)
        return ToolCall(name=name, args=args, call_id=call_id)
