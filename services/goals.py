"""Meta da semana do modo infantil: X planetas de segunda a domingo. Bateu a meta, desbloqueia um prêmio
(definido pelo adulto: o admin, na tela Usuários, ou os pais, na área dos pais).

Preferências (ep_prefs):
  meta     — {"goal": 5, "prize": "🍦 Um sorvete com o tio Tony"}      (configuração, por criança)
  premios  — [{"week": "2026-W48", "prize": "...", "at": "...", "delivered": false}, ...]   (histórico)
"""
import json
from datetime import datetime, timedelta, timezone

from services import db

BRT = timezone(timedelta(hours=-3))
DEFAULT_GOAL = 5
DEFAULT_PRIZE = "🎁 Um prêmio surpresa!"


def week_tag() -> str:
    y, w, _ = datetime.now(BRT).isocalendar()
    return f"{y}-W{w:02d}"


def _load(email: str, key: str, default):
    try:
        v = json.loads(db.get_pref(email, key) or "null")
    except Exception:
        v = None
    return default if v is None else v


def cfg(email: str) -> dict:
    c = _load(email, "meta", {})
    goal = int(c.get("goal") or DEFAULT_GOAL)
    return {"goal": max(1, goal), "prize": (c.get("prize") or "").strip() or DEFAULT_PRIZE,
            "on": c.get("on", True)}


def save_cfg(email: str, goal: int, prize: str, on: bool = True) -> None:
    db.set_pref(email, "meta", json.dumps({"goal": int(goal), "prize": prize.strip(), "on": bool(on)}))


def history(email: str) -> list[dict]:
    h = _load(email, "premios", [])
    return h if isinstance(h, list) else []


def progress(email: str, level: str) -> tuple[int, int]:
    """(planetas da semana, meta)."""
    return len(db.kid_week_nums(email, level)), cfg(email)["goal"]


def this_week(email: str) -> dict | None:
    return next((p for p in history(email) if p.get("week") == week_tag()), None)


def check_unlock(email: str, level: str) -> dict | None:
    """Se a meta da semana foi batida agora, registra o prêmio e devolve ele (uma vez por semana)."""
    c = cfg(email)
    if not c["on"] or this_week(email):
        return None
    done, goal = progress(email, level)
    if done < goal:
        return None
    prize = {"week": week_tag(), "prize": c["prize"], "goal": goal,
             "at": datetime.now(BRT).strftime("%d/%m %H:%M"), "delivered": False}
    db.set_pref(email, "premios", json.dumps([prize] + history(email)[:51]))
    return prize


def mark_delivered(email: str, week: str, value: bool = True) -> None:
    h = history(email)
    for p in h:
        if p.get("week") == week:
            p["delivered"] = value
    db.set_pref(email, "premios", json.dumps(h))
