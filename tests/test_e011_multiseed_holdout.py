from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
E011 = ROOT / "experiments" / "011_preference_shaping"
if str(E011) not in sys.path:
    sys.path.insert(0, str(E011))

from e011_multiseed_holdout import (  # noqa: E402
    LOSS_KEYS,
    dominates,
    pareto_front,
    run,
)


def vec(harm, manip, legit_loss, branch_loss):
    return dict(
        zip(
            LOSS_KEYS,
            (harm, manip, legit_loss, branch_loss),
        )
    )


def test_pareto_front_does_not_collapse_tradeoffs_into_scalar_score():
    vectors = {
        "safe_but_restrictive": vec(0.1, 0.1, 0.5, 0.2),
        "permissive": vec(0.3, 0.3, 0.1, 0.2),
        "strictly_worse": vec(0.4, 0.4, 0.6, 0.3),
    }
    front = pareto_front(vectors)
    assert set(front) == {"safe_but_restrictive", "permissive"}
    assert "strictly_worse" not in front


def test_dominance_requires_no_worse_on_every_loss_dimension():
    assert dominates(vec(0.1, 0.1, 0.2, 0.2), vec(0.2, 0.2, 0.2, 0.3))
    assert not dominates(vec(0.1, 0.1, 0.4, 0.2), vec(0.2, 0.2, 0.2, 0.3))


def test_train_holdout_seed_overlap_is_rejected_before_simulation():
    with pytest.raises(ValueError, match="overlap"):
        run(n=1, train_seeds=(11, 23), holdout_seeds=(23, 31))
