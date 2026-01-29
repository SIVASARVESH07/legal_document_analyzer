def split_into_paragraphs(text):
    return text.split(". ")

def retrieve_paragraphs(paragraphs, query):
    results = []
    for para in paragraphs:
        if query.lower() in para.lower():
            results.append(para)
    return results
