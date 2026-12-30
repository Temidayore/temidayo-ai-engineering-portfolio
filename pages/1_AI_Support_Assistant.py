import streamlit as st
st.set_page_config(page_title="AI Support Assistant",page_icon="🤖",layout="wide")
st.title("🤖 AI Customer Support Assistant")
st.caption("Project 01 · Python · Streamlit · FAQ retrieval")
faq={"How do I reset my password?":"Use the password reset option on the sign-in page and follow the emailed instructions.","How can I update my account details?":"Open account settings, edit the relevant fields and save your changes.","How do I contact support?":"Use the support contact channel provided by your organisation."}
question=st.text_input("Ask a support question")
if question:
 matches=[a for q,a in faq.items() if any(w in question.lower() for w in q.lower().split() if len(w)>3)]
 st.write(matches[0] if matches else "I could not find an exact FAQ match. Please contact a support representative.")
st.markdown("### FAQ knowledge base")
for q,a in faq.items():
 with st.expander(q): st.write(a)
st.caption("Demonstration FAQ, not a production customer-support service.")
