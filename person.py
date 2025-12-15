import streamlit as st
from PIL import Image
import io

st.title("🎨 个人简历生成器")
st.markdown("---")

st.set_page_config(layout="wide", page_title="个人简历生成器")

# 初始化session_state（存储表单数据，新增头像字段）
if "resume_data" not in st.session_state:
    st.session_state.resume_data = {
        "姓名": "",
        "职位": "",
        "电话": "",
        "邮箱": "",
        "地址": "",
        "出生日期": "",
        "性别": "男",
        "学历": "本科",
        "期望职位": "",
        "技能": "",
        "工作经验": "1年",
        "期望薪资": (10000, 20000),
        "个人简介": "这个人很神秘，没有留下任何介绍。",
        "avatar": None  
    }


col_form, col_preview = st.columns([1, 2])


with col_form:
    st.title("个人信息表单")
    
    # 基础信息
    st.session_state.resume_data["姓名"] = st.text_input("姓名", value=st.session_state.resume_data["姓名"])
    st.session_state.resume_data["职位"] = st.text_input("职位", value=st.session_state.resume_data["职位"])
    st.session_state.resume_data["电话"] = st.text_input("电话", value=st.session_state.resume_data["电话"])
    st.session_state.resume_data["邮箱"] = st.text_input("邮箱", value=st.session_state.resume_data["邮箱"])
    st.session_state.resume_data["地址"] = st.text_input("地址", value=st.session_state.resume_data["地址"])
    st.session_state.resume_data["出生日期"] = st.date_input("出生日期", value=None)
    
    # 性别选择
    st.session_state.resume_data["性别"] = st.radio(
        "性别", 
        ["男", "女", "其他"], 
        index=0 if st.session_state.resume_data["性别"]=="男" else 1 if st.session_state.resume_data["性别"]=="女" else 2
    )
    
    # 学历/期望职位
    st.session_state.resume_data["学历"] = st.selectbox(
        "学历", 
        ["本科", "硕士", "博士", "大专"], 
        index=["本科", "硕士", "博士", "大专"].index(st.session_state.resume_data["学历"])
    )
    st.session_state.resume_data["期望职位"] = st.text_input("期望职位", value=st.session_state.resume_data["期望职位"])
    
    st.session_state.resume_data["技能"] = st.text_input("技能（用,分隔）", value=st.session_state.resume_data["技能"])
    st.session_state.resume_data["工作经验"] = st.selectbox(
        "工作经验", 
        ["1年", "2年", "3年+"], 
        index=["1年", "2年", "3年+"].index(st.session_state.resume_data["工作经验"])
    )
    
    st.session_state.resume_data["期望薪资"] = st.slider(
        "期望薪资范围", 
        min_value=5000, 
        max_value=50000, 
        value=st.session_state.resume_data["期望薪资"]
    )
    
    st.session_state.resume_data["个人简介"] = st.text_area(
        "个人简介", 
        value=st.session_state.resume_data["个人简介"],
        height=100
    )
    
    st.markdown("---")
    st.subheader("大头照上传")
    uploaded_avatar = st.file_uploader(
        "选择图片（支持jpg/png）",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=False
    )

    if uploaded_avatar is not None:
        avatar_image = Image.open(uploaded_avatar)
        st.session_state.resume_data["avatar"] = avatar_image
        st.image(avatar_image, caption="已上传的头像", width=150)
    elif st.session_state.resume_data["avatar"] is not None:
        st.image(st.session_state.resume_data["avatar"], caption="已上传的头像", width=150)
    else:
        st.info("请上传一张图片作为大头照")


with col_preview:
    st.title("简历实时预览")
    st.markdown("---")  # 分割线
    

    avatar_col, name_col = st.columns([1, 4])
    with avatar_col:

        if st.session_state.resume_data["avatar"] is not None:
            st.image(
                st.session_state.resume_data["avatar"],
                caption="大头照",
                width=200  
            )
        else:
            st.image(
                "https://via.placeholder.com/200x200?text=暂无头像",
                caption="暂无大头照",
                width=200 
            )
    with name_col:
        st.markdown(f"<h1 style='margin-top: 200px;'>{st.session_state.resume_data['姓名'] or '未填写姓名'}</h1>", unsafe_allow_html=True)
        st.markdown(f"<h3>{st.session_state.resume_data['职位'] or '未填写职位'}</h3>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("基本信息")
    preview_cols = st.columns(2)
    with preview_cols[0]:
        st.write(f"**姓名：** {st.session_state.resume_data['姓名'] or '未填写'}")  # 新增姓名
        st.write(f"**性别：** {st.session_state.resume_data['性别']}")
        st.write(f"**学历：** {st.session_state.resume_data['学历']}")
        st.write(f"**工作经验：** {st.session_state.resume_data['工作经验']}")
    with preview_cols[1]:
        st.write(f"**期望薪资：** {st.session_state.resume_data['期望薪资'][0]}-{st.session_state.resume_data['期望薪资'][1]}元")
        st.write(f"**出生日期：** {st.session_state.resume_data['出生日期'] if st.session_state.resume_data['出生日期'] else '未填写'}")
        st.write(f"**期望职位：** {st.session_state.resume_data['期望职位'] or '未填写'}")
    
    st.markdown("#### 联系方式")
    st.write(f"**电话：** {st.session_state.resume_data['电话'] or '未填写'}")
    st.write(f"**邮箱：** {st.session_state.resume_data['邮箱'] or '未填写'}")
    st.write(f"**地址：** {st.session_state.resume_data['地址'] or '未填写'}")
    
    st.markdown("---")
    
    st.subheader("个人简介")
    st.write(st.session_state.resume_data["个人简介"])
    
    st.markdown("---")
    
    st.subheader("技能")
    skills = st.session_state.resume_data["技能"].split(",") if st.session_state.resume_data["技能"] else ["暂无"]
    st.write("、".join(skills))