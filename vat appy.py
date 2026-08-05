import streamlit asst
st.header(f"• ภาษีมูลค่าเพิ่ม (VAT 7%): **{vat:.2f}** บาท"
          price = st.number_input("กรอกราคาสินค้า (บาท):", value=0.0)

vat = price * 0.07
net_price = price - vat
st.header(f"• ภาษีมูลค่าเพิ่ม (VAT 7%): **{vat:.2f}** บาท")
st.title("🛒แอปพลิเคชั่นคำนวณราคาสินค้ารวม VAT 7%")
st.divider()
st.write("นางสาวพถกษา คูหาเรืองรอง เลขที่ 5  ม.4/4")
