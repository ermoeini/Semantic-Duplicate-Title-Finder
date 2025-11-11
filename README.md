# 🔗 Persian Semantic Internal Linking & Duplicate Content Finder

This Streamlit application analyzes website pages from sitemap URLs, extracts page titles, generates text embeddings using the `openai/text-embedding-3-small` model (via OpenRouter API), and calculates semantic similarity between pages.

It provides two main SEO use cases:

### 1) **Semantic Internal Linking Suggestions**
The app finds conceptually related pages so you can create meaningful internal links for better:
- Crawl efficiency
- Topical authority
- Search ranking signals

### 2) **Duplicate / Overlapping Content Detection**
Pages that target the same intent (even with different titles) are detected using cosine similarity.  
This helps identify:
- Duplicate content
- Cannibalization cases
- Pages that should be merged or redirected

---

## 🚀 Features

| Feature | Description |
|--------|-------------|
| Sitemap Import | Enter multiple sitemap URLs |
| Automatic Title Extraction | Fetches `<title>` from each page |
| Embedding Model | Uses `openai/text-embedding-3-small` from OpenRouter |
| Semantic Similarity | Computes cosine similarity between all pages |
| Internal Linking Suggestions | Shows which pages should link together |
| Duplicate Detection | Adjustable similarity threshold slider |
| Persian Language Support | Titles in Farsi work correctly |

---

## 🛠️ Installation

### 1. Clone the repo or download the script

### 2. Install dependencies
```bash
pip install -r requirements.txt
3. Add your OpenRouter API key
Inside the Streamlit script, replace:

python
Copy code
OPENROUTER_API_KEY = "YOUR_OPENROUTER_KEY"
Create your key at:
https://openrouter.ai/settings/keys

▶️ Run The App
bash
Copy code
streamlit run streamlit_app.py
📝 How to Use
Paste one or more sitemap URLs into the input box.

Click Process.

Wait for:

URLs to load

Titles to be fetched

Embeddings to be generated

Use the similarity threshold slider to tune duplicate detection.

Review:

Internal Linking Suggestions Table

Duplicate Content Table

✅ Example Output
Page Title	Page URL	Suggested Internal Link Targets
آموزش خرید بیت کوین	/buy-bitcoin	خرید تتر → /buy-usdt
بهترین صرافی بیت کوین → /best-exchange

🧠 Notes
If you want even stronger semantic detection, we can switch to text-embedding-3-large.

If you want to cluster content into topic groups, we can add k-means / hdbscan.

🤝 Contributing
Pull requests are welcome.
For major changes, please open an issue first to discuss your ideas.