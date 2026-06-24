import streamlit as st
import os

# إعدادات عنوان الصفحة
st.set_page_config(page_title="Batta Surprise 💖", page_icon="🎵")

# شاشة القفل بكلمة السر
st.title("🔐 شاشة القفل الخاصة بالمفاجأة")
password = st.text_input("أدخل كلمة السر لفتح الهدية:", type="password")

# كلمة السر هي 862008
if password.lower() == "862008":
    st.balloons() # تأثير بالونات احتفالية
    st.success("تم فتح الهدية بنجاح! 🎉")
    
    st.header("🎵 غنوة وصور - هدية مميزة")
    st.write("حبيت أعمل هدية جديدة وعايزين نملاها صورنا بقى! 😍")
    
    # تشغيل الأغنية لو موجودة
    # تشغيل الأغنية لو موجودة (سواء mp3 أو mp4)
    if os.path.exists("batta.mp3"):
        st.audio("batta.mp3")
    elif os.path.exists("batta.mp4"):
        st.audio("batta.mp4")
    else:
        st.warning("⚠️ ملف الأغنية غير موجود أو اسمه غير صحيح!")
    
    # عرض صورك أنت وبطة جنباً إلى جنب
    st.write("### 📸 ألبوم صورنا المميزة:")
    
    # مصفوفة تحتوي على أسماء الـ 10 صور المضافة في الفولدر
    images = [f"dance{i}.jpeg" for i in range(1, 11)]
    
    # عرض الصور في شكل شبكة (كل سطر فيه صورتين)
    for i in range(0, len(images), 2):
        col1, col2 = st.columns(2)
        with col1:
            if os.path.exists(images[i]):
                st.image(images[i], use_container_width=True)
        with col2:
            if i + 1 < len(images) and os.path.exists(images[i+1]):
                st.image(images[i+1], use_container_width=True)