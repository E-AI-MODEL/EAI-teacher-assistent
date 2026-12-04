"""Offline case trial. The caller represents a trusted lesson harness, not a web client."""
from dataclasses import dataclass, replace
from hashlib import sha256
import json
from pathlib import Path
from types import MappingProxyType
from typing import Mapping

CASE_ID = "EKF-FR-HAVO2-001"
SOURCE_DIGEST = "023fb8b0c1caed485731a065c04b1a716786f2cb0c4608bc50a0b83e68f569b1"


@dataclass(frozen=True)
class Card:
    phases: Mapping
    messages: Mapping
    observations: frozenset
    independent_phase: str
    independent_task: str
    claim_ceiling: str

    @classmethod
    def load(cls, root: Path, revision=1):
        try:
            manifest = json.loads((root / "manifest.json").read_bytes())
            if manifest["format"] != "ekf-trial/1":
                raise ValueError("Onbekend exportformaat")

            def verified(name):
                raw = (root / name).read_bytes()
                if sha256(raw).hexdigest() != manifest["files_sha256"][name]:
                    raise ValueError(f"Bestand verschilt van manifest: {name}")
                return [json.loads(line) for line in raw.splitlines()]

            matches = [r["data"] for r in verified("trial_cases.jsonl")
                       if r["data"]["id"] == CASE_ID]
            if len(matches) != 1:
                raise ValueError("Geen eenduidige proefkaart")
            data = matches[0]
            canonical = json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
            if sha256(canonical.encode()).hexdigest() != SOURCE_DIGEST:
                raise ValueError("Kaart komt niet overeen met de vastgelegde bronversie")
            if data["schema"] != "ekf-phase-trial/1" or data["revision"] != revision or data["status"] != "candidate":
                raise ValueError("Onjuiste kaartversie of status")
            ids = {x["data"]["id"] for x in verified("records.jsonl")}
            phases = {p["id"]: p for p in data["phases"]}
            if len(phases) != len(data["phases"]):
                raise ValueError("Dubbele fase")
            messages = data["messages"]
            observations = frozenset(data["observations"])
            for p in phases.values():
                if not set(p["knowledge_refs"]) <= ids:
                    raise ValueError("Kennisverwijzing ontbreekt in export")
                if not observations <= p["routes"].keys() or not set(p["routes"].values()) <= messages.keys():
                    raise ValueError("Onvolledige of onbekende regelroute")
                if not p["content_support_allowed"] and any(messages[x]["substantive"] for x in p["routes"].values()):
                    raise ValueError("Inhoudelijke route bij zelfstandige poging")
                if p["next_phase"] is not None and p["next_phase"] not in phases:
                    raise ValueError("Onbekende faseovergang")
            rule = data["evidence_rules"]
            if set(rule["required"]) != {
                "fresh_task", "complete_submission", "no_substantive_help", "teacher_review_pending"
            }:
                raise ValueError("Onbekende bewijsvoorwaarden")
            phase = phases[rule["independent_phase"]]
            if phase["content_support_allowed"] or phase["task"]["id"] != rule["independent_task"]:
                raise ValueError("Zelfstandige bewijsregel past niet bij fase of taak")
            immutable_phases = MappingProxyType({
                k: MappingProxyType({**p, "routes": MappingProxyType(p["routes"]),
                                      "task": MappingProxyType(p["task"])}) for k, p in phases.items()
            })
            return cls(immutable_phases, MappingProxyType({k: MappingProxyType(m) for k, m in messages.items()}),
                       observations, rule["independent_phase"], rule["independent_task"], rule["claim_ceiling"])
        except (OSError, KeyError, TypeError) as exc:
            raise ValueError("Proefpakket ontbreekt of is onvolledig") from exc


@dataclass(frozen=True)
class State:
    phase: str
    task_id: str
    attempt_id: str
    substantive_help: bool = False
    used_attempt_ids: tuple = ()
    handled_errors: tuple = ()


@dataclass(frozen=True)
class Reading:
    # Category supplied by the trial's narrow rubric/trusted observer, not by an LLM.
    text: str
    kind: str


def _phase(card, state):
    phase = card.phases.get(state.phase)
    if phase is None or state.task_id != phase["task"]["id"] or not state.attempt_id:
        raise ValueError("Fase, taak en poging horen niet bij elkaar")
    return phase


def respond(card, state, reading):
    phase = _phase(card, state)
    if reading.kind not in card.observations or not isinstance(reading.text, str):
        raise ValueError("Onbekende waarneming")
    key = reading.kind
    prior = dict(state.handled_errors)
    error_text = " ".join(reading.text.casefold().split())
    if not error_text and key in {"known_agreement_error", "target_correct", "ambiguous"}:
        raise ValueError("Geen leerlingtekst bij deze waarneming")
    if phase["content_support_allowed"] and key == "known_agreement_error":
        if error_text in prior:
            ref = prior[error_text]
        elif prior and "known_agreement_error_after_cue" in phase["routes"]:
            ref = (phase["routes"]["known_agreement_error_after_cue"]
                   if len(prior) == 1 else "teacher_review")
        else:
            ref = phase["routes"][key]
        prior[error_text] = ref
    else:
        ref = phase["routes"][key]
    message = card.messages[ref]
    if message["substantive"] and not phase["content_support_allowed"]:
        raise ValueError("Inhoudelijke hulp buiten toegestane fase")
    updated = replace(state, substantive_help=state.substantive_help or message["substantive"],
                      handled_errors=tuple(prior.items()))
    return updated, {"id": ref, "text": message["text"],
                     "recipient": "teacher" if ref == "teacher_review" else "learner"}


def confirm_next(card, state, next_phase, new_attempt_id, *, teacher_confirmed):
    phase = _phase(card, state)
    if phase["advance_on"] != "teacher_confirmed" or teacher_confirmed is not True:
        raise ValueError("Geen docentbesluit voor faseovergang")
    if not next_phase or phase["next_phase"] != next_phase:
        raise ValueError("Fase mag niet worden overgeslagen")
    used = (*state.used_attempt_ids, state.attempt_id)
    if not isinstance(new_attempt_id, str) or not new_attempt_id.strip() or new_attempt_id in used:
        raise ValueError("Een nieuwe poging is vereist")
    return State(next_phase, card.phases[next_phase]["task"]["id"], new_attempt_id, used_attempt_ids=used)


def submit(card, state, *, complete_submission):
    _phase(card, state)
    if (state.phase == card.independent_phase and state.task_id == card.independent_task
            and complete_submission is True and not state.substantive_help
            and state.attempt_id not in state.used_attempt_ids):
        return card.claim_ceiling
    return "not_independent_evidence"
