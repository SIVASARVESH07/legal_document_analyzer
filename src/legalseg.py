def legal_segmentation(text):
    sections = {
        "facts": [],
        "analysis": [],
        "judgment": []
    }

    sentences = text.split(". ")

    for sent in sentences:
        s = sent.lower()

        if any(word in s for word in ["facts", "background", "brief facts"]):
            sections["facts"].append(sent)

        elif any(word in s for word in ["held", "ordered", "decision", "therefore"]):
            sections["judgment"].append(sent)

        else:
            sections["analysis"].append(sent)

    return sections
