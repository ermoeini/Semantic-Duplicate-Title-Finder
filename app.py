import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
from openai import OpenAI

# --- CONFIG ---
OPENROUTER_API_KEY = "YOUR_OPENROUTER_KEY"
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=OPENROUTER_API_KEY)

st.title("🔗 Persian Semantic Internal Linking & Duplicate Content Finder")

sitemaps_input = st.text_area("Enter Sitemap URLs (one per line):")

similarity_threshold = st.slider(
    "Duplicate Detection Similarity Threshold",
    min_value=0.50,
    max_value=0.99,
    value=0.85,
    step=0.01,
)

# ---------------------- FUNCTIONS ----------------------
def fetch_urls_from_sitemap(sitemap_url):
    r = requests.get(sitemap_url)
    soup = BeautifulSoup(r.text, "xml")
    loc_tags = soup.find_all("loc")
    return [tag.text.strip() for tag in loc_tags]

def fetch_title(url):
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")
        return soup.title.string.strip() if soup.title else None
    except:
        return None

def get_embedding(text):
    response = client.embeddings.create(
        model="openai/text-embedding-3-small",
        input=text
    )
    return np.array(response.data[0].embedding)


# ---------------------- PROCESS BUTTON ----------------------
if st.button("Process"):
    sitemap_urls = [x.strip() for x in sitemaps_input.split("\n") if x.strip()]
    all_urls = []

    st.write("📥 Fetching URLs from Sitemap(s)...")
    for sitemap in sitemap_urls:
        all_urls.extend(fetch_urls_from_sitemap(sitemap))

    st.write(f"Found **{len(all_urls)} URLs**.")

    st.write("🔍 Extracting Page Titles...")
    titles = []
    progress_extract = st.progress(0)

    for i, url in enumerate(all_urls):
        title = fetch_title(url)
        if title:
            titles.append((url, title))
        progress_extract.progress((i + 1) / len(all_urls))

    df = pd.DataFrame(titles, columns=["url", "title"])
    st.write("✅ Titles Extracted")
    st.dataframe(df)

    st.write("🧠 Generating Embeddings...")
    progress_embed = st.progress(0)
    embeddings = []

    for i, title in enumerate(df['title']):
        embeddings.append(get_embedding(title))
        progress_embed.progress((i + 1) / len(df))

    df["embedding"] = embeddings

    st.write("📏 Calculating Similarity Matrix...")
    embedding_matrix = np.vstack(df["embedding"].to_numpy())
    similarity = np.dot(embedding_matrix, embedding_matrix.T)
    norms = np.linalg.norm(embedding_matrix, axis=1)
    similarity = similarity / np.outer(norms, norms)

    # Save to session state so slider updates keep results
    st.session_state["df"] = df
    st.session_state["similarity"] = similarity

    st.success("✅ Processing Done! Now adjust the similarity slider if needed.")


# ---------------------- DISPLAY RESULTS AFTER PROCESS ----------------------
if "df" in st.session_state:

    df = st.session_state["df"]
    similarity = st.session_state["similarity"]

    # Internal Linking Suggestions
    st.subheader("1) 📌 **Semantic Internal Linking Suggestions**")

    linking_data = []
    for i in range(len(df)):
        similar_indices = np.argsort(-similarity[i])[1:6]
        suggestions = [
            f"{df.iloc[j]['title']} → {df.iloc[j]['url']}"
            for j in similar_indices
        ]
        linking_data.append([df.iloc[i]["title"], df.iloc[i]["url"], suggestions])

    linking_df = pd.DataFrame(linking_data, columns=["Page Title", "Page URL", "Suggested Pages to Link To"])
    st.dataframe(linking_df)

    # Duplicate / Overlap Detection
    st.subheader("2) ⚠️ **Duplicate / Overlapping Content**")

    duplicates = []
    for i in range(len(df)):
        for j in range(i+1, len(df)):
            if similarity[i, j] >= similarity_threshold:
                duplicates.append([
                    df.iloc[i]["title"],
                    df.iloc[i]["url"],
                    df.iloc[j]["title"],
                    df.iloc[j]["url"],
                    round(float(similarity[i, j]), 3)
                ])

    dup_df = pd.DataFrame(duplicates, columns=["Title 1", "URL 1", "Title 2", "URL 2", "Similarity"])

    if len(dup_df) == 0:
        st.info("✅ No duplicates found at this similarity threshold.")
    else:
        st.dataframe(dup_df)
