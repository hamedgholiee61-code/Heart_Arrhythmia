
import streamlit as st
import pandas as pd
import xml.etree.ElementTree as ET
from collections import Counter

st.set_page_config(
    page_title="Heart Arrhythmia Research",
    page_icon="❤️",
    layout="wide"
)

def local_name(tag):
    return tag.split("}")[-1]

st.title("❤️ سامانه پژوهشی بررسی آریتمی قلبی")

st.warning(
    "این سامانه صرفاً آموزشی و پژوهشی است و ابزار تشخیص پزشکی نیست."
)

st.header("۱. بارگذاری داده‌ها")

csv_file = st.file_uploader(
    "انتخاب فایل CSV",
    type=["csv"],
    key="csv"
)

if csv_file:
    try:
        df = pd.read_csv(csv_file)
        st.success("فایل CSV دریافت شد.")
        st.write("تعداد رکوردها:", len(df))
        st.write("نام ستون‌ها:", list(df.columns))
        st.dataframe(df.head(10))
    except Exception as e:
        st.error(f"خطای CSV: {e}")

st.divider()
st.header("۲. بررسی فایل مدل C5.0")

xml_file = st.file_uploader(
    "انتخاب فایل XML مدل",
    type=["xml"],
    key="xml"
)

if xml_file:

    try:
        xml_content = xml_file.getvalue()
        root = ET.fromstring(xml_content)

        all_elements = list(root.iter())

        tags = Counter(
            local_name(element.tag)
            for element in all_elements
        )

        st.success("فایل XML با موفقیت بررسی شد.")

        st.write("نام ریشه:", local_name(root.tag))
        st.write("نسخه PMML:", root.attrib.get("version", "نامشخص"))
        st.write("تعداد کل عناصر:", len(all_elements))

        st.subheader("۳. عناصر موجود در مدل")

        tag_report = "\n".join(
            f"{name}: {count}"
            for name, count in tags.most_common()
        )

        st.code(tag_report or "عنصری پیدا نشد.")

        st.subheader("۴. عناصر مهم مدل")

        important_names = [
            "DataField",
            "MiningField",
            "OutputField",
            "TreeModel",
            "MiningModel",
            "RuleSetModel",
            "RegressionModel",
            "Extension",
            "PMML"
        ]

        for element in all_elements:
            name = local_name(element.tag)

            if name in important_names:
                st.write(
                    f"عنصر: {name}",
                    dict(element.attrib)
                )

        st.subheader("۵. نام متغیرهای تعریف‌شده")

        for element in all_elements:
            if local_name(element.tag) in [
                "DataField",
                "MiningField",
                "OutputField"
            ]:
                st.write(
                    local_name(element.tag),
                    element.attrib.get("name", "بدون نام"),
                    element.attrib
                )

        st.download_button(
            "دانلود گزارش عناصر XML",
            tag_report,
            file_name="xml_elements.txt"
        )

    except Exception as e:
        st.error(f"خطا در بررسی XML: {e}")

else:
    st.info("فایل XML را انتخاب کنید.")

st.divider()

st.header("۶. وضعیت اتصال مدل")
st.info("مدل هنوز اجرا نشده و اتصال آن در انتظار بررسی ساختار PMML است.")

st.caption("Heart Arrhythmia Research Platform | Version 1.3")
