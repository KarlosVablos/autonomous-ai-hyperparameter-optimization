import random

class HyperparameterOptimizer:
    def __init__(self, objective_function, param_space):
        self.objective_function = objective_function
        self.param_space = param_space

    def optimize(self, n_iterations=50):
        best_params = None
        best_score = float("inf")
        for _ in range(n_iterations):
            params = [random.uniform(low, high) for low, high in self.param_space]
            score = self.objective_function(params)
            if score < best_score:
                best_score = score
                best_params = params
        return best_params, best_score
