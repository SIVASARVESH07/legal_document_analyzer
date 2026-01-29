from src.load_data import load_dataset
from src.preprocess import clean_text
from src.retrieve import split_into_paragraphs, retrieve_paragraphs
from src.legalseg import legal_segmentation
from src.predex import explain_prediction

DATASET_PATH = "legal_data/data.csv"
TEXT_COLUMN = "answer"

def main():
    print("=== Legal Document Analyzer (LegalSeg + PredEx) ===")

    # Step 1: Load dataset
    df = load_dataset(DATASET_PATH)
    if df is None:
        return

    print("Columns:", df.columns)

    # Step 2: Combine multiple legal texts
    combined_text = " ".join(df[TEXT_COLUMN].dropna().head(50))

    # Step 3: Preprocess
    cleaned_text = clean_text(combined_text)
    print("[INFO] Preprocessing completed")

    # Step 4: Paragraph segmentation
    paragraphs = split_into_paragraphs(cleaned_text)
    print("[INFO] Total paragraphs:", len(paragraphs))

    # Step 5: Retrieval
    query = "court"
    results = retrieve_paragraphs(paragraphs, query)

    print("\nQuery:", query)
    print("Retrieved paragraphs:", len(results))

    if not results:
        print("No matching paragraphs found.")
        return

    # Take top retrieved paragraph
    top_text = results[0]

    # Step 6: LegalSeg
    sections = legal_segmentation(top_text)
    print("\nLegalSeg Output:")
    print("Facts:", len(sections["facts"]))
    print("Analysis:", len(sections["analysis"]))
    print("Judgment:", len(sections["judgment"]))

    # Step 7: PredEx
    explanations = explain_prediction(
        top_text,
        keywords=["court", "held", "respondent", "petitioner"]
    )

    print("\nPredEx Explanations:")
    for exp in explanations[:3]:
        print("-", exp)

if __name__ == "__main__":
    main()
