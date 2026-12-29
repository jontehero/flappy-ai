# flappy-ai

En Flappy Bird-AI som lär sig spela genom **neuroevolution**: neurala nätverk i form av fåglar spelar, de bästa för sina nätverk vidare och varje generation blir lite bättre för varje gång.

## Så funkar det

- Varje fågel styrs av ett litet neuralt nät: det får in vad fågeln ser och avgör om den ska hoppa.
- **Fitness** = hur långt fågeln kommer. De bästa väljs, korsas och muteras till nästa generation.
- Fitness loggas **per generation** och ritas som graf, så det syns om AI:n blir bättre.
- `random.seed` gör att körningar kan upprepas och jämföras rättvist.

## Nästa steg

1. Byta ut `neat-python` mot en **egen evolutionsalgoritm**.
	1. Träna samma spel med **backprop (SGD) i PyTorch** och jämföra mot evolutionen med samma mått: vem lär sig snabbast och bäst?
2. Testa om fågeln klarar banor den inte tränats på.

## Kör

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pygame neat-python==0.92
python flappy.py
```
