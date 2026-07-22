import streamlit as st
/mount/src/my-first-app/convertYear.py", line 2
st.title(“แอปพลิเคชั่นแปลงปี พ.ศ. เป็น ค.ศ.”)

bh_year=st.number_input(" กรอกปี พ.ศ. ที่ต้องแปลง",value=2569)
ce_year=bh_year-543
st.header(f”ปี  ค.ศ. คือ :{ce_year}”)
