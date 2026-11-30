"""Meta da semana do modo infantil: X planetas de segunda a domingo. Bateu a meta, desbloqueia um prêmio
(definido pelo adulto: o admin, na tela Usuários, ou os pais, na área dos pais).

Preferências (ep_prefs):
  meta     — {"goal": 5, "prize": "🍦 Um sorvete no fim de semana"}      (configuração, por criança)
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


# --- Meta diária de desenhos: X por dia, acumulando o que faltar (o ideal é deixar sempre zerado) ---
DEFAULT_VIDEOS = 1


def video_cfg(email: str) -> dict:
    c = _load(email, "meta_videos", {})
    today = datetime.now(BRT).date().isoformat()
    if not c.get("since"):            # começa a contar a partir do primeiro dia em que a meta aparece
        c = {"per_day": int(c.get("per_day", DEFAULT_VIDEOS)), "since": today}
        db.set_pref(email, "meta_videos", json.dumps(c))
    return {"per_day": int(c.get("per_day", DEFAULT_VIDEOS)), "since": c["since"]}


def save_video_cfg(email: str, per_day: int) -> None:
    """Mudar a meta recomeça a conta a partir de hoje (zera o que estava acumulado)."""
    db.set_pref(email, "meta_videos", json.dumps({"per_day": int(per_day),
                                                   "since": datetime.now(BRT).date().isoformat()}))


def videos_pending(email: str) -> tuple[int, int, int]:
    """(faltando, feitos desde o começo, meta por dia). Faltando = dias × meta − feitos (nunca negativo)."""
    c = video_cfg(email)
    if c["per_day"] <= 0:
        return 0, 0, 0
    days = (datetime.now(BRT).date() - datetime.fromisoformat(c["since"]).date()).days + 1
    done = db.videos_done_since(email, c["since"])
    return max(0, days * c["per_day"] - done), done, c["per_day"]


# --- Meta diária de fala: X falas na conversa com o Bip por dia (zera todo dia) ---
def talk_cfg(email: str) -> int:
    try:
        return int(db.get_pref(email, "meta_falas") or 0)
    except ValueError:
        return 0


def save_talk_cfg(email: str, per_day: int) -> None:
    db.set_pref(email, "meta_falas", str(int(per_day)))


def talk_today(email: str) -> tuple[int, int]:
    """(falas de hoje, meta do dia)."""
    goal = talk_cfg(email)
    return (db.turns_today(email) if goal else 0), goal
