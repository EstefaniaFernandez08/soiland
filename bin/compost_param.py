"""
Biological operating parameteres for Estacion Retorno
_________________
This file is the bridge biology and code.
Every ML model, alert, dashboard and logic will import 
it's threshold from here
"""

# TEMPERATURE THRESHOLDS(ºC)
# Temperature is the primary indicator of composting phase.
# Source: Roman, Marinez & Pantoja (2013) Manual del Compostaje del Agricultor

PHASE_TEMPERATURES = {
    "mesophilic_onset":    {"min": 15, "max": 39},
    "thermophilic_active": {"min": 40, "max": 59},
    "thermophilic_peak":   {"min": 60, "max": 70},
    "cooling":             {"min": 30, "max": 40},
    "maturation":          {"min": 20, "max": 35}
}

# Pathogen kill zone - the thermophilic peak is needed to sanitize compost
PATHOGEN_KILL_TEMP_C = 55 # ºC minimum
PATHOGEN_KILL_HOURS = 72 # consecutive hours required