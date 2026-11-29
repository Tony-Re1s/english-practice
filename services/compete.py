"""Corrida Espacial: placar da semana entre todo mundo que usa o app + recordes do Desafio Relâmpago.

Pontos da semana (de segunda a domingo):
  ⭐ cada estrela de exercício/missão = 10 pts · 💬 cada fala na conversa = 2 pts · 🎬 cada vídeo respondido = 15 pts
"""
import json
import zlib
from datetime import datetime, timedelta, timezone

from services import db, galaxy

BRT = timezone(timedelta(hours=-3))
PTS_STAR, PTS_TURN, PTS_VIDEO = 10, 2, 15
# Corrida justa: cada um tem a sua linha de chegada da semana. Criança chega com ~15 estrelas;
# adulto precisa do dobro (ex.: 15 estrelas + 75 falas). Quem chega mais perto da própria meta lidera.
GOAL_KID, GOAL_ADULT = 150, 300


def week_tag() -> str:
    y, w, _ = datetime.now(BRT).isocalendar()
    return f"{y}-W{w:02d}"


def profile(email: str, astros: dict) -> tuple[str, str]:
    """(nome, avatar) de cada pessoa: o astronauta dela, se tiver; senão o começo do e-mail."""
    raw = astros.get(email) or ""
    parts = raw.split("|")
    name = parts[0].strip() if parts and parts[0].strip() else email.split("@")[0].split(".")[0].capitalize()
    avatar = parts[2] if len(parts) > 2 and parts[2] else "🧑‍🚀"
    return name, avatar


# --- Parceiro de corrida (adulto que corre no Infantil junto com uma criança, sempre um pouco atrás) ---
def pacers() -> dict:
    """{adulto: {crianças}}, guardado em __app__/ritmo."""
    try:
        raw = json.loads(db.get_pref("__app__", "ritmo") or "{}")
    except Exception:
        raw = {}
    return {k: set(v) for k, v in raw.items() if v}


def set_pacer(adult: str, kid: str, on: bool) -> None:
    p = pacers()
    kids = p.get(adult, set())
    kids = (kids | {kid}) if on else (kids - {kid})
    p[adult] = kids
    db.set_pref("__app__", "ritmo", json.dumps({k: sorted(v) for k, v in p.items() if v}))
    if on:   # já ficam amigos na Corrida, sem convite
        db.friend_request(adult, kid)
        db.friend_answer(adult, kid, True)


def _overtake(adult: str, kind: str, lead: int) -> tuple[bool, int | None]:
    """Uma vez por dia o parceiro passa na frente (num horário que muda a cada dia, entre 9h e 19h) e fica lá
    até a criança fazer mais pontos; aí ela passa de novo. Guarda em __app__/ritmo_dia."""
    now = datetime.now(BRT)
    day = now.date().isoformat()
    try:
        allst = json.loads(db.get_pref("__app__", "ritmo_dia") or "{}")
    except Exception:
        allst = {}
    d = allst.get(adult) or {}
    if d.get("date") != day:
        d = {"date": day}
    if kind not in d:
        if lead <= 0 or now.hour < 9 + zlib.crc32(day.encode()) % 11:
            return False, None
        d[kind] = lead                        # a ultrapassagem de hoje começa agora
        allst[adult] = d
        db.set_pref("__app__", "ritmo_dia", json.dumps(allst))
        return True, lead
    return d[kind] > 0, d[kind]               # quem decide se ainda está na frente é quem chama


def force_overtake(adult: str) -> dict:
    """Botão "Passar": o parceiro passa na frente agora (Corrida e, se a criança tiver recorde, Desafio).
    Pode tocar quantas vezes quiser; tocou no dia, a ultrapassagem automática daquele dia não acontece."""
    kset = pacers().get(adult, set())
    if not kset:
        return {}
    race = {r["email"]: r["points"] for r in board(only=kset | {adult})}
    chal = {r["email"]: r["score"] for r in challenge_board(only=kset | {adult})}
    leads = {"corrida": min(race.get(k, 0) for k in kset),
             "desafio": min((chal[k] for k in kset if k in chal), default=0)}
    day = datetime.now(BRT).date().isoformat()
    try:
        allst = json.loads(db.get_pref("__app__", "ritmo_dia") or "{}")
    except Exception:
        allst = {}
    d = allst.get(adult) or {}
    if d.get("date") != day:
        d = {"date": day}
    for kind, lead in leads.items():
        if lead > 0:
            d[kind] = lead
        else:
            d.setdefault(kind, 0)      # nada para passar ainda; mas o automático de hoje não dispara mais
    d["manual"] = True
    allst[adult] = d
    db.set_pref("__app__", "ritmo_dia", json.dumps(allst))
    return leads


def ahead_by(lead: int, kind: str) -> int:
    """Quanto o parceiro fica na frente: pouquinho, para dar vontade de passar."""
    if kind == "desafio":
        return 2 + zlib.crc32(datetime.now(BRT).date().isoformat().encode()) % 4      # 2 a 5 pontos
    return min(12, max(3, round(lead * 0.03)))


def paced(real: int, lead: int) -> int:
    """Pontos mostrados do parceiro: pertinho da criança (não fica muito para trás), mas nunca na frente."""
    if lead <= 0:
        return 0
    gap = max(6, round(lead * 0.08))
    return max(0, min(max(real, int(lead * 0.75)), lead - gap))


