from pgmpy.models import DiscreteBayesianNetwork as BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# --- Definir red bayesiana ---
model = BayesianNetwork([
    ('Disease', 'Fever'),
    ('Disease', 'Test')
])

# --- Probabilidades condicionales ---
cpd_disease = TabularCPD('Disease', 2, [[0.1], [0.9]])
cpd_fever = TabularCPD('Fever', 2,
                        [[0.8, 0.2],
                         [0.2, 0.8]],
                        evidence=['Disease'],
                        evidence_card=[2])
cpd_test = TabularCPD('Test', 2,
                      [[0.9, 0.1],
                       [0.1, 0.9]],
                      evidence=['Disease'],
                      evidence_card=[2])

# --- Agregar CPDs a la red ---
model.add_cpds(cpd_disease, cpd_fever, cpd_test)

# --- Configurar inferencia ---
inference = VariableElimination(model)