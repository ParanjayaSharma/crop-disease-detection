"""
Human-readable info shown alongside each prediction in the UI.
Keyed by the exact strings in config.CLASS_NAMES.

Feel free to edit these — they are general agronomy notes, not a substitute
for a certified agronomist's diagnosis.
"""

DISEASE_INFO = {
    "Paddy__blast": {
        "crop": "Paddy (Rice)",
        "is_healthy": False,
        "description": "Rice blast, caused by the fungus Magnaporthe oryzae. Produces diamond-shaped, "
                        "grey-centered lesions with brown margins on leaves, and can also affect the "
                        "neck and collar of the plant.",
        "recommendation": "Avoid excess nitrogen, improve field drainage, remove infected residue, "
                           "and use a fungicide labelled for rice blast if the infestation is spreading.",
    },
    "Paddy__healthy": {
        "crop": "Paddy (Rice)",
        "is_healthy": True,
        "description": "No visible signs of disease, pest damage, or nutrient stress detected on this leaf.",
        "recommendation": "Continue routine monitoring and maintain current irrigation and fertilization schedule.",
    },
    "Paddy__insect": {
        "crop": "Paddy (Rice)",
        "is_healthy": False,
        "description": "Leaf damage consistent with insect feeding (e.g. leaf folder, stem borer, or "
                        "planthopper activity) rather than a fungal or viral pathogen.",
        "recommendation": "Inspect for the specific pest present, encourage natural predators, and apply "
                           "an appropriate, locally-recommended insecticide only if the population is above threshold.",
    },
    "Paddy__stripes": {
        "crop": "Paddy (Rice)",
        "is_healthy": False,
        "description": "Striped lesions along the leaf, typically associated with bacterial leaf streak "
                        "or a similar stripe-pattern bacterial infection.",
        "recommendation": "Use disease-free seed, avoid overhead irrigation that splashes water between "
                           "plants, and rotate with a non-host crop where possible.",
    },
    "Paddy__tungro": {
        "crop": "Paddy (Rice)",
        "is_healthy": False,
        "description": "Rice tungro, a viral disease spread by green leafhoppers. Causes yellow-orange "
                        "discoloration and stunted growth.",
        "recommendation": "Control the leafhopper vector, remove and destroy infected plants early, and "
                           "use tungro-resistant varieties in future plantings.",
    },
    "Sugarcane__BacterialBlights": {
        "crop": "Sugarcane",
        "is_healthy": False,
        "description": "Bacterial blight produces water-soaked streaks that turn brown along the leaf, "
                        "sometimes with a yellow halo.",
        "recommendation": "Plant certified disease-free sets, avoid working in fields when leaves are wet, "
                           "and remove heavily infected stalks.",
    },
    "Sugarcane__Healthy": {
        "crop": "Sugarcane",
        "is_healthy": True,
        "description": "No visible signs of disease, pest damage, or nutrient stress detected on this leaf.",
        "recommendation": "Continue routine monitoring and maintain current irrigation and fertilization schedule.",
    },
    "Sugarcane__Mosaic": {
        "crop": "Sugarcane",
        "is_healthy": False,
        "description": "A viral disease causing irregular light and dark green mosaic patterns on the leaf "
                        "blade, often reducing yield.",
        "recommendation": "Use virus-free planting material, control aphid vectors, and remove infected "
                           "stools promptly.",
    },
    "Sugarcane__RedRot": {
        "crop": "Sugarcane",
        "is_healthy": False,
        "description": "Red rot (Colletotrichum falcatum) reddens the internal stalk tissue and can cause "
                        "leaves to wilt and dry from the tip downward.",
        "recommendation": "Rogue and destroy infected clumps, avoid waterlogging, and use resistant "
                           "varieties with hot-water-treated setts for new planting.",
    },
    "Sugarcane__Rust": {
        "crop": "Sugarcane",
        "is_healthy": False,
        "description": "Rust appears as small, elongated orange-brown pustules on the leaf surface.",
        "recommendation": "Improve field ventilation/spacing, remove heavily infected lower leaves, and "
                           "apply a rust-labelled fungicide if pustules are spreading rapidly.",
    },
    "Sugarcane__Yellow": {
        "crop": "Sugarcane",
        "is_healthy": False,
        "description": "Yellow leaf disease causes a characteristic yellowing of the midrib that spreads "
                        "into the leaf blade, often linked to a virus transmitted by aphids.",
        "recommendation": "Control aphid populations, use disease-free planting material, and remove "
                           "severely affected stools.",
    },
    "Wheat__Aphid": {
        "crop": "Wheat",
        "is_healthy": False,
        "description": "Signs of aphid infestation — sap-sucking insects that cluster on leaves and stems "
                        "and can transmit viruses.",
        "recommendation": "Monitor population thresholds, encourage natural predators (ladybirds, "
                           "parasitic wasps), and use an approved insecticide only if needed.",
    },
    "Wheat__Black Rust": {
        "crop": "Wheat",
        "is_healthy": False,
        "description": "Black/stem rust (Puccinia graminis) produces dark, elongated pustules mainly on "
                        "the stem and leaf sheath.",
        "recommendation": "Plant resistant varieties, remove volunteer wheat plants, and apply a "
                           "rust-labelled fungicide at the first sign of pustules.",
    },
    "Wheat__Brown Rust": {
        "crop": "Wheat",
        "is_healthy": False,
        "description": "Brown/leaf rust (Puccinia triticina) causes small, round, orange-brown pustules "
                        "scattered over the leaf blade.",
        "recommendation": "Use resistant varieties where available, monitor regularly during humid "
                           "weather, and treat early with a labelled fungicide if spreading.",
    },
    "Wheat__Healthy": {
        "crop": "Wheat",
        "is_healthy": True,
        "description": "No visible signs of disease, pest damage, or nutrient stress detected on this leaf.",
        "recommendation": "Continue routine monitoring and maintain current irrigation and fertilization schedule.",
    },
    "Wheat__Mite": {
        "crop": "Wheat",
        "is_healthy": False,
        "description": "Stippled, bronzed, or streaked leaf damage consistent with mite feeding.",
        "recommendation": "Check the underside of leaves for mites, avoid drought stress which favors "
                           "mite outbreaks, and use a miticide only if populations are economically damaging.",
    },
    "Wheat__Yellow Rust": {
        "crop": "Wheat",
        "is_healthy": False,
        "description": "Yellow/stripe rust (Puccinia striiformis) forms bright yellow pustules arranged "
                        "in stripes running along the leaf veins.",
        "recommendation": "Scout fields regularly in cool, humid conditions, plant resistant varieties, "
                           "and apply a rust-labelled fungicide promptly if detected.",
    },
}


def get_info(class_name: str) -> dict:
    """Return info for a class, with a safe fallback if a name isn't found."""
    return DISEASE_INFO.get(
        class_name,
        {
            "crop": "Unknown",
            "is_healthy": False,
            "description": "No additional information available for this class.",
            "recommendation": "Consult a local agronomist for further guidance.",
        },
    )
