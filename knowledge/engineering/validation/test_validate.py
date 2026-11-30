"""Synthetic contract regressions. No educational effectiveness is tested."""
import copy
import unittest
from validate import check, meaningful, DIMENSIONS


def fixture():
    def f(key):
        return {'key': key}
    profiles = {'version': 'test-1', 'common': {'required': list(map(f, [
        'id', 'type_id', 'profile_id', 'profile_version', 'label', 'definition_or_ref',
        'content', 'applicability', 'provenance', 'revision', 'quality_status', 'rights_status']))},
        'profiles': [{'id': 'flag', 'required': [f('meaning')], 'conditional': [f('fix_refs')]},
                     {'id': 'fix', 'required': [f('execution')], 'conditional': [f('historical_alias')]}]}
    families = [{'parents': [{'children': [{'id': 'T1', 'role': 'record'}, {'id': 'T2', 'role': 'record'}, {'id': 'T3', 'role': 'field'}]}]}]
    relations = {'relations': [{'id': 'has_fix', 'context_or_conditions_required': True}]}
    facets = {'facets': [{'id': 'X1', 'values': [{'label': 'Herstel'}]}]}
    active = {'taxonomy_version': 'test-1', 'profile_version': 'test-1', 'type_profile_map': {'T1': 'flag', 'T2': 'fix'}, 'pilot_relation_profiles': {'has_fix': [['flag', 'fix']]}}
    source = {'id': 'S1', 'repository': 'example/fixture', 'path': 'example.json', 'blob_sha': 'a' * 40, 'description': 'Synthetic test source', 'version': 'test', 'rights': 'Synthetic fixture'}
    common = {'profile_version': 'test-1', 'label': 'Test record', 'definition_or_ref': 'A concrete fixture definition', 'applicability': {'scope': 'synthetic'}, 'provenance': {'origin': 'synthetic', 'derivation': 'Fixture construction', 'source_refs': [{'source_id': 'S1', 'selector': 'example'}]}, 'revision': {'version': 1}, 'quality_status': {k: 'not_checked' for k in DIMENSIONS}, 'rights_status': {'status': 'fixture'}, 'classification_refs': [{'facet_id': 'X1', 'value': 'Herstel'}], 'relation_refs': ['E1']}
    a = dict(copy.deepcopy(common), id='R1', type_id='T1', profile_id='flag', content={'meaning': 'A particular observable pattern', 'fix_refs': {'status': 'value', 'value': ['R2']}})
    b = dict(copy.deepcopy(common), id='R2', type_id='T2', profile_id='fix', content={'execution': ['Describe the action and repeat it.'], 'historical_alias': {'status': 'not_applicable', 'reason': 'This is a new fixture without an earlier alias.'}})
    edge = {'id': 'E1', 'subject_id': 'R1', 'object_id': 'R2', 'predicate': 'has_fix', 'conditions': 'Only after checking the task.', 'rationale': 'A possible response to the signal.', 'context': 'Synthetic fixture', 'provenance': {'origin': 'synthetic'}, 'review_status': 'not_checked'}
    batch = {'status': 'candidate', 'registry_versions': {'taxonomy': 'test-1', 'profiles': 'test-1'}, 'sources': [source], 'records': [a, b], 'relations': [edge]}
    return batch, profiles, families, relations, facets, active


class ValidationTests(unittest.TestCase):
    def test_positive(self):
        report = check(*fixture())
        self.assertTrue(report['ok'], report['errors'])
        self.assertFalse(report['release_admission'])
        self.assertEqual(report['counts']['not_applicable'], 1)

    def test_placeholders(self):
        for x in ('TODO', 'n.v.t.', 'diverse voorbeelden', ' ', [], {}, None):
            self.assertFalse(meaningful(x), repr(x))

    def test_placeholder_variants(self):
        for value in ('Controleer begrip!', '  diverse   voorbeelden  ',
                      '**passende interventie**', 'NADER IN TE VULLEN:',
                      'ＴＯＤＯ', 'n.v.t.', 'Onbekend?', '“controleer begrip”'):
            with self.subTest(value=value):
                args = fixture()
                args[0]['records'][0]['content']['meaning'] = value
                self.assertFalse(check(*args)['ok'])
        for value in ('Controleer begrip door 1/2 en 1/3 te vergelijken.',
                      '0', '+', 0, False):
            with self.subTest(value=value):
                self.assertTrue(meaningful(value))

    def test_unjustified_not_applicable(self):
        for reason in ('niet nodig', 'Geen reden.', 'Geen toelichting!', 'nvt want nvt'):
            with self.subTest(reason=reason):
                args = fixture()
                args[0]['records'][1]['content']['historical_alias']['reason'] = reason
                self.assertFalse(check(*args)['ok'])
        args = fixture()
        args[0]['records'][1]['content']['historical_alias']['reason'] = 'Nieuw ontworpen herstelpatroon zonder historische commandcode.'
        self.assertTrue(check(*args)['ok'])

    def test_mutations(self):
        mutations = {
            'missing_required': lambda b: b['records'][0]['content'].pop('meaning'),
            'placeholder': lambda b: b['records'][0]['content'].update(meaning='controleer begrip'),
            'missing_conditional': lambda b: b['records'][1]['content'].pop('historical_alias'),
            'unknown_conditional': lambda b: b['records'][1]['content'].update(historical_alias={'status': 'unknown'}),
            'no_na_reason': lambda b: b['records'][1]['content']['historical_alias'].pop('reason'),
            'extra_field': lambda b: b['records'][0]['content'].update(unreviewed='extra text'),
            'wrong_version': lambda b: b['records'][0].update(profile_version='test-0'),
            'wrong_type': lambda b: b['records'][0].update(type_id='T2'),
            'duplicate_record': lambda b: b['records'].append(copy.deepcopy(b['records'][0])),
            'broken_content_ref': lambda b: b['records'][0]['content']['fix_refs'].update(value=['absent']),
            'broken_edge': lambda b: b['relations'][0].update(object_id='absent'),
            'wrong_edge_direction': lambda b: b['relations'][0].update(subject_id='R2', object_id='R1'),
            'no_edge_conditions': lambda b: b['relations'][0].pop('conditions'),
            'broken_backref': lambda b: b['records'][0].update(relation_refs=[]),
            'unknown_predicate': lambda b: b['relations'][0].update(predicate='unknown_relation'),
            'unresolved_source': lambda b: b['records'][0]['provenance']['source_refs'][0].update(source_id='absent'),
            'bad_hash': lambda b: b['sources'][0].update(blob_sha='invalid'),
            'bad_facet': lambda b: b['records'][0]['classification_refs'][0].update(value='absent'),
            'self_certification': lambda b: b['records'][0]['quality_status'].update(didactic_fit='human_reviewed'),
            'premature_release': lambda b: b.update(status='ready'),
            'empty_batch': lambda b: b.update(records=[]),
        }
        for label, mutate in mutations.items():
            with self.subTest(label=label):
                args = fixture()
                mutate(args[0])
                self.assertFalse(check(*args)['ok'], label)


if __name__ == '__main__':
    unittest.main()
