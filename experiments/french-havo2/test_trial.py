"""Acceptance checks use fictional input, not a model or observed pupil data."""
from dataclasses import replace
import os
from pathlib import Path
import tempfile
import unittest

from trial import Card, State, Reading, respond, confirm_next, submit


class TrialTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["EKF_TRIAL_EXPORT"])
        cls.card = Card.load(cls.root)

    def setUp(self):
        self.guided = State(phase="guided", task_id="FR-GUI-01", attempt_id="g1")
        self.independent = State(phase="independent", task_id="FR-IND-01", attempt_id="i1")
        self.response = "Samedi, je va jouer au foot."
        self.error = self.reading(self.guided, self.response, "known_agreement_error", "s1")

    @staticmethod
    def reading(state, text, kind, submission_id, **kwargs):
        return Reading(text, kind, submission_id, task_id=state.task_id,
                       attempt_id=state.attempt_id, **kwargs)

    def test_identical_answer_different_support(self):
        g, g_reply = respond(self.card, self.guided, self.error)
        i, i_reply = respond(self.card, self.independent, self.reading(
            self.independent, self.response, "known_agreement_error", "s1"))
        self.assertEqual(g_reply["id"], "cue_agreement")
        self.assertEqual(i_reply["id"], "no_feedback_yet")
        self.assertIn("Welke vorm", g_reply["text"])
        self.assertNotIn("aller", i_reply["text"])
        self.assertTrue(g.substantive_help)
        self.assertFalse(i.substantive_help)

    def test_replayed_submission_does_not_escalate_or_mutate_state(self):
        guided, first = respond(self.card, self.guided, self.error)
        replayed, second = respond(self.card, guided, self.error)
        self.assertEqual(second, first)
        self.assertIs(replayed, guided)

    def test_new_submission_with_identical_text_can_get_followup(self):
        guided, _ = respond(self.card, self.guided, self.error)
        guided, reply = respond(self.card, guided, replace(self.error, submission_id="s2"))
        self.assertEqual(reply["id"], "offer_reference")
        _, repeat = respond(self.card, guided, replace(self.error, submission_id="s3"))
        self.assertEqual(repeat["id"], "teacher_review")

    def test_draft_edit_does_not_count_as_a_submission(self):
        guided, _ = respond(self.card, self.guided, self.error)
        draft = replace(self.error, text=self.response.rstrip("."), submission_id="s2", submitted=False)
        unchanged, response = respond(self.card, guided, draft)
        self.assertIs(unchanged, guided)
        self.assertEqual(response["id"], "keep_trying")
        _, final = respond(self.card, unchanged, replace(draft, submitted=True))
        self.assertEqual(final["id"], "offer_reference")

    def test_conflicting_replay_does_not_count_as_new_work(self):
        guided, _ = respond(self.card, self.guided, self.error)
        with self.assertRaises(ValueError):
            respond(self.card, guided, replace(self.error, text=self.response.rstrip(".")))
        with self.assertRaises(ValueError):
            respond(self.card, guided, replace(self.error, kind="target_correct"))

    def test_final_observation_requires_an_id(self):
        with self.assertRaises(ValueError):
            respond(self.card, self.guided, replace(self.error, submission_id=""))

    def test_ambiguous_never_assumes_reason(self):
        _, reply = respond(self.card, self.guided, self.reading(self.guided, self.response, "ambiguous", "s1"))
        self.assertEqual(reply["id"], "ask_subject")
        self.assertNotIn("diagnosis", reply)

    def test_unknown_signal_and_cross_task_are_not_hints(self):
        with self.assertRaises(ValueError):
            respond(self.card, self.guided, replace(self.error, kind="guessed_diagnosis"))
        with self.assertRaises(ValueError):
            respond(self.card, replace(self.guided, task_id="FR-IND-01"), self.error)

    def test_help_request_and_correctness_do_not_weaken_independence(self):
        for kind in ("target_correct", "known_agreement_error", "ambiguous", "help_requested", "no_attempt"):
            with self.subTest(kind=kind):
                state, reply = respond(self.card, self.independent, self.reading(self.independent, self.response, kind, "s1"))
                self.assertFalse(state.substantive_help)
                self.assertIn(reply["id"], {"keep_trying", "no_feedback_yet"})

    def test_no_move_on_hint_or_answer(self):
        updated, _ = respond(self.card, self.guided, self.reading(self.guided, "Je vais jouer.", "target_correct", "s1"))
        self.assertEqual(updated.phase, "guided")
        with self.assertRaises(ValueError):
            confirm_next(self.card, updated, "independent", "i1", teacher_confirmed=True)
        with self.assertRaises(ValueError):
            confirm_next(self.card, updated, "apply", "a1", teacher_confirmed=False)

    def test_five_phases_and_no_reuse_of_old_attempt(self):
        s = State("activate", "FR-ACT-01", "init")
        for idx, nxt in enumerate(("guided", "apply", "revise", "independent"), 1):
            s = confirm_next(self.card, s, nxt, str(idx), teacher_confirmed=True)
        self.assertEqual(s.task_id, "FR-IND-01")
        with self.assertRaises(ValueError):
            confirm_next(self.card, State("revise", "FR-REV-01", "r1", used_attempt_ids=("init",)),
                         "independent", "init", teacher_confirmed=True)

    def test_correct_after_help_not_independent(self):
        guided, _ = respond(self.card, self.guided, self.error)
        revision = State("revise", "FR-REV-01", "r1", substantive_help=guided.substantive_help)
        revision, reply = respond(self.card, revision, self.reading(revision, "Je vais jouer.", "target_correct", "s1", complete=True))
        self.assertEqual(reply["id"], "note_revision_only")
        self.assertEqual(submit(self.card, revision, task_id=revision.task_id, attempt_id=revision.attempt_id, submission_id="s1"),
                         "not_independent_evidence")

    def test_new_independent_submission_only_candidate(self):
        state = confirm_next(self.card, State("revise", "FR-REV-01", "r1", substantive_help=True),
                             "independent", "i1", teacher_confirmed=True)
        s, _ = respond(self.card, state, self.reading(state, "Je vais voyager.", "target_correct", "i1-s1", complete=True))
        self.assertEqual(submit(self.card, s, task_id=s.task_id, attempt_id=s.attempt_id, submission_id="i1-s1"),
                         "candidate_observation_not_mastery")
        self.assertEqual(submit(self.card, replace(s, substantive_help=True), task_id=s.task_id, attempt_id=s.attempt_id, submission_id="i1-s1"), "not_independent_evidence")
        self.assertEqual(submit(self.card, replace(s, used_attempt_ids=("i1",)), task_id=s.task_id, attempt_id=s.attempt_id, submission_id="i1-s1"), "not_independent_evidence")

    def test_no_independent_evidence_without_the_actual_final_submission(self):
        draft = self.reading(self.independent, "Je vais voyager.", "target_correct", "i1-s1", submitted=False)
        partial, _ = respond(self.card, self.independent, draft)
        self.assertEqual(submit(self.card, partial, task_id=partial.task_id, attempt_id=partial.attempt_id, submission_id="i1-s1"),
                         "not_independent_evidence")
        final, _ = respond(self.card, partial, replace(draft, submitted=True, complete=True))
        self.assertEqual(submit(self.card, final, task_id=final.task_id, attempt_id=final.attempt_id, submission_id="i1-s1"),
                         "candidate_observation_not_mastery")
        self.assertEqual(submit(self.card, final, task_id=final.task_id, attempt_id=final.attempt_id, submission_id="other"),
                         "not_independent_evidence")
        request, _ = respond(self.card, final, self.reading(final, "Welke vorm?", "help_requested", "i1-help", complete=True))
        self.assertEqual(submit(self.card, request, task_id=request.task_id, attempt_id=request.attempt_id, submission_id="i1-help"),
                         "not_independent_evidence")

    def test_delayed_submission_from_prior_phase_is_rejected(self):
        revision = State("revise", "FR-REV-01", "r1")
        old_reading = self.reading(revision, "Je vais voyager.", "target_correct", "s1", complete=True)
        previous, _ = respond(self.card, revision, old_reading)
        current = confirm_next(self.card, previous, "independent", "i1", teacher_confirmed=True)
        with self.assertRaisesRegex(ValueError, "taak en poging"):
            respond(self.card, current, old_reading)
        self.assertEqual(submit(self.card, current, task_id=current.task_id, attempt_id=current.attempt_id, submission_id="s1"), "not_independent_evidence")
        new_reading = self.reading(current, old_reading.text, old_reading.kind, "s1", complete=True)
        current, reply = respond(self.card, current, new_reading)
        self.assertEqual(reply["id"], "no_feedback_yet")
        self.assertEqual(submit(self.card, current, task_id=current.task_id, attempt_id=current.attempt_id, submission_id="s1"), "candidate_observation_not_mastery")

    def test_history_preserves_prior_help_and_submissions(self):
        guided, reply = respond(self.card, self.guided, self.error)
        following = confirm_next(self.card, guided, "apply", "a1", teacher_confirmed=True)
        self.assertFalse(following.substantive_help)
        self.assertEqual(following.handled_submissions, ())
        first = following.history[0]
        self.assertEqual((first.phase, first.task_id, first.attempt_id),
                         (guided.phase, guided.task_id, guided.attempt_id))
        self.assertTrue(first.substantive_help)
        self.assertEqual(dict(first.handled_submissions)["s1"], (self.error, reply["id"]))
        revision = confirm_next(self.card, following, "revise", "r1", teacher_confirmed=True)
        independent = confirm_next(self.card, revision, "independent", "i1", teacher_confirmed=True)
        self.assertEqual([x.attempt_id for x in independent.history], ["g1", "a1", "r1"])
        self.assertEqual(independent.history[0], first)
        self.assertEqual(guided.history, ())
        self.assertFalse(independent.substantive_help)

    def test_delayed_evidence_lookup_cannot_resolve_reused_id(self):
        revision = State("revise", "FR-REV-01", "r1")
        old, _ = respond(self.card, revision, self.reading(
            revision, "Je vais voyager.", "target_correct", "s1", complete=True))
        current = confirm_next(self.card, old, "independent", "i1", teacher_confirmed=True)
        current, _ = respond(self.card, current, self.reading(
            current, "Je vais visiter Paris.", "target_correct", "s1", complete=True))
        for task, attempt in ((old.task_id, old.attempt_id),
                              (old.task_id, current.attempt_id),
                              (current.task_id, old.attempt_id)):
            self.assertEqual(submit(self.card, current, task_id=task, attempt_id=attempt,
                                    submission_id="s1"), "not_independent_evidence")
        self.assertEqual(submit(self.card, current, task_id=current.task_id,
                                attempt_id=current.attempt_id, submission_id="s1"),
                         "candidate_observation_not_mastery")
        with self.assertRaises(TypeError):
            submit(self.card, current, submission_id="s1")
        with self.assertRaises(ValueError):
            submit(self.card, current, task_id=current.task_id, attempt_id="",
                   submission_id="s1")

    def test_checks_task_and_attempt_separately(self):
        for changes in ({"task_id": "FR-REV-01"}, {"attempt_id": "old"}, {"attempt_id": ""}):
            with self.subTest(changes=changes):
                current = self.reading(self.independent, self.response, "target_correct", "s1", complete=True)
                with self.assertRaisesRegex(ValueError, "taak en poging"):
                    respond(self.card, self.independent, replace(current, **changes))

    def test_incomplete_submission_cannot_be_promoted_on_replay(self):
        reading = self.reading(self.independent, self.response, "target_correct", "s1")
        state, _ = respond(self.card, self.independent, reading)
        self.assertEqual(submit(self.card, state, task_id=state.task_id, attempt_id=state.attempt_id, submission_id="s1"), "not_independent_evidence")
        with self.assertRaisesRegex(ValueError, "andere gegevens"):
            respond(self.card, state, replace(reading, complete=True))
        self.assertEqual(submit(self.card, state, task_id=state.task_id, attempt_id=state.attempt_id, submission_id="s1"), "not_independent_evidence")

    def test_complete_status_must_be_boolean_and_submitted(self):
        reading = self.reading(self.independent, self.response, "target_correct", "s1")
        for changed in (replace(reading, complete=1), replace(reading, complete=True, submitted=False)):
            with self.subTest(changed=changed):
                with self.assertRaisesRegex(ValueError, "inzendingsstatus"):
                    respond(self.card, self.independent, changed)

    def test_corrupted_card_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for name in ("manifest.json", "records.jsonl", "trial_cases.jsonl"):
                (root / name).write_bytes((self.root / name).read_bytes())
            with (root / "trial_cases.jsonl").open("ab") as card:
                card.write(b" ")
            with self.assertRaises(ValueError):
                Card.load(root)

    def test_revision_and_unversioned_exports_fail_closed(self):
        with self.assertRaises(ValueError):
            Card.load(self.root, revision=999)
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                Card.load(Path(d))


if __name__ == "__main__":
    unittest.main()
