import os
from itertools import combinations
import pandas as pd
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extracts and cleans text content from a PDF file."""
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
    except Exception as e:
        print(f"Error reading {os.path.basename(pdf_path)}: {e}")
    return text.strip()


def categorize_similarity(score_pct: float) -> str:
    """Categorizes similarity percentage into defined tiers."""
    if score_pct < 10.0:
        return "< 10%"
    elif 10.0 <= score_pct < 20.0:
        return "10-20%"
    elif 20.0 <= score_pct <= 40.0:
        return "20-40%"
    else:
        return "> 40% (HIGH)"


def batch_compare_pdfs(
    folder_path: str, output_csv: str = "pdf_similarity_report.csv"
):
    """Scans directory, compares all PDF pairs, categorizes similarity,

    and saves a comprehensive CSV report.
    """
    # 1. Gather all PDF files
    pdf_paths = [
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if f.lower().endswith(".pdf")
    ]
    file_names = [os.path.basename(p) for p in pdf_paths]
    total_files = len(pdf_paths)

    if total_files < 2:
        print("Need at least 2 PDF files to perform comparison.")
        return

    total_pairs = (total_files * (total_files - 1)) // 2
    print(
        f"Found {total_files} PDF files. Total unique pairs to compare: {total_pairs}"
    )

    # 2. Extract text from all files
    print("\n[Step 1/3] Extracting text from PDFs...")
    documents = []
    valid_file_names = []

    for path, name in zip(pdf_paths, file_names):
        text = extract_text_from_pdf(path)
        if text:  # Only include PDFs with extractable text
            documents.append(text)
            valid_file_names.append(name)
        else:
            print(f"Warning: Skipping empty/unreadable file '{name}'")

    # 3. Compute TF-IDF Matrix & Cosine Similarity Matrix
    print("\n[Step 2/3] Computing pairwise similarities...")
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)
    sim_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

    # 4. Process and Categorize All Pairwise Combinations
    print("\n[Step 3/3] Categorizing similarity tiers...")
    results = []
    level_counts = {
        "< 10%": 0,
        "10-20%": 0,
        "20-40%": 0,
        "> 40% (HIGH)": 0,
    }

    n = len(valid_file_names)
    for i, j in combinations(range(n), 2):
        file1 = valid_file_names[i]
        file2 = valid_file_names[j]
        score_pct = float(sim_matrix[i][j]) * 100
        category = categorize_similarity(score_pct)

        level_counts[category] += 1

        results.append(
            {
                "File 1": file1,
                "File 2": file2,
                "Similarity Score (%)": round(score_pct, 2),
                "Category": category,
            }
        )

    # 5. Convert to Dataframe and Export
    df_results = pd.DataFrame(results)
    # Sort by highest similarity first
    df_results = df_results.sort_values(
        by="Similarity Score (%)", ascending=False
    )
    df_results.to_csv(output_csv, index=False)

    # 6. Display Summary Breakdown
    print("\n" + "=" * 60)
    print("COMPARISON SUMMARY BREAKDOWN")
    print("=" * 60)
    print(f"Total Files Processed  : {n}")
    print(f"Total Pairs Compared   : {len(results)}")
    print("-" * 60)
    print(f"  • Category < 10%       : {level_counts['< 10%']} pairs")
    print(f"  • Category 10-20%      : {level_counts['10-20%']} pairs")
    print(f"  • Category 20-40%      : {level_counts['20-40%']} pairs")
    print(f"  • Category > 40%       : {level_counts['> 40% (HIGH)']} pairs")
    print("=" * 60)
    print(f"Full detailed report saved to: '{output_csv}'\n")

    # Display top high-similarity pairs directly in console
    high_sim = df_results[df_results["Similarity Score (%)"] > 40.0]
    if not high_sim.empty:
        print(f"FLAGGED PAIRS (> 40% Similarity): {len(high_sim)}")
        print(high_sim.to_string(index=False))


# --- Run Script ---
if __name__ == "__main__":
    # Change folder path to point to your PDFs directory
    PDF_FOLDER_PATH = "."

    if os.path.exists(PDF_FOLDER_PATH):
        batch_compare_pdfs(PDF_FOLDER_PATH)
    else:
        print(f"Directory '{PDF_FOLDER_PATH}' not found. Please set a valid path.")