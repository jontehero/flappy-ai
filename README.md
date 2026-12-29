# flappy-ai

A Flappy Bird AI that learns to play through **neuroevolution**: neural networks in the form of birds play the game, the best ones pass their networks on, and each generation gets a little better.

## How it works

- Each bird is controlled by a small neural network: it takes in what the bird sees and decides whether to jump.
- **Fitness** = how far the bird gets. The best are selected, crossed over and mutated into the next generation(offspring).
- Fitness is logged **per generation** and plotted, so you can see whether the AI improves.
- `random.seed` makes runs reproducible and fair to compare.

## Next steps

1. Replace `neat-python` with my **own evolutionary algorithm**.
2. Train the same game with **backprop (SGD) in PyTorch** and compare it to evolution using the same metric: which learns faster and better?
3. Test whether the bird can handle levels it was not trained on.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pygame neat-python==0.92
python flappy.py
```
