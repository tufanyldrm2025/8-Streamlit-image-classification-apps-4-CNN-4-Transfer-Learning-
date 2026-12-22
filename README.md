# Eight Streamlit Image Classification Apps

A collection of eight Streamlit image-classification applications: four based on convolutional neural networks built from scratch and four based on transfer learning.

## Project overview

The repository brings multiple image-classification demos together under a Streamlit interface. The applications are intended to let users interact with image classifiers through a browser rather than running model inference only from a notebook.

## Approaches

- **Custom convolutional neural networks:** Models trained from scratch for image classification.
- **Transfer learning:** Image classifiers built by adapting pretrained model architectures.

The exact model names, dataset details, and evaluation scores should be taken from the corresponding application and training files. They are not listed here unless they can be verified from the repository.

## Run locally

The repository's current folder structure and dependency files should be checked before selecting an application entry point.

General setup:

```bash
git clone https://github.com/tufanyldrm2025/8-Streamlit-image-classification-apps-4-CNN-4-Transfer-Learning-.git
cd 8-Streamlit-image-classification-apps-4-CNN-4-Transfer-Learning-
python -m venv .venv
```

Activate the virtual environment, install the dependencies specified by the selected app, and start that app with Streamlit. For a Streamlit entry point named `app.py`, the command is:

```bash
streamlit run app.py
```

The actual app path may differ between folders. Run the command from the directory containing the selected app.

## Screenshots

Add genuine screenshots of the running applications here. A useful set would include one screenshot from each model family and a view of the prediction result. Do not use placeholder images or screenshots that do not come from this project.

## Reproducibility and evaluation

For a meaningful model comparison, document the dataset source, train-validation-test split, preprocessing, model architecture, evaluation metrics, and random seed for each experiment. Avoid comparing scores from different datasets as if they measured the same task.

## Current documentation gaps

This README is an introductory overview. The individual application paths, exact model names, dependency files, dataset licenses, and measured results should be documented from the corresponding source files before adding more specific run commands or performance claims.