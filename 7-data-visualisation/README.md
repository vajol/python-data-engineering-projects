# Data Visualization Libraries For Python

[Home](../README.md#introduction)

This document provides an overview of three popular data visualization libraries in Python:

1. Matplotlib
2. Seaborn
3. Plotly

Each library has its strengths and is suitable for different types of visualizations and use cases.

## Matplotlib

Matplotlib is a fundamental plotting library for Python. It provides a MATLAB-like interface for creating static, animated, and interactive visualizations.

### Key Features:

- Low-level control over plot elements
- Wide range of plot types
- Customizable styling
- Integration with NumPy and Pandas
- Support for multiple output formats (PNG, PDF, SVG, etc.)

### Best Used For:

- Publication-quality figures
- Custom, complex visualizations
- When fine-grained control over plot elements is needed

### Example:

See [matplotlib_example.py](matplotlib_example.py) and its [explanation](matplotlib_explanation.md).

## Seaborn

Seaborn is a statistical data visualization library built on top of Matplotlib. It provides a high-level interface for drawing attractive statistical graphics.

### Key Features:

- Built-in themes for attractive plots
- Statistical plot types (e.g., regression plots, distribution plots)
- Easy integration with Pandas DataFrames
- Automated plot types for common data structures

### Best Used For:

- Statistical data visualization
- Quick, attractive plots with minimal code
- Exploring relationships in data

### Example:

See [seaborn_example.py](seaborn_example.py) and its [explanation](seaborn_explanation.md).

## Plotly

Plotly is a library for creating interactive, publication-quality graphs. It's particularly well-suited for creating web-based visualizations and dashboards.

### Key Features:

- Interactive plots (zoom, pan, hover tooltips)
- Wide range of chart types, including 3D plots
- Easy to create dashboards
- Support for geographical plots
- Can be used to create standalone HTML files

### Best Used For:

- Interactive data exploration
- Creating web-based dashboards
- Sharing interactive visualizations
- Complex, multi-faceted data representations

### Example:

See [plotly_example.py](plotly_example.py) and its [explanation](plotly_explanation.md).

## Comparison

- **Matplotlib**: Offers the most control and customization, but requires more code for complex plots. Best for creating publication-ready static visualizations.
- **Seaborn**: Simplifies the process of creating common statistical plots and improves the aesthetics of Matplotlib. Ideal for quick data exploration and statistical visualization.
- **Plotly**: Excels in creating interactive and web-ready visualizations. Best choice for creating dashboards or when interactivity is a key requirement.

## When to Use Each Library

- Use **Matplotlib** when you need fine-grained control over your plots or are creating custom visualizations.
- Choose **Seaborn** for quick, attractive statistical visualizations, especially when working with Pandas DataFrames.
- Opt for **Plotly** when you need interactive plots, are creating dashboards, or want to share your visualizations on the web.

## Requirements

- Python 3.6+
- Matplotlib
- Seaborn
- Plotly

You can install these libraries using pip:

```
pip install matplotlib seaborn plotly
```

Each example can be run independently. Please refer to the individual explanation files for specific instructions on how to run each example.
