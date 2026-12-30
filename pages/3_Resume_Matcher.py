import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
st.set_page_config(page_title="Resume Matcher",page_icon="🧾",layout="wide")
st.title("🧾 Resume-to-Job Matcher")
resume=st.text_area("Paste resume text",height=220)
job=st.text_area("Paste job description",height=220)
if st.button("Analyse match",type="primary"):
 if not resume.strip() or not job.strip(): st.warning("Enter both texts to compare.")
 else:
  v=TfidfVectorizer(stop_words="english"); m=v.fit_transform([resume,job])
  score=float(cosine_similarity(m[0],m[1])[0,0])
  st.metric("Text similarity",f"{score:.1%}")
  skills=["python","javascript","typescript","sql","machine learning","api","streamlit","scikit-learn","pandas","cloud","docker","react"]
  present=[s for s in skills if s in resume.lower() and s in job.lower()]
  st.write("Shared terms:",", ".join(present) if present else "No shared terms from sample list.")
  st.caption("Similarity is a rough text signal, not a hiring score.")
