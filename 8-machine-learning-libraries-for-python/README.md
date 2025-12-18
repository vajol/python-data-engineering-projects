# Machine Learning Tools in Python

[Home](../README.md#introduction)

This directory contains examples of how to use three popular machine learning libraries in Python:

1. Scikit-learn
2. TensorFlow
3. PyTorch

Each example demonstrates:

- Loading and preprocessing data
- Building and training a model
- Making predictions or detecting anomalies
- Evaluating the model's performance
- Saving and loading the model

The examples use different datasets and tackle various machine learning tasks to showcase the unique strengths of each library.

## Repository Structure

- `scikit_learn_example.py`: [Scikit-learn example](skickit_learn_example.py)
- `scikit_learn_explanation.md`: [Explanation of the Scikit-learn example](skickit_learn_explanation.md)
- `tensorflow_example.py`: [TensorFlow example](tensorflow_example.py)
- `tensorflow_explanation.md`: [Explanation of the TensorFlow example](tensorflow_explanation.md)
- `pytorch_example.py`: [PyTorch example](pytorch_example.py)
- `pytorch_explanation.md`: [Explanation of the PyTorch example](pytorch_explanation.md)

## Examples Overview

### Scikit-learn Example

The Scikit-learn example demonstrates:

- Customer churn prediction using a Random Forest Classifier
- Data preprocessing with StandardScaler and SimpleImputer
- Model evaluation using accuracy score and classification report
- Cross-validation for robust performance estimation
- Feature importance analysis

### TensorFlow Example

The TensorFlow example showcases:

- Time series forecasting for energy consumption using LSTM
- Creating a windowed dataset for sequence prediction
- Building and training a deep learning model with Keras API
- Making predictions and forecasting future values
- Saving and loading models for deployment

### PyTorch Example

The PyTorch example illustrates:

- Anomaly detection in network traffic using an Autoencoder
- Custom dataset creation and data loading with DataLoader
- Building a neural network model with PyTorch's nn.Module
- Unsupervised learning for detecting anomalies
- Model saving, loading, and result visualization

## Requirements

- Python 3.6+
- scikit-learn
- TensorFlow
- PyTorch
- NumPy
- Pandas
- Matplotlib

You can install the required libraries using pip:

```
pip install scikit-learn tensorflow torch numpy pandas matplotlib
```

Each example can be run independently. Please refer to the individual explanation files for specific instructions on how to run each example.

## Usage

To run any of the examples:

1. Ensure you have the required libraries installed.
2. Navigate to this directory in your terminal.
3. Run the desired example script:

   ```
   python scikit_learn_example.py
   python tensorflow_example.py
   python pytorch_example.py
   ```

4. Check the output and generated visualizations in the same directory.

For detailed explanations of each example, refer to the corresponding markdown files.
