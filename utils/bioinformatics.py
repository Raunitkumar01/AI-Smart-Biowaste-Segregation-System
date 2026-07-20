"""
============================================================
Bioinformatics Engine
AI-Driven Smart Biowaste Segregation System
============================================================

This module provides bioinformatics information for each
predicted waste category.
"""

from typing import Dict, Any

# ============================================================
# Bioinformatics Knowledge Base
# ============================================================

BIO_DATABASE: Dict[str, Dict[str, Any]] = {

    "Food Organics": {
        "Category": "Organic",
        "Microbes": [
            "Bacillus subtilis",
            "Lactobacillus plantarum",
            "Aspergillus niger"
        ],
        "Treatment": "Aerobic Composting",
        "Temperature": "30–45°C",
        "Moisture": "55–60%",
        "Decomposition": "18–22 Days",
        "Methane": "Low",
        "Compost": "High"
    },

    "Vegetation": {
        "Category": "Organic",
        "Microbes": [
            "Actinomycetes",
            "Trichoderma harzianum",
            "Bacillus subtilis"
        ],
        "Treatment": "Vermicomposting",
        "Temperature": "25–40°C",
        "Moisture": "50–60%",
        "Decomposition": "25–35 Days",
        "Methane": "Very Low",
        "Compost": "High"
    },

    "Paper": {
        "Category": "Recyclable",
        "Microbes": [],
        "Treatment": "Paper Recycling",
        "Temperature": "N/A",
        "Moisture": "N/A",
        "Decomposition": "Recyclable",
        "Methane": "None",
        "Compost": "No"
    },

    "Cardboard": {
        "Category": "Recyclable",
        "Microbes": [],
        "Treatment": "Cardboard Recycling",
        "Temperature": "N/A",
        "Moisture": "N/A",
        "Decomposition": "Recyclable",
        "Methane": "None",
        "Compost": "No"
    },

    "Plastic": {
        "Category": "Recyclable",
        "Microbes": [],
        "Treatment": "Plastic Recycling",
        "Temperature": "N/A",
        "Moisture": "N/A",
        "Decomposition": "Non-Biodegradable",
        "Methane": "None",
        "Compost": "No"
    },

    "Glass": {
        "Category": "Recyclable",
        "Microbes": [],
        "Treatment": "Glass Recycling",
        "Temperature": "N/A",
        "Moisture": "N/A",
        "Decomposition": "Non-Biodegradable",
        "Methane": "None",
        "Compost": "No"
    },

    "Metal": {
        "Category": "Recyclable",
        "Microbes": [],
        "Treatment": "Metal Recycling",
        "Temperature": "N/A",
        "Moisture": "N/A",
        "Decomposition": "Non-Biodegradable",
        "Methane": "None",
        "Compost": "No"
    },

    "Textile Trash": {
        "Category": "Recyclable",
        "Microbes": [],
        "Treatment": "Textile Recycling",
        "Temperature": "N/A",
        "Moisture": "N/A",
        "Decomposition": "Varies",
        "Methane": "None",
        "Compost": "No"
    },

    "Miscellaneous Trash": {
        "Category": "Mixed Waste",
        "Microbes": [],
        "Treatment": "Manual Segregation",
        "Temperature": "N/A",
        "Moisture": "N/A",
        "Decomposition": "Unknown",
        "Methane": "Unknown",
        "Compost": "No"
    }
}


# ============================================================
# Get Bioinformatics Report
# ============================================================

def get_bioinformatics_report(waste_type: str) -> Dict[str, Any]:
    """
    Returns bioinformatics information for the predicted waste type.

    Parameters
    ----------
    waste_type : str
        Predicted waste category.

    Returns
    -------
    dict
        Bioinformatics report containing treatment, microbes,
        decomposition information, and compost suitability.
    """

    return BIO_DATABASE.get(
        waste_type,
        {
            "Category": "Unknown",
            "Microbes": [],
            "Treatment": "Unknown",
            "Temperature": "N/A",
            "Moisture": "N/A",
            "Decomposition": "Unknown",
            "Methane": "Unknown",
            "Compost": "Unknown"
        }
    )