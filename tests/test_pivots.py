import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fixtures/charter.json").read_bytes()
PATH = "stoneforger10/quorum-pivots/" + "a" * 40 + "/fixtures/charter.json"
SHA = hashlib.sha256(SOURCE).hexdigest()
RULE = {"quota": 4, "weights": {"ART": 3, "LIGHT": 2, "SOUND": 1}, "required": ["SOUND"]}


@pytest.fixture
def quorum(direct_deploy):
    instance = direct_deploy(str(ROOT / "contracts/QuorumPivots.py"), PATH, SHA)
    return instance, sys.modules[type(instance._instance).__module__]


def mock(vm, rule, *, tamper=False):
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + PATH) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {},
                                     "body": SOURCE + (b" " if tamper else b"")},
    })
    vm.mock_llm(".*QUORUM PIVOTS CHARTER.*", json.dumps({"rule": rule}))


def test_veto_changes_winners_and_swing_witnesses(quorum, direct_vm):
    contract, _ = quorum
    assert contract.get_charter()["status"] == "PENDING"
    mock(direct_vm, RULE)
    assert contract.compile() == SHA
    assert direct_vm.run_validator()
    assert contract.get_charter()["source"].encode() == SOURCE
    assert contract.coalition(3) == {"winning": False, "weight": 5, "missing_required": ["SOUND"]}
    assert contract.coalition(5) == {"winning": True, "weight": 4, "missing_required": []}
    assert contract.pivots() == {
        "counts": {"ART": 2, "LIGHT": 0, "SOUND": 2}, "total": 4,
        "witnesses": {"ART": [4, 6], "LIGHT": [], "SOUND": [1, 3]},
    }
    direct_vm.clear_mocks()
    assert contract.compile() == SHA


def test_validator_rejects_critical_changes(quorum, direct_vm):
    contract, _ = quorum
    mock(direct_vm, RULE)
    contract.compile()
    for rule, tamper in [
        ({**RULE, "quota": 5}, False), ({**RULE, "required": []}, False),
        ({**RULE, "weights": {**RULE["weights"], "SOUND": 2}}, False), (RULE, True),
    ]:
        mock(direct_vm, rule, tamper=tamper)
        assert not direct_vm.run_validator()


def test_unresolved_charter_stays_pending(quorum, direct_vm):
    contract, _ = quorum
    mock(direct_vm, None)
    with direct_vm.expect_revert("Charter interpretation unresolved"):
        contract.compile()
    assert contract.get_charter()["status"] == "PENDING"


def test_all_small_weighted_games_with_vetoes(quorum):
    _, module = quorum
    members = ["A", "B", "C"]
    for weights in product((1, 2, 3), repeat=3):
        weights = dict(zip(members, weights))
        for quota in range(1, sum(weights.values()) + 1):
            for vetoes in product((False, True), repeat=3):
                required = {member for member, mandatory in zip(members, vetoes) if mandatory}
                winners = module.compile_winners(members, {"weights": weights, "quota": quota, "required": required})

                def wins(coalition):
                    return required <= coalition and sum(weights[name] for name in coalition) >= quota

                for index, name in enumerate(members):
                    expected = []
                    for mask in range(8):
                        coalition = {member for bit, member in enumerate(members) if mask & (1 << bit)}
                        assert bool(winners & (1 << mask)) == wins(coalition)
                        if name not in coalition and not wins(coalition) and wins(coalition | {name}):
                            expected.append(mask)
                    assert module.swing_witnesses(winners, 3, index) == expected
