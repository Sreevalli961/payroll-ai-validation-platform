def run(qa_result):

    return {
        "passed": len(qa_result["issues"]) == 0,
        "confidence": 0.95,
        "failed_checks": qa_result["issues"],
        "recommended_action": (
            "approve"
            if len(qa_result["issues"]) == 0
            else "escalate"
        )
    }