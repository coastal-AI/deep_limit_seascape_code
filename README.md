## Posidonia analysis

In order to execute the code, first create a pip environment and install the dependencies in requirements.txt:

```
python -m venv .venv
pip install -r requirements.txt
```

Execute all the experiments using:
```python
cd 2_code
python 3_execute_all.py
or
python 4_execute_loo.py

```

## How the code works

The goal of this project is to use a basic pretrained CNN (e.g., ResNet-18) to classify an initial orthomosaic with a resolution of 3.25 mm/px. We use small patches of 60×60 pixels, corresponding to physical areas of 195×195 mm (3.25 mm/px * 60). These patches are large enough for the CNN to recognize basic features of Posidonia and distinguish it correctly.
Each patch is labeled as either positive (*Posidonia*) or negative (non-*Posidonia*).
To improve the resolution of the final classification mask, we use a small stride during inference, generating overlapping predictions. As a result, most pixels receive multiple predictions, and the final classification is obtained by averaging the predicted probabilities for each pixel.
Thus, the final effective resolution of the classification is 16.25 mm/px (3.25 mm/px * 5).

### Training set
The training set has 20 positive regions and 20 negative regions by image. This regions are drawn and labeled by hand. For each of the regions we obtain the maximun number of 60x60 patches possible. All the patches in a region will have the label of this region.

