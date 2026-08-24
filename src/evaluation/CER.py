from rapidfuzz.distance import Levenshtein


def character_error_rate(
    ground_truth: str,
    prediction: str,
) -> float:
    """
    Calculate Character Error Rate (CER).

    CER = Levenshtein distance / number of characters
          in the ground truth.
    """

    if not ground_truth:
        return 0.0 if not prediction else 1.0

    distance = Levenshtein.distance(
        ground_truth,
        prediction,
    )

    return distance / len(ground_truth)


def calculate_cer(
    ground_truth: str,
    prediction: str,
) -> dict:

    distance = Levenshtein.distance(
        ground_truth,
        prediction,
    )

    operations = Levenshtein.editops(
        ground_truth,
        prediction,
    )

    substitutions = sum(
        operation.tag == "replace"
        for operation in operations
    )

    deletions = sum(
        operation.tag == "delete"
        for operation in operations
    )

    insertions = sum(
        operation.tag == "insert"
        for operation in operations
    )

    num_chars = len(ground_truth)

    cer = (
        distance / num_chars
        if num_chars > 0
        else 0.0
    )

    return {
        "cer": cer,
        "edit_distance": distance,
        "substitutions": substitutions,
        "deletions": deletions,
        "insertions": insertions,
        "ground_truth_chars": num_chars,
        "prediction_chars": len(prediction),
    }