import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# TIÊU ĐỀ
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng điểm và thống kê kết quả học tập")

# 1. TẠO DỮ LIỆU
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà",
               "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [9, 8, 7, 9, 8, 6, 10, 7, 8, 9.5],
    "Giua_ky": [8, 7.5, 6, 9, 7, 5, 8.5, 6.5, 8, 9],
    "Cuoi_ky": [8.5, 8, 6.5, 9.5, 7.5, 4.5, 9, 6, 7, 10]
}

df = pd.DataFrame(data)

# 2. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 3. XẾP LOẠI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. HIỂN THỊ BẢNG ĐIỂM
st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 5. THỐNG KÊ
diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

st.subheader("2. Thống kê kết quả học tập")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Điểm trung bình", round(diem_tb, 2))
c2.metric("Điểm cao nhất", sv_cao["Tong_ket"])
c3.metric("Điểm thấp nhất", sv_thap["Tong_ket"])
c4.metric("Số sinh viên đạt", so_dat)

st.write("Sinh viên cao nhất:", sv_cao["Ho_ten"])
st.write("Sinh viên thấp nhất:", sv_thap["Ho_ten"])

# 6. CHỌN SINH VIÊN
st.subheader("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn một sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("### Kết quả học tập:", ten_sv)

st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 7. BIỂU ĐỒ
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")

ax.set_xlim(0, 10)
ax.invert_yaxis()

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 8. THÔNG TIN NGƯỜI TẠO
st.markdown("---")

st.caption("Người tạo ứng dụng: THAY_TEN_CUA_BAN")
st.caption("MSSV: THAY_MSSV_CUA_BAN")
