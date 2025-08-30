import random
import time
from src.optimization import HyperparameterOptimizer

def objective_function(params):
    # Simulating a training process
    time.sleep(0.1)
    return sum([x ** 2 for x in params])

def main():
    optimizer = HyperparameterOptimizer(objective_function, param_space=[(0, 10), (0, 10), (0, 10)])
    best_params, best_score = optimizer.optimize()
    print(f"Best Params: {best_params}, Best Score: {best_score}")

if __name__ == "__main__":
    main()
