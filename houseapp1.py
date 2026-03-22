import streamlit as st

# 頁面配置
st.set_page_config(page_title="空間設計視覺提案系統", layout="wide")

# 自定義 CSS：確保按鈕顏色與提詞顯示格式
st.markdown("""
    <style>
    /* 琥珀色按鈕 */
    div.stButton > button:first-child {
        background-color: #FFBF00;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 0.6rem 2rem;
        font-weight: bold;
    }
    /* 提詞顯示區：強制黑色、無大小分級、標準字體 */
    .prompt-output-box {
        color: black !important;
        font-size: 16px !important;
        font-weight: normal !important;
        line-height: 1.8;
        background-color: #ffffff;
        padding: 25px;
        border: 1px solid #dddddd;
        border-radius: 8px;
        white-space: pre-wrap;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🏛️ 空間設計視覺提案系統")

# --- 第一階段：基本資訊 ---
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        space_type = st.radio("空間性質", ["住家", "店家"])
        if space_type == "店家":
            brand_name = st.text_input("品牌名稱", placeholder="例如：夢廬咖啡")
            shop_type = st.text_input("店家性質", placeholder="例如：網紅餐酒館")
            product_type = st.text_input("販賣商品", placeholder="例如：精品手沖、法式甜點")
        else:
            brand_name, shop_type, product_type = "私人住宅", "居家空間", "生活起居"
            
    with col2:
        total_size = st.slider("總空間坪數", 1.0, 200.0, 20.0, step=0.5)
        target_area = st.text_input("指定拍攝/設計區域", value="客廳用餐區")
        area_size = st.slider(f"{target_area} 區域坪數", 0.1, 100.0, 5.0, step=0.1)

st.divider()

# --- 第二階段：風格與情緒 ---
col3, col4 = st.columns(2)
with col3:
    styles = ["日系原木風", "北歐極簡風", "韓系奶油風", "現代中式", "工業復古風", "侘寂風 (Wabi-sabi)", "美式殖民風", "賽博未來風", "其他"]
    selected_style = st.selectbox("核心設計風格", styles)
    custom_style = st.text_input("風格補充說明") if selected_style == "其他" else selected_style

with col4:
    moods = ["未來感", "高級感", "溫暖舒適", "奢華大氣", "現代俐落", "樸實自然", "明亮通透", "沈穩靜謐"]
    selected_moods = st.multiselect("空間情緒 (多選)", moods)
    color_scheme = st.text_input("整體配色方案", placeholder="例如：大地色系配墨綠色點綴")

st.divider()

# --- 第三階段：硬裝結構 (牆面動態生成) ---
st.subheader("🧱 空間硬裝細節")
wall_num = st.select_slider("顯示牆面數量", options=[1, 2, 3])
mat_list = ["藝術漆", "木飾面", "大理石", "清水模", "紅磚", "特殊壁紙", "金屬烤漆", "長虹玻璃", "其他"]

wall_data = []
col_w, col_cf = st.columns(2)

with col_w:
    for i in range(wall_num):
        st.write(f"**牆面 {i+1} 設定**")
        m = st.multiselect(f"材質 {i+1}", mat_list, key=f"m_{i}")
        c = st.text_input(f"顏色/紋理說明 {i+1}", key=f"c_{i}")
        d = st.multiselect(f"裝飾物件 {i+1}", ["無", "藝術掛畫", "內嵌衣櫃", "開放層架", "設計感壁燈", "線性燈條", "品牌招牌", "隱藏門", "圓拱門"], default=["無"], key=f"d_{i}")
        wall_data.append({"mat": m, "color": c, "deco": d})

with col_cf:
    has_ceil = st.checkbox("包含天花板設計", value=True)
    ceil_detail = st.text_input("天花板材質/造型") if has_ceil else "無"
    
    has_flr = st.checkbox("包含地面設計", value=True)
    flr_detail = st.text_input("地面材質 (如：魚骨拼木地板、磨石子)") if has_flr else "無"

st.divider()

# --- 第四階段：攝影與光線控制 ---
st.subheader("📸 攝影與光影參數")
col5, col6 = st.columns(2)
with col5:
    lens_type = st.selectbox("鏡頭視角", ["16mm 超廣角渲染", "24mm 空間全景", "35mm 人眼視覺", "50mm 局部氛圍", "85mm 特寫細節"])
    
with col6:
    indoor_on = st.toggle("開啟人工光源", value=True)
    if indoor_on:
        k_temp = st.select_slider("燈光色溫 (K)", options=[2500, 3000, 3500, 4000, 5000, 6000])
        main_l = st.selectbox("主要燈具", ["崁燈", "磁吸軌道燈", "裝飾吊燈", "吸頂燈", "落地燈"])
        sub_l = st.selectbox("輔助光源", ["無", "隱藏式間接照明", "壁燈", "投射燈"])
    
    sun_on = st.toggle("開啟自然採光")
    if sun_on:
        win_style = st.selectbox("窗戶形式", ["落地大窗", "格子窗", "百葉窗帶來的光影", "天窗"])
        win_loc = st.multiselect("開窗位置", [f"牆面 {i+1}" for i in range(wall_num)])

st.divider()

# --- 第五階段：軟裝家具與要求 ---
st.subheader("🛋️ 軟裝家具與特殊要求")
f_items = st.multiselect("家具清單", ["三人沙發", "單人扶手椅", "中島吧台", "接待櫃檯", "懸浮電視櫃", "圓形茶几", "長型餐桌", "大型植栽"])
f_mat = st.text_input("家具主要材質", value="真皮、胡桃木、磨砂金屬")
other_note = st.text_area("其他特殊要求", value="無其他要求")

# --- 最終生成邏輯 ---
if st.button("🚀 生成視覺提案提詞 (Generate Prompt)"):
    # 牆面邏輯組合
    wall_desc_list = []
    for idx, w in enumerate(wall_data):
        m_str = "、".join(w['mat'])
        d_str = "、".join([item for item in w['deco'] if item != "無"])
        wall_desc_list.append(f"牆面{idx+1}(材質：{m_str}，顏色：{w['color']}，裝飾：{d_str if d_str else '簡潔無裝飾'})")
    
    wall_final = "；".join(wall_desc_list)
    mood_str = "、".join(selected_moods)
    
    # 構建中文提案提詞
    full_prompt = f"""【空間主體】專業建築攝影風格的{custom_style}{target_area}空間。
【性質描述】此處為{space_type}（{brand_name if space_type == '店家' else ''}），類型為{shop_type}，販售商品為{product_type}。
【坪數比例】在總坪數{total_size}坪的空間中，此區域佔地約{area_size}坪，展現精確的空間比例感。
【硬裝結構】
- 牆面設計：{wall_final}
- 天花板：{ceil_detail}
- 地面：{flr_detail}
【風格情緒】核心風格為{custom_style}，營造出{mood_str}的氛圍。整體色調採用：{color_scheme}。
【軟裝家具】包含{', '.join(f_items)}。材質選用{f_mat}，細節精緻且符合人體工學。
【攝影與光學參數】
- 鏡頭使用：{lens_type}，具備專業移軸鏡頭的透視矯正。
- 人工光源：{'開啟（色溫 ' + str(k_temp) + 'K），使用' + main_l + '與' + sub_l + '，呈現細膩的層次感' if indoor_on else '關閉'}
- 自然光：{'開啟（透過' + win_style + '射入，位於' + '、'.join(win_loc) + '）' if sun_on else '關閉'}
【技術規範】寫實攝影、8K解析度、室內設計雜誌風格、超高細節紋理、Unreal Engine 5 渲染品質。
【額外備註】{other_note}"""

    st.markdown("### 空間提案提詞內容")
    # 輸出區域：黑色文字、無標題分級
    st.markdown(f'<div class="prompt-output-box">{full_prompt}</div>', unsafe_allow_html=True)
    
    st.info("提示：這段中文描述能幫助 AI 或是繪圖師精確掌握設計重點。若使用 Midjourney，建議將關鍵字翻譯為英文效果更佳。")