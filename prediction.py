def predict(glucose, haemoglobin, cholesterol):

    risks = []

    if glucose > 140:
        risks.append("High Diabetes Risk")

    if cholesterol > 240:
        risks.append("High Heart Disease Risk")

    if haemoglobin < 12:
        risks.append("Possible Anemia")

    if len(risks) == 0:
        return "Healthy"

    return ", ".join(risks)