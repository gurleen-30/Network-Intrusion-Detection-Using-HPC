from evaluation.performance import calculate_speedup, calculate_efficiency


def test_calculate_speedup():
    assert calculate_speedup(10.0, 2.0) == 5.0


def test_calculate_efficiency():
    assert calculate_efficiency(4.0, 8) == 0.5