def board(only: set | None = None) -> list[dict]:
    """Placar da semana, do 1º ao último. only = só estas pessoas (eu + amigos)."""
    act = db.week_activity()
    pace = pacers()
    pts: dict[str, dict] = {}
    for e in act["exercises"]:
        if e["user_email"] in pace and e["level"] != "crianca":
            continue   # o parceiro corre só com o perfil infantil
        p = pts.setdefault(e["user_email"], {"stars": 0, "turns": 0, "videos": 0})
        p["stars"] += galaxy.stars_for(e["score"] or 0, e["total"] or 0)
    for u, n in act["turns"].items():
        if u not in pace:
            pts.setdefault(u, {"stars": 0, "turns": 0, "videos": 0})["turns"] = int(n)
    for u, n in act["videos"].items():
        if u not in pace:
            pts.setdefault(u, {"stars": 0, "turns": 0, "videos": 0})["videos"] = int(n)
    astros = db.pref_all("astronauta")
    # criança = cadastrada com nível Infantil; sem cadastro, quem só fez missões infantis e não conversou como adulto
    kids = {u["email"] for u in db.list_users() if u.get("level") == "crianca"}
    adult_like = {e["user_email"] for e in act["exercises"] if e["level"] != "crianca"}
    kids |= {e["user_email"] for e in act["exercises"] if e["level"] == "crianca"} - adult_like
    kids |= set(pace)
    for u in kids:
        pts.setdefault(u, {"stars": 0, "turns": 0, "videos": 0})

    def total(p: dict) -> int:
        return p["stars"] * PTS_STAR + p["turns"] * PTS_TURN + p["videos"] * PTS_VIDEO

    shown = {u: total(p) for u, p in pts.items()}
    for adult, kset in pace.items():   # o parceiro fica sempre um pouco atrás da criança que vai pior
        leads = [shown[k] for k in kset if k in pts]
        if leads:
            lead = min(leads)
            on, base = _overtake(adult, "corrida", lead)
            v = paced(shown[adult], lead)
            if on:   # ultrapassagem do dia: fica parado um pouco à frente até a criança passar dele
                base = min(base, lead)   # segurança: nunca dispara para longe
                target = base + ahead_by(base, "corrida")
                v = max(v, target if lead < target else min(target, lead - 1))
            shown[adult] = v
    if only is not None:
        for u in only:
            pts.setdefault(u, {"stars": 0, "turns": 0, "videos": 0})
            shown.setdefault(u, 0)
        pts = {u: p for u, p in pts.items() if u in only}
    out = []
    for u, p in pts.items():
        name, avatar = profile(u, astros)
        goal = GOAL_KID if u in kids else GOAL_ADULT
        pts_u = shown.get(u, 0)
        pct = min(100, round(100 * pts_u / goal))
        out.append({"email": u, "name": name, "avatar": avatar, "points": pts_u, "goal": goal, "pct": pct,
                    "kid": u in kids, "pacer": u in pace, **p})
    return sorted(out, key=lambda r: (-r["pct"], -r["points"], r["pacer"]))


def load_best(email: str) -> dict:
    try:
        d = json.loads(db.get_pref(email, "desafio") or "{}")
    except Exception:
        d = {}
    if d.get("week") != week_tag():
        d["week"], d["week_best"] = week_tag(), 0
    d.setdefault("best", 0)
    return d


def save_score(email: str, score: int) -> dict:
    """Salva a pontuação do desafio; retorna {'best','week_best','new_record': bool}."""
    d = load_best(email)
    rec = score > d["best"]
    d["best"] = max(d["best"], score)
    d["week_best"] = max(d.get("week_best", 0), score)
    db.set_pref(email, "desafio", json.dumps(d))
    return {**d, "new_record": rec}


def challenge_board(only: set | None = None) -> list[dict]:
    astros = db.pref_all("astronauta")
    best, pace = {}, pacers()
    for u, raw in db.pref_all("desafio").items():
        try:
            d = json.loads(raw)
        except Exception:
            continue
        if d.get("week") == week_tag() and d.get("week_best"):
            best[u] = int(d["week_best"])
    for adult, kset in pace.items():   # recorde do parceiro fica abaixo do da criança (menos 1x por dia)
        leads = [best[k] for k in kset if k in best]
        lead = min(leads) if leads else 0
        on, base = _overtake(adult, "desafio", lead) if lead else (False, None)
        if adult in best or on:
            cap = lead - max(3, round(lead * 0.06)) if lead else 0
            v = min(best.get(adult, 0), cap)
            if on:   # recorde do dia um pouco acima do dela, até ela bater
                base = min(base, lead)
                target = base + ahead_by(base, "desafio")
                v = max(v, target if lead < target else min(target, lead - 1))
            best[adult] = v
            if best[adult] <= 0:
                best.pop(adult)
    out = []
    for u, sc in best.items():
        if only is not None and u not in only:
            continue
        name, avatar = profile(u, astros)
        out.append({"email": u, "name": name, "avatar": avatar, "score": sc, "pacer": u in pace})
    return sorted(out, key=lambda r: (-r["score"], r["pacer"]))


def score_for(correct: int, wrong: int, seconds: float) -> int:
    """Cada acerto vale 10; acerto rápido (sobrou tempo) ganha bônus; erro tira 3."""
    left = max(0, 60 - seconds)
    return max(0, correct * 10 - wrong * 3 + int(left // 2))
