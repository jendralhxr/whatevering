import os
from itertools import combinations
import networkx as nx
import pandas as pd
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extracts text content from a PDF file."""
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


def batch_compare_and_group_pdfs(
    folder_path: str,
    output_pairs_csv: str = "pdf_pairwise_report.csv",
    output_groups_csv: str = "pdf_similarity_groups.csv",
    group_threshold: float = 20.0,  # Minimum similarity % to link two files into the same group
):
    """Scans directory, compares all PDF pairs, categorizes similarity,

    groups similar files together using graph clustering, and saves CSV reports.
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
    print("\n[Step 1/4] Extracting text from PDFs...")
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
    print("\n[Step 2/4] Computing pairwise similarities...")
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)
    sim_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

    # 4. Pairwise Data Collection & Graph Construction for Grouping
    print(
        f"\n[Step 3/4] Categorizing pairs & grouping files (Threshold >= {group_threshold}%)..."
    )
    results = []
    level_counts = {
        "< 10%": 0,
        "10-20%": 0,
        "20-40%": 0,
        "> 40% (HIGH)": 0,
    }

    # Initialize graph for similarity clustering
    G = nx.Graph()
    G.add_nodes_from(valid_file_names)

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

        # Add graph edge if similarity meets or exceeds the grouping threshold
        if score_pct >= group_threshold:
            G.add_edge(file1, file2, weight=score_pct)

    # 5. Extract Groups (Connected Components in Graph)
    print("\n[Step 4/4] Generating Group Summaries...")
    connected_components = list(nx.connected_components(G))

    group_data = []
    group_id = 1

    # Filter for groups with 2 or more files
    multi_file_groups = [
        comp for comp in connected_components if len(comp) > 1
    ]

    for comp in multi_file_groups:
        file_list = sorted(list(comp))

        # Calculate average similarity score within this group
        sub_scores = []
        for f1, f2 in combinations(file_list, 2):
            i = valid_file_names.index(f1)
            j = valid_file_names.index(f2)
            sub_scores.append(float(sim_matrix[i][j]) * 100)

        avg_group_sim = sum(sub_scores) / len(sub_scores) if sub_scores else 0.0

        group_data.append(
            {
                "Group ID": f"Group {group_id}",
                "Group Size": len(file_list),
                "Avg Similarity (%)": round(avg_group_sim, 2),
                "Files": ", ".join(file_list),
            }
        )
        group_id += 1

    # 6. Save Outputs to CSV
    df_pairs = pd.DataFrame(results).sort_values(
        by="Similarity Score (%)", ascending=False
    )
    df_pairs.to_csv(output_pairs_csv, index=False)

    df_groups = pd.DataFrame(group_data)
    if not df_groups.empty:
        df_groups = df_groups.sort_values(
            by="Avg Similarity (%)", ascending=False
        )
        df_groups.to_csv(output_groups_csv, index=False)

    # 7. Print Console Summary
    print("\n" + "=" * 70)
    print("SIMILARITY PAIRWISE BREAKDOWN")
    print("=" * 70)
    print(f"Total Files Processed  : {n}")
    print(f"Total Pairs Compared   : {len(results)}")
    print(f"  • < 10%             : {level_counts['< 10%']} pairs")
    print(f"  • 10-20%            : {level_counts['10-20%']} pairs")
    print(f"  • 20-40%            : {level_counts['20-40%']} pairs")
    print(f"  • > 40% (HIGH)      : {level_counts['> 40% (HIGH)']} pairs")

    print("\n" + "=" * 70)
    print(
        f"SIMILAR FILE GROUPS (Linked at >={group_threshold}% Similarity)"
    )
    print("=" * 70)

    if group_data:
        for idx, row in df_groups.iterrows():
            print(
                f"\n📁 [{row['Group ID']}] ({row['Group Size']} files) - Avg Match: {row['Avg Similarity (%)']}%"
            )
            files = row["Files"].split(", ")
            for f in files:
                print(f"    - {f}")
    else:
        print(
            f"No groups formed. No PDF pairs matched above {group_threshold}% threshold."
        )

    print("\n" + "=" * 70)
    print(f"Detailed reports saved:")
    print(f"  1. Group Summary Report : '{output_groups_csv}'")
    print(f"  2. Full Pairwise Report  : '{output_pairs_csv}'\n")


# --- Run Script ---
if __name__ == "__main__":
    PDF_FOLDER_PATH = "."

    # Set threshold to decide which files belong to the same group
    # Default = 20.0 (Files with >= 20% similarity get grouped together)
    GROUP_LINK_THRESHOLD = 20.0

    if os.path.exists(PDF_FOLDER_PATH):
        batch_compare_and_group_pdfs(
            PDF_FOLDER_PATH, group_threshold=GROUP_LINK_THRESHOLD
        )
    else:
        print(f"Directory '{PDF_FOLDER_PATH}' not found. Please set a valid path.")