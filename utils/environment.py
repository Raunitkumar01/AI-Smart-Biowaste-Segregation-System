"""
============================================================
Environmental Impact Module
AI-Driven Smart Biowaste Segregation System
============================================================

This module estimates the environmental impact of properly
handling different waste categories.
"""

from typing import Dict, Any

# ============================================================
# Environmental Database
# ============================================================

ENVIRONMENT_DATABASE: Dict[str, Dict[str, Any]] = {

    "Food Organics": {
        "CO2": "2.8 kg Saved",
        "Methane": "Reduced",
        "Compost": "High",
        "Recyclability": "No",
        "Landfill Reduction": "85%",
        "Sustainability": "★★★★★"
    },

    "Vegetation": {
        "CO2": "2.2 kg Saved",
        "Methane": "Very Low",
        "Compost": "Excellent",
        "Recyclability": "No",
        "Landfill Reduction": "80%",
        "Sustainability": "★★★★★"
    },

    "Paper": {
        "CO2": "3.4 kg Saved",
        "Methane": "None",
        "Compost": "Not Applicable",
        "Recyclability": "Yes",
        "Landfill Reduction": "70%",
        "Sustainability": "★★★★☆"
    },

    "Cardboard": {
        "CO2": "3.0 kg Saved",
        "Methane": "None",
        "Compost": "Not Applicable",
        "Recyclability": "Yes",
        "Landfill Reduction": "75%",
        "Sustainability": "★★★★☆"
    },

    "Plastic": {
        "CO2": "6.5 kg Saved",
        "Methane": "None",
        "Compost": "Not Applicable",
        "Recyclability": "Yes",
        "Landfill Reduction": "90%",
        "Sustainability": "★★★☆☆"
    },

    "Glass": {
        "CO2": "1.8 kg Saved",
        "Methane": "None",
        "Compost": "Not Applicable",
        "Recyclability": "Yes",
        "Landfill Reduction": "95%",
        "Sustainability": "★★★★★"
    },

    "Metal": {
        "CO2": "7.2 kg Saved",
        "Methane": "None",
        "Compost": "Not Applicable",
        "Recyclability": "Yes",
        "Landfill Reduction": "96%",
        "Sustainability": "★★★★★"
    },

    "Textile Trash": {
        "CO2": "1.6 kg Saved",
        "Methane": "Low",
        "Compost": "Not Applicable",
        "Recyclability": "Partial",
        "Landfill Reduction": "60%",
        "Sustainability": "★★★☆☆"
    },

    "Miscellaneous Trash": {
        "CO2": "Unknown",
        "Methane": "High",
        "Compost": "Poor",
        "Recyclability": "No",
        "Landfill Reduction": "Low",
        "Sustainability": "★☆☆☆☆"
    }
}

# ============================================================
# Environmental Impact
# ============================================================

def get_environmental_impact(waste_type: str) -> Dict[str, Any]:
    """
    Returns the environmental impact of properly handling
    the predicted waste category.

    Parameters
    ----------
    waste_type : str
        Predicted waste category.

    Returns
    -------
    dict
        Environmental impact report.
    """

    return ENVIRONMENT_DATABASE.get(
        waste_type,
        {
            "CO2": "Unknown",
            "Methane": "Unknown",
            "Compost": "Unknown",
            "Recyclability": "Unknown",
            "Landfill Reduction": "Unknown",
            "Sustainability": "Unknown"
        }
    )

# ============================================================
# Testing
# ============================================================

if __name__ == "__main__":

    sample = "Food Organics"

    print("\nEnvironmental Impact Report\n")

    report = get_environmental_impact(sample)

    for key, value in report.items():
        print(f"{key}: {value}")