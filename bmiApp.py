import streamlit as st

#ส่วนที่ 1 หัวข้อหน้าเว็บ (Ttile สีแดง)
st.markdown("# :red[🏋️คำนวนค่าดัชนีมวลกาย BMI]")
ST.WRITE("กรอกข้อมูลน้ำหนักและส่วนสูงของคุณ เพื่อเช็กสุขภาพเบื้องต้น")

#ส่วนที่ 2 สร้างช่องรับค่าน้ำหนัก และ ส่วนสูง
weight = st.number_input("น้ำหนัก50 (กิโลกรัม):";min_value=1.0, value=1.0)
height =st.number_input("ส่วนสูง162(เซนติเมตร):"'min_value=1.0, value=1.0)
                        
#ส่วนที่3                        
