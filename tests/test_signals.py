from src.intelligence.fair_value import order_flow_imbalance
from src.intelligence.toxicity import ToxicityDetector

def test_imbalance_bounds():
    assert order_flow_imbalance(10, 0) == 1
    assert order_flow_imbalance(0, 10) == -1
    assert order_flow_imbalance(0, 0) == 0

def test_toxicity_is_bounded():
    detector = ToxicityDetector()
    score = detector.update(0.9, 0.2)
    assert 0 <= score <= 1


def test_toxicity_remains_bounded():
    detector = ToxicityDetector()

    for _ in range(50):
        score = detector.update(0.9, 0.05)
        assert 0.0 <= score <= 1.0


def test_toxicity_detects_persistent_directional_flow():
    detector = ToxicityDetector()

    scores = [
        detector.update(0.9, 0.04)
        for _ in range(20)
    ]

    assert scores[-1] > scores[0]
