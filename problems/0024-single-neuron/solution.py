import math


def single_neuron_model(features, labels, weights, bias):
    probabilities = []
    for x in features:
        z = sum(xi * wi for xi, wi in zip(x, weights)) + bias
        probabilities.append(1.0 / (1.0 + math.exp(-z)))
    mse = sum((p - y) ** 2 for p, y in zip(probabilities, labels)) / len(labels)
    return [round(p, 4) for p in probabilities], round(mse, 4)
