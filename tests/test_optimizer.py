import pytest
from src.optimization import HyperparameterOptimizer

def mock_objective_function(params):
    return sum([x ** 2 for x in params])

def test_optimizer():
    optimizer = HyperparameterOptimizer(mock_objective_function, param_space=[(0, 5), (0, 5)])
    best_params, best_score = optimizer.optimize()
    assert best_score < 10
