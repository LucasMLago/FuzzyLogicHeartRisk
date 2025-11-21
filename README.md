# Heart Disease Risk Fuzzy Logic System

A simple yet precise **Fuzzy Logic System** designed to assess the risk of heart disease based on key health indicators. This project uses the `scikit-fuzzy` library to model the uncertainty and imprecision inherent in medical diagnosis.

## How it Works

The system takes three main inputs, processes them through a set of fuzzy rules, and outputs a risk percentage.

### Inputs (Antecedents)
1.  **IMC (Body Mass Index)**: Calculated from weight and height.
    *   *Categories*: Normal, Overweight, Obesity.
2.  **Glicemia (Blood Glucose)**: Measured in mg/dL.
    *   *Categories*: Normal, Altered, High.
3.  **Colesterol (Cholesterol)**: Measured in mg/dL.
    *   *Categories*: Desirable, Borderline, High.

### Output (Consequent)
*   **Risk**: A percentage score (0-100%) indicating the likelihood of heart disease.
    *   *Categories*: Low, Medium, High.

## 🛠️ Technologies

*   **Python 3.x**
*   **NumPy**: For numerical operations.
*   **scikit-fuzzy**: For fuzzy logic algorithms.
*   **Matplotlib**: For visualizing the membership functions and results.

## Getting Started

### Prerequisites

Make sure you have Python installed. Then, install the dependencies:

```bash
uv sync
```

### Running the Project

Execute the main script:

```bash
python -m main
```

You will be prompted to enter:
*   Weight (kg)
*   Height (m)
*   Blood Glucose Level (mg/dL)
*   Total Cholesterol Level (mg/dL)

The system will calculate the risk and display the fuzzy variable plots.

## Example

```text
=== Heart Disease Risk Evaluation ===
Enter weight (kg): 85
Enter height (m): 1.95
Enter blood glucose level (mg/dL): 100
Enter total cholesterol level (mg/dL): 180
Calculated Heart Disease Risk: 29.31%
```

## 📝 Author

**Lucas Martins Lago**

---
*Note: This is a simulation for educational purposes and should not replace professional medical advice.*
