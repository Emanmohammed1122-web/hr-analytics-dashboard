import streamlit as st
import pandas as pd

# 1. إعدادات الصفحة (جعلناها عريضة لتناسب التوزيع الجديد)
st.set_page_config(page_title="HR Insights Dashboard", page_icon="💼", layout="wide")

# 2. العنوان الرئيسي الجذاب
st.title("💼 Workforce & HR Analytics Dashboard")
st.markdown("### *Real-time Insights into Employee Performance & Compensation*")

st.divider()

# 3. قراءة البيانات
df = pd.read_csv("HRDataset_v14.csv")

# 4. نقل المنيو لتصبح فوق مباشرة بدلاً من الجنب 🔝
st.subheader("🔍 Selection Menu")
departments = list(df['Department'].unique())
# تم إزالة كلمة sidebar ليكون الفلتر رئيسي في أعلى الصفحة
selected_dept = st.selectbox("Choose a Department:", departments)

# تصفية البيانات بناءً على الاختيار الفوقي
filtered_df = df[df['Department'] == selected_dept]

st.divider()

# 5. عرض البطاقات الرقمية (Metrics)
st.subheader(f"📊 {selected_dept} Overview")
m1, m2, m3 = st.columns(3)
m1.metric("Team Size", len(filtered_df))
m2.metric("Avg Salary", f"${int(filtered_df['Salary'].mean()):,}")
m3.metric("Engagement Level", f"{filtered_df['EngagementSurvey'].mean().round(2)} / 5")

st.divider()

# 6. الرسوم البيانية التفاعلية
st.subheader("📈 Visual Data Analysis")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.write("**Performance Score Distribution**")
    perf_data = filtered_df['PerformanceScore'].value_counts()
    st.bar_chart(perf_data)

with chart_col2:
    st.write("**Top 10 Salaries in Department**")
    salary_data = filtered_df.sort_values(by='Salary', ascending=False).head(10)
    st.bar_chart(data=salary_data, x='Employee_Name', y='Salary')

st.divider()

# 7. قائمة النجوم (Top Stars)
st.subheader("⭐ Top Stars of the Section")
top_employees = filtered_df['Employee_Name'].head(3).tolist()
for name in top_employees:
    st.success(f"👤 {name}")

st.markdown("<br><p style='text-align: center; color: gray;'>Created with 💖 | HR Analytics Project</p>", unsafe_allow_html=True)
