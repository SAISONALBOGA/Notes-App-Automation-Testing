
# Checks whether an error looks temporary and is suitable for rerun.

class DecisionRerun:
    """
    Decision-based rerun helper.
    This class identifies temporary failures where rerun is useful.
    """

    TEMPORARY_FAILURE_KEYWORDS = [
        "timeout",
        "stale element",
        "element click intercepted",
        "element not interactable",
        "connection",
        "temporarily unavailable"
    ]

    @staticmethod
    def should_rerun(error_message):
        error_message = str(error_message).lower()

        return any(
            keyword in error_message
            for keyword in DecisionRerun.TEMPORARY_FAILURE_KEYWORDS
        )