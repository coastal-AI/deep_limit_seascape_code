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


The idea of this project is to use a basic pretrained CNN (e.g. resnet18) to classify the image using small patches of 60x60 pixels in size. As the resolution of the images is 3.25 mm/px this gives patches of 195x195 mm. The paches are big enough for the CNN to recognize basic features of posidonia and separate it correctly. Each patch is either labeled as postive (posidonia) or negative (non posidonia). In order to increase the resolution of the final mask, we use a small stride in inference mode to obtain overlapped classifications. For the majority of the pixels we will have more than one classification so the final classification is just the average probability of the pixel being posidonia. Therefore, the final classification resolution is 3.25 mm/px x 5 = 16.25 mm/px.

### Training set
The training set has 20 positive regions and 20 negative regions by image. This regions are drawn and labeled by hand. For each of the regions we obtain the maximun number of 60x60 patches possible. All the patches in a region will have the label of this region.

