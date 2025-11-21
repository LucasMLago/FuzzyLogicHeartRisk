"""
A Multi Input Single Output Fuzzy Logic System
to dertimine Heart Disease Risk

Author: Lucas Martins Lago
"""


import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
import sys
import os

# Fuzzy Variables
imc = ctrl.Antecedent(np.arange(0, 51, 1), "IMC")
glicemia = ctrl.Antecedent(np.arange(0, 301, 1), "Glicemia")
colesterol = ctrl.Antecedent(np.arange(0, 351, 1), "Colesterol")
risk = ctrl.Consequent(np.arange(0, 101, 1), "risk")

risk.defuzzify_method = "centroid"

# Membership Functions
imc["normal"] = fuzz.trapmf(imc.universe, [10, 10, 24, 25])
imc["sobrepeso"] = fuzz.trimf(imc.universe, [24, 27.5, 30])
imc["obesidade"] = fuzz.trapmf(imc.universe, [29, 35, 50, 50])

glicemia["normal"] = fuzz.trapmf(glicemia.universe, [50, 50, 95, 105])
glicemia["alterada"] = fuzz.trimf(glicemia.universe, [95, 112, 130])
glicemia["alta"] = fuzz.trapmf(glicemia.universe, [120, 150, 300, 300])

colesterol["desejavel"] = fuzz.trapmf(colesterol.universe, [100, 100, 180, 200])
colesterol["limitrofe"] = fuzz.trimf(colesterol.universe, [190, 215, 240])
colesterol["alto"] = fuzz.trapmf(colesterol.universe, [230, 260, 350, 350])

risk["baixo"] = fuzz.trapmf(risk.universe, [0, 0, 30, 40])
risk["medio"] = fuzz.trimf(risk.universe, [30, 50, 70])
risk["alto"] = fuzz.trapmf(risk.universe, [60, 80, 100, 100])

# Rule Base
# Low risk rules
rule1 = ctrl.Rule(imc["normal"] & glicemia["normal"] & colesterol["desejavel"], risk["baixo"])
rule2 = ctrl.Rule(imc["normal"] & glicemia["normal"] & colesterol["limitrofe"], risk["baixo"])
rule3 = ctrl.Rule(imc["sobrepeso"] & glicemia["normal"] & colesterol["desejavel"], risk["baixo"])

# Medium risk rules
rule4 = ctrl.Rule(imc["normal"] & glicemia["alterada"] & colesterol["desejavel"], risk["medio"])
rule5 = ctrl.Rule(imc["sobrepeso"] & glicemia["alterada"] & colesterol["limitrofe"], risk["medio"])
rule6 = ctrl.Rule(imc["obesidade"] & glicemia["normal"] & colesterol["desejavel"], risk["medio"])
rule7 = ctrl.Rule(imc["normal"] & glicemia["normal"] & colesterol["alto"], risk["medio"])
rule8 = ctrl.Rule(imc["sobrepeso"] & glicemia["normal"] & colesterol["alto"], risk["medio"])

# High risk rules
rule9 = ctrl.Rule(imc["obesidade"] & glicemia["alta"] & colesterol["alto"], risk["alto"])
rule10 = ctrl.Rule(glicemia["alta"] | colesterol["alto"], risk["alto"])
rule11 = ctrl.Rule(imc["obesidade"] & glicemia["alterada"], risk["alto"])
rule12 = ctrl.Rule(imc["sobrepeso"] & glicemia["alta"], risk["alto"])
rule13 = ctrl.Rule(imc["normal"] & glicemia["alterada"] & colesterol["limitrofe"], risk["medio"])

# Control System
control_system = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9, rule10, rule11, rule12, rule13
])

simulation = ctrl.ControlSystemSimulation(control_system)

# Example
def evaluate(weight: float, height: float, glucose: float, cholesterol: float):
    imc_value = calculate_imc(weight, height)

    simulation.input["IMC"] = min(max(imc_value, 0), 50)
    simulation.input["Glicemia"] = min(max(glucose, 0), 300)
    simulation.input["Colesterol"] = min(max(cholesterol, 0), 350)

    simulation.compute()
    return simulation.output["risk"]

def calculate_imc(weight: float, height: float) -> float:
    return weight / (height ** 2)

def main():
    try:
        print("=== Heart Disease Risk Evaluation ===")
        weight_input = float(input("Enter weight (kg): "))
        height_input = float(input("Enter height (m): "))
        glucose_input = float(input("Enter blood glucose level (mg/dL): "))
        cholesterol_input = float(input("Enter total cholesterol level (mg/dL): "))
        risk_value = evaluate(weight_input, height_input, glucose_input, cholesterol_input)

        print(f"Calculated Heart Disease Risk: {risk_value:.2f}%")

        images_path = "images"
        if not os.path.exists(images_path):
            os.makedirs(images_path)

        # Visualization
        imc.view(sim=simulation)
        plt.savefig(os.path.join(images_path, "imc.png"))
        plt.close()
        
        glicemia.view(sim=simulation)
        plt.savefig(os.path.join(images_path, "glicemia.png"))
        plt.close()
        
        colesterol.view(sim=simulation)
        plt.savefig(os.path.join(images_path, "colesterol.png"))
        plt.close()
        
        risk.view(sim=simulation)
        plt.savefig(os.path.join(images_path, "risk.png"))
        plt.close()
    
    except KeyboardInterrupt:
        print("\nProcess interrupted by user. Exiting...")
        sys.exit(0)

    # Exit
    sys.exit(0)

if __name__ == "__main__":
    main()