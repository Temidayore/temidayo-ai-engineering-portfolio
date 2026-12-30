import streamlit as st, io
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
st.set_page_config(page_title="Document Assistant",page_icon="📚",layout="wide")
st.title("📚 Document Q&A Assistant")
st.write("Upload a PDF or text file, then retrieve relevant passages for a question.")
file=st.file_uploader("Upload PDF or TXT",type=["pdf","txt"])
question=st.text_input("Question about the document")
if file:
 try:
  raw="\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(file.getvalue())).pages) if file.name.lower().endswith(".pdf") else file.getvalue().decode("utf-8",errors="replace")
  chunks=[raw[i:i+1000] for i in range(0,len(raw),800) if raw[i:i+1000].strip()]
  st.caption("Extracted "+format(len(raw),",")+" characters into "+str(len(chunks))+" chunks.")
  if question and chunks:
   v=TfidfVectorizer(stop_words="english"); mat=v.fit_transform(chunks+[question]); scores=cosine_similarity(mat[-1],mat[:-1]).ravel()
   for i in scores.argsort()[::-1][:3]:
    st.markdown("**Relevance score: "+format(scores[i],".3f")+"**"); st.write(chunks[i])
 except Exception as e: st.error("Could not read document: "+str(e))
else: st.info("Upload a document to begin.")
st.caption("Lightweight TF-IDF retrieval demo; not a production secure RAG system.")
