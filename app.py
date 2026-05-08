import streamlit as st
import pandas as pd
import plotly.express as px

# 1. إعدادات العنوان والمظهر
st.set_page_config(page_title="مختبر نيوتن الثاني", layout="wide")
st.title("🍎 محاكاة قانون نيوتن الثاني الذكي")
st.markdown("---")

# 2. القائمة الجانبية للمدخلات
st.sidebar.header("إعدادات التجربة")
mass = st.sidebar.slider("الكتلة (kg)", 1.0, 50.0, 5.0)
force = st.sidebar.slider("القوة (N)", 0.0, 200.0, 50.0)

# 3. الحسابات الفيزيائية
# القانون: F = m * a  ==> a = F / m
acceleration = force / mass

# 4. عرض النتائج بشكل جذاب
col1, col2 = st.columns(2)

with col1:
    st.header("📊 النتائج الحسابية")
    st.metric(label="التسارع الناتج (a)", value=f"{acceleration:.2f} m/s²")
    st.write(f"بناءً على قانون نيوتن الثاني، القوة {force} نيوتن المحركة لكتلة {mass} كجم تنتج تسارعاً مقداره {acceleration:.2f}.")

with col2:
    st.header("💡 شرح الـ AI للقانون")
    if acceleration > 10:
        st.success("تسارع عالٍ! القوة تغلب الكتلة بشكل كبير.")
    elif acceleration < 2:
        st.warning("تسارع بطيء. الكتلة كبيرة جداً مقارنة بالقوة.")
    else:
        st.info("تسارع معتدل.")

# 5. رسم بياني تفاعلي (يوضح العلاقة)
st.markdown("---")
st.subheader("📈 الرسم البياني للعلاقة")
# إنشاء بيانات افتراضية للرسم
df = pd.DataFrame({
    'الزمن (s)': range(11),
    'السرعة (m/s)': [acceleration * t for t in range(11)]
})
fig = px.line(df, x='الزمن (s)', y='السرعة (m/s)', title="تزايد السرعة مع الزمن (التسارع)")
st.plotly_chart(fig)