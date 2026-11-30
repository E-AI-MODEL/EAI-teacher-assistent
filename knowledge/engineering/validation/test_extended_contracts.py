"""Regression cases for the extended candidate route; all examples are synthetic."""
import copy
import json
import unittest
from pathlib import Path

from contract_registry import load_extended, resolve
from validate import check, DIMENSIONS

REGISTER = Path(__file__).resolve().parents[2] / 'register'


def load(name):
    return json.loads((REGISTER / name).read_text(encoding='utf-8'))


def value(x):
    return {'status': 'value', 'value': x}


def na(reason):
    return {'status': 'not_applicable', 'reason': reason}


class ExtendedContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.expanded = load_extended(REGISTER)
        cls.quality = load('quality-profiles.json')
        cls.families = load('families-01-07.json')['families'] + load('families-08-14.json')['families']
        cls.relations = load('relations.json')
        cls.facets = load('classifications-and-indexes.json')
        cls.active = load('active-type-profiles.json')

    def record(self, rid, tid, label, definition, content):
        profile = self.expanded['effective_profiles'][tid]
        return {
            'id': rid, 'type_id': tid, 'profile_id': profile['id'],
            'profile_version': profile['version'], 'label': label,
            'definition_or_ref': definition, 'content': content,
            'applicability': {'scope': 'Ontworpen testvoorbeeld; geen landelijke curriculumclaim'},
            'provenance': {'origin': 'synthetic', 'derivation': 'Ontworpen contracttest',
                           'source_refs': [{'source_id': 'S1', 'selector': rid}]},
            'revision': {'version': 1}, 'quality_status': {k: 'not_checked' for k in DIMENSIONS},
            'rights_status': {'status': 'synthetic_fixture'}, 'relation_refs': [],
        }

    def batch(self):
        human = self.record('R1', 'F03.P01.C04', 'Redeneren met breuken',
            'Een vergelijking van breuken afleiden en onderbouwen.',
            {'operation': 'Vergelijk 1/2 en 1/3 door beide op noemer 6 te brengen en tellers te vergelijken.',
             'actor': 'Leerling', 'purpose': 'De grotere breuk bepalen met een controleerbare reden.',
             'conditions': 'Beide breuken verwijzen naar een even groot geheel.',
             'observable_execution': 'Leerling schrijft 3/6 en 2/6 en licht de vergelijking toe.',
             'quality_boundaries': 'Correcte gelijkwaardige breuken; de noemer alleen bepaalt de grootte niet.',
             'required_knowledge': value('Gelijkwaardige breuken en vergelijking van tellers bij gelijke noemers.'),
             'decision_points': value('Kies een gemeenschappelijke noemer of een andere geldige aanpak.'),
             'variants': value('Teken gelijke gehelen met halve en derde delen.'),
             'parent_action_ref': na('De beschreven redenering is zelfstandig afgebakend, niet uit een grotere handeling afgeleid.')})
        goal = self.record('R2', 'F04.P01.C03', 'Breuken vergelijken',
            'Twee breuken vergelijken en de conclusie onderbouwen.',
            {'source_goal_ref': 'S1#R2', 'original_statement': 'Vergelijk twee breuken en leg uit waarom.',
             'clarified_statement': 'Bepaal welke breuk groter is bij gelijke gehelen en verantwoord de keuze.',
             'context': 'Ontworpen oefendoel onderbouw wiskunde, zonder officiële toewijzing.',
             'goal_kind': 'Lokaal ontworpen lesdoel', 'scope': 'Positieve breuken bij gelijke gehelen.',
             'goal_origin': 'Eigen synthetisch lesontwerp S1, versie 1.',
             'target_knowledge': value('Gelijkwaardige breuken en breukgrootte.'),
             'target_action': value('Vergelijken en onderbouwen.'),
             'success_criteria': value('Correcte vergelijking met geldige berekening of tekening.'),
             'derivation': na('Dit is een zelfstandig ontworpen oefendoel, niet afgeleid uit een ander doel.')})
        feedup = self.record('R3', 'F10.P01.C01', 'Doel vooraf verduidelijken',
            'Voor uitvoering duidelijk maken wat het doel en de criteria zijn.',
            {'goal_ref': 'R2', 'guidance_content': 'Bepaal welke breuk groter is en laat met een berekening of tekening zien waarom.',
             'intended_recipient': 'Leerling die de vergelijking gaat uitvoeren.',
             'timing': 'Voor de eerste opgave.', 'processing': 'Laat de leerling de twee criteria in eigen woorden verwoorden.',
             'followup_opportunity': 'Geef daarna 2/3 en 3/5 ter vergelijking.',
             'goal_criteria': 'Juiste volgorde en geldige onderbouwing.',
             'performance_information': na('De eerste opgave is nog niet uitgevoerd; er is geen eerdere prestatie.'),
             'alternative_guidance': value('Vraag vooraf hoe een tekening de vergelijking kan onderbouwen.')})
        simulation = self.record('R4', 'F07.P06.C04', 'Eenparige beweging simuleren',
            'Rekenmodel dat afstand over de tijd berekent bij constante snelheid.',
            {'resource_description': 'Model met afstand s=v*t, beginnend op s=0.',
             'resource_ref': 'Lokale modelbeschrijving: voor elke ingevoerde t wordt s=v*t berekend.',
             'intended_use': 'Onderzoek het verband tussen constante snelheid en afstand.',
             'use_conditions': 'Rekenblad of handmatige berekening met snelheid in m/s en tijd in s.',
             'content_scope': 'Rechte eenparige beweging; geen versnelling, wrijving of richtingsverandering.',
             'rights_and_access': 'Zelf ontworpen testmodel, geen externe toepassing vereist.',
             'simulation_parameters': 'v van 0 tot 10 m/s; t van 0 tot 20 s; uitvoer s in meter.',
             'model_assumptions': value('Constante snelheid, startpositie nul, beweging langs een rechte lijn.'),
             'interaction_rules': value('Wijzig v of t; bereken de nieuwe afstand met s=v*t.'),
             'safety_conditions': na('Alleen een rekenmodel, zonder fysiek bewegende installatie.'),
             'alternative': value('Bereken dezelfde waarden met potlood en papier.')})
        source = self.record('R5', 'F14.P03.C01', 'Ontwerptekst als bron',
            'Een versiegebonden bronidentiteit zonder verplichte effectclaim.',
            {'source_identity': 'Synthetische ontwerptekst S1',
             'version': '1', 'locator': 'S1: ontworpen referentiecasussen',
             'rights': 'Zelf ontworpen testinhoud', 'source_scope': 'Voorbeelden voor contractregressies.',
             'limitations': 'Geen onderzoek of waargenomen leerlingprestatie.',
             'authors': value('Auteur van deze contracttest.'),
             'method': na('Het bestand bevat ontwerpvoorbeelden, geen onderzoeksmethode.'),
             'claim_refs': na('De bronidentiteit kan worden vastgelegd zonder reeds gekoppelde empirische claim.')})
        return {'status': 'candidate', 'registry_versions': copy.deepcopy(self.expanded['registry_versions']),
                'sources': [{'id': 'S1', 'repository': 'example/fixture', 'path': 'synthetic-contract-cases.json',
                             'blob_sha': 'a' * 40, 'description': 'Synthetische testbron, geen echte bronhashclaim',
                             'version': '1', 'rights': 'synthetic_fixture'}],
                'records': [human, goal, feedup, simulation, source], 'relations': []}

    def validate(self, batch, expanded=True):
        return check(batch, self.quality, self.families, self.relations, self.facets, self.active,
                     expanded=self.expanded if expanded else None)

    def test_all_fixed_record_categories_resolve(self):
        self.assertEqual(self.expanded['counts'], {
            'record_categories': 337, 'original_contract_groups': 23,
            'additional_contract_definitions': 29, 'contract_definitions_total': 52,
            'additional_contract_record_categories': 176, 'unmapped_contract_categories': 0})
        self.assertEqual(len(self.active['type_profile_map']), 9)
        self.assertFalse(self.expanded['release_admission'])

    def test_concrete_extended_candidates(self):
        result = self.validate(self.batch())
        self.assertTrue(result['ok'], result['errors'])
        self.assertEqual(result['counts']['records'], 5)
        self.assertFalse(result['release_admission'])
        self.assertFalse(self.validate(self.batch(), expanded=False)['ok'])

    def test_extended_mutations(self):
        mutations = {
            'missing_goal_origin': lambda b: b['records'][1]['content'].pop('goal_origin'),
            'missing_feedup_criteria': lambda b: b['records'][2]['content'].pop('goal_criteria'),
            'fake_goal_reference': lambda b: b['records'][2]['content'].update(goal_ref='R-missing'),
            'unjustified_parent': lambda b: b['records'][0]['content'].update(parent_action_ref=value('R-missing')),
            'simulation_assumptions_na': lambda b: b['records'][3]['content'].update(model_assumptions=na('Dit is een digitaal rekenmodel.')),
            'simulation_parameters_missing': lambda b: b['records'][3]['content'].pop('simulation_parameters'),
            'wrong_profile_version': lambda b: b['records'][0].update(profile_version='old'),
            'wrong_contract_profile': lambda b: b['records'][0].update(profile_id='microstructure'),
            'stale_registry': lambda b: b['registry_versions'].update(contract_addendum='old'),
            'self_admission': lambda b: b.update(status='ready'),
            'self_certification': lambda b: b['records'][0]['quality_status'].update(subject_matter='human_reviewed'),
        }
        for label, mutate in mutations.items():
            with self.subTest(label=label):
                batch = self.batch()
                mutate(batch)
                self.assertFalse(self.validate(batch)['ok'], label)

    def test_registry_rejects_missing_or_incorrect_mapping(self):
        for label in ('missing_type', 'wrong_version', 'wrong_contract', 'bad_required_condition'):
            with self.subTest(label=label):
                mapping = load('type-profile-candidates.json')
                if label == 'missing_type':
                    mapping['mappings'].pop()
                else:
                    row = next(x for x in mapping['mappings'] if x['type_id'] == 'F07.P06.C04')
                    if label == 'wrong_version':
                        row['profile_version'] = 'old'
                    elif label == 'wrong_contract':
                        row['contract_group'] = 'workform'
                    else:
                        row['required_conditional_values'][0]['key'] = 'nonexistent'
                with self.assertRaises(ValueError):
                    resolve(load('record-contracts.json'), self.quality,
                            load('supplementary-quality-profiles.json'),
                            load('record-contracts-addendum.json'), mapping,
                            load('record-type-profile-status.json'), self.active, self.families)


if __name__ == '__main__':
    unittest.main()
