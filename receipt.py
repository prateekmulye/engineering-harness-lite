"""Local classification only; does not prove evidence authenticity or enforce release."""
def classify(candidate, revision, required, rows):
    required = tuple(required)
    if not required or len(set(required)) != len(required) or not candidate or not revision:
        raise ValueError("Specify a candidate, revision, and unique required criteria")
    result = {}
    for criterion in required:
        matches = [r for r in rows if (r.get("candidate"), r.get("revision"), r.get("criterion")) == (candidate, revision, criterion)]
        if len(matches) != 1 or matches[0].get("executed") is not True or not matches[0].get("evidence"):
            result[criterion] = "unverified"
        else:
            outcome = matches[0].get("outcome")
            result[criterion] = outcome if outcome in ("pass", "fail") else "unverified"
    return result

