import streamlit as st

from scrape import(
                    scrape_website,
                    split_dom_content,
                    clean_body_content,
                    extract_body_content,          
)
from parse import parse_with_ollama

st.title("AI lọc tin")
url = st.text_input("Nhập url của website")

if st.button("Lọc"):
    st.write("Đang lọc website")
    result = scrape_website(url)
    body_content= extract_body_content(result)
    cleaned_content = clean_body_content(body_content)

    st.session_state.dom_content = cleaned_content

    with st.expander("Xem nội dung đã lọc"):
        st.text_area("Dom Content", cleaned_content, height=300)

if "dom_content" in st.session_state:
    parse_description =st.text_area("Bạn muốn kiểm tra tin nào")

    if st.button("Enter"):
        if parse_description:
            st.write("Đang lọc")

            dom_chunks = split_dom_content(st.session_state.dom_content)
            result = parse_with_ollama(dom_chunks, parse_description)
            st.write(result)

