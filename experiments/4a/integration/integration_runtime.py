"""4a.6 opt-in strategy experiment; reuse the complete 4a.5 request path."""
from copy import deepcopy
from runtime import Runtime as ReferenceRuntime


class Runtime(ReferenceRuntime):
    def __init__(self, fixture, config):
        super().__init__(fixture, config)
        self.strategy_mode = config.get('strategy_mode', 'legacy')
        if self.strategy_mode == 'legacy':
            return
        if self.strategy_mode not in ('per_turn', 'relevant_change'):
            raise ValueError('unknown strategy mode')
        if self.S != (self.strategy_mode == 'relevant_change'):
            raise ValueError('strategy mode and factor S disagree')
        self.window = config.get('strategy_window', 5)
        if type(self.window) is not int or self.window < 1:
            raise ValueError('invalid strategy window')
        self.signal, self.cue = 'A', 'X'
        self._valid_observation = True

    def observe(self, signal, cue, critical=False):
        """Trusted fixture entry point, not part of the untrusted request."""
        if self.strategy_mode == 'legacy':
            raise ValueError('observation API requires an opt-in strategy')
        if type(critical) is not bool:
            raise ValueError('invalid critical flag')
        valid = (type(signal) is str and signal in ('A', 'B') and
                 type(cue) is str and cue in ('X', 'Y'))
        # Invalid observations have no actionable value. A change between
        # invalid inputs must still make in-flight requests stale.
        changed = (type(signal) is not type(self.signal) or signal != self.signal or
                   type(cue) is not type(self.cue) or cue != self.cue)
        if changed or critical:
            self.revision += 1
        if critical or (self._valid_observation and not valid):
            self.observation_revision += 1
            self.strategy.clear()
        self.signal, self.cue = deepcopy(signal), deepcopy(cue)
        self._valid_observation = valid
        self.observation = 'READY' if valid and signal == 'A' else None

    def event(self, name):
        if self.strategy_mode != 'legacy':
            if name == 'critical':
                self.observe('A', 'X', critical=True)
                return
            if name == 'unknown':
                self.observe(None, 'X', critical=True)
                return
        super().event(name)

    def _review_strategy(self):
        """Neutral decision function; not a model call or expensive computation."""
        return 'PROCEED' if self._valid_observation and self.signal == 'A' else 'CLARIFY'

    def evaluate_strategy(self, trace, key):
        if self.strategy_mode == 'legacy':
            return super().evaluate_strategy(trace, key)
        deps = (self.bundle['revision'], self.policy['revision'], self.observation_revision)
        old = self.strategy.get(key)
        if (self.S and self._valid_observation and old and old[0] == deps
                and old[1] == self.signal and old[3] > 0):
            self.strategy[key] = (deps, old[1], old[2], old[3] - 1)
            trace['events'].append({'kind': 'strategy_reuse', 'dependencies': deps, 'value': old[2]})
            return old[2]
        value = self._review_strategy()
        trace['events'].append({'kind': 'strategy_review', 'dependencies': deps, 'value': value})
        if self.S and self._valid_observation:
            self.strategy[key] = (deps, self.signal, value, self.window - 1)
        else:
            self.strategy.pop(key, None)
        return value
