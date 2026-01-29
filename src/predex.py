def explain_prediction(text, keywords):
    explanations = []
    sentences = text.split(". ")

    for sent in sentences:
        if any(keyword in sent.lower() for keyword in keywords):
            explanations.append(sent)

    return explanations
