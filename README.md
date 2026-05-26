# MLT_project
GitHub repository for my MLT final project focus on a butterfly species (Heliconius sp.) classifier but using DNA sequences (as images) instead of buttlerflies images.

## Context

This project was developed to facilitate the classification of mimetic species, since such species are often morphologically similar. Mimicry is an evolutionary strategy in which one species resembles a venomous or toxic species in order to deceive predators and reduce the risk of predation. When a non-toxic species resembles a toxic one, this phenomenon is known as **Batesian mimicry**. In contrast, when two or more toxic species resemble each other, they may form a mimicry ring that reinforces the warning signal to predators; this phenomenon is known as **Müllerian mimicry**. This project focuses on the latter case, specifically on the mimicry rings found in *Heliconius* butterflies.

The images below are a reference of 3 species of Heliconius (the same species that I used in my project):

<table>
  <tr>
    <td><img src="./images/H_erato.jpg" width="200" alt="H. erato"></td>
    <td><img src="./images/H_melpomene.jpg" width="200" alt="Especie 2"></td>
    <td><img src="./images/H_sara.jpg" width="200" alt="Especie 2"></td>
  </tr>
  <tr>
    <td align="center"><b><i>Heliconius erato</i></b></td>
    <td align="center"><b><i>Heliconius melpomene</i></b></td>
    <td align="center"><b><i>Heliconius sara</i></b></td>
  </tr>
</table>

Note that *H. melpomene* is highly similar to *H. erato*, which complicates the visual classification of these species in taxonomy. However, by using genetic information (DNA), species can be classified much more accurately. In this project, I developed a Convolutional Neural Network (CNN) that receives a visual representation of a gene sequence (the COI gene: Cytochrome Oxidase Subunit I) and predicts the corresponding species among the three species shown above.

## Description of repositry

1. `training/`: this folder contains the training notebook where I detail how I downloaded the data from NCBI, built a preprocessing pipeline (I use the same pipeline in the utils script) and designed the structure of the dataset that I used to train the model. Also, I show how I built the CNN and tested the model on a few sequences. This folder also contains a .zip with the dataset built by me.

2. `model/`: This folder contains the model used to generate predictions in the app.

3. `utils/`: This folder has a python script with auxiliary functions like a preprocessing function (`preprocessing_seq`), the function `create_visual_rep` (it creates the image from the DNA sequence), etc.

4. `images/`: A folder to store the butterflies reference images to show in the app.

5. `front/`: This folder contains a script where I built a small GUI (using gradio) for inserting a DNA sequence, obtaining the species name, and showing an image of the butterfly.


## How to run

To run the app you need python 3.12, Tensorflow and Gradio (at least). Then you can execute:

````
python front/app.py
````
In the browser you can check `http://127.0.0.1:7860` to see the app runnig.

## Images reference

The images were taken from:

- https://www.inaturalist.org/guide_taxa/631496 (*H. melpomene*).
- https://www.inaturalist.org/guide_taxa/2020314 (*H. erato*).
- https://observation.org/species/235336/ (*H. sara*).