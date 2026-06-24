import streamlit as dict_st
import streamlit as st
import os

# إعدادات الصفحة عشان تبان مبهجة واحترافية
st.set_page_config(page_title="Batta Surprise 💖", page_icon="💖", layout="centered")

# عنوان الصفحة الرئيسي بشكل شيك
st.markdown("<h1 style='text-align: center; color: #ff4b4b;'>🔐 شاشة القفل الخاصة بالمفاجأة 🔐</h1>", unsafe_allow_html=True)

# خانة إدخال كلمة السر
password = st.text_input("أدخلي كلمة السر لفتح الهدية:", type="password")

if password == "862008":
    # رسالة نجاح وتأثير البالونات الطائرة 🎉
    st.success("🎉 تم فتح الهدية بنجاح!")
    st.balloons()
    
    st.markdown("<h2 style='text-align: center; color: #ff4b4b;'>🎵 غنوة وصور - هدية مميزة 🎵</h2>", unsafe_allow_html=True)
    st.write("<p style='text-align: center;'>احم.. دي حاجة بسيطة كده عشان الـ 10 صور بتوعنا والأغنية يشتغلوا مع بعض! ❤️</p>", unsafe_allow_html=True)
    
    # تشغيل الأغنية لو موجودة (سواء mp3 أو mp4)
    if os.path.exists("batta.mp3"):
        st.audio("batta.mp3")
    elif os.path.exists("batta.mp4"):
        st.audio("batta.mp4")
    else:
        st.warning("⚠️ ملف الأغنية غير موجود أو اسمه غير صحيح!")
        
    st.write("---")
    
    # عنوان ألبوم الصور المطور
    st.markdown("<h3 style='text-align: center; color: #ff4b4b;'>✨ ألبوم ذكرياتنا المميزة ✨</h3>", unsafe_allow_html=True)
    
    # مصفوفة تحتوي على أسماء الـ 10 صور المضافة في الفولدر
    images = [f"dance{i}.jpeg" for i in range(1, 11)]
    
    # عرض الصور في شكل شبكة احترافية (كل سطر فيه صورتين داخل إطار)
    for i in range(0, len(images), 2):
        col1, col2 = st.columns(2)
        with col1:
            if os.path.exists(images[i]):
                with st.container(border=True): # إطار أنيق حول الصورة
                    st.image(images[i], use_container_width=True, caption=f"❤️ ذكرياتنا {i+1}")
        with col2:
            if i + 1 < len(images) and os.path.exists(images[i+1]):
                with st.container(border=True): # إطار أنيق حول الصورة
                    st.image(images[i+1], use_container_width=True, caption=f"❤️ ذكرياتنا {i+2}")

elif password != "":
    st.error("❌ كلمة السر خاطئة! حاول مرة أخرى.")