
from datetime import datetime


def generate_multimodal_report(
    image_result,
    text_result
):

    report = {
        "project": "MedVision AI 4.0",
        "timestamp": datetime.now().isoformat(),

        "image_analysis": image_result,

        "text_analysis": text_result,

        "integration": {
            "image_available": image_result is not None,
            "text_available": text_result is not None,
            "processing_mode": (
                "Multimodal"
                if image_result and text_result
                else "Single modality"
            )
        },

        "disclaimer": (
            "Educational demonstration only. "
            "No medical diagnosis is generated."
        )
    }

    return report
