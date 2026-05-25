import streamlit as st
# 在页面中加载Font Awesome的CSS库
st.markdown('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.2.0/css/all.min.css">', unsafe_allow_html=True)
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import pandas as pd
import numpy as np
from scipy.signal import savgol_filter
import joblib
import matplotlib.pyplot as plt
import sqlite3
import bcrypt
from datetime import datetime

#红色波浪线不用管，conda环境中已经配置过这些库了

# 页面标题
st.set_page_config(page_title="智壤速析", layout="centered")

# 初始化 session_state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.remaining = 0

# 开发者模式（侧边栏，仅在本地测试用）
with st.sidebar:
    dev_mode = st.checkbox("🔧 开发者模式")
    if dev_mode:
        dev_pwd = st.text_input("开发者密码", type="password")
        if dev_pwd == "lkm00665":   # 你可以修改这个密码
            st.session_state.logged_in = True
            st.session_state.phone = "LIKNNKM"
            st.session_state.nickname = "开发者"
            st.session_state.remaining = 9999
            st.sidebar.success("开发者模式已启用，无限制使用")
        elif dev_pwd:
            st.sidebar.error("密码错误")
    with st.sidebar.expander("⚙️ 管理员工具"):
        admin_pwd = st.text_input("管理员密码", type="password")
        if admin_pwd == "lkm680506":  # 你可以修改这个密码
            target_phone = st.text_input("用户手机号")
            add_times = st.number_input("增加次数", min_value=1, step=1, value=1)
            if st.button("增加次数"):
                conn = sqlite3.connect('users.db')
                c = conn.cursor()
                c.execute("UPDATE users SET remaining = remaining + ? WHERE phone = ?", (add_times, target_phone))
                conn.commit()
                affected = c.rowcount
                conn.close()
                if affected:
                    st.success(f"已为手机号 {target_phone} 增加 {add_times} 次")
                else:
                    st.error("未找到该用户")
        elif admin_pwd:
            st.error("密码错误")
# ========== 用户认证模块 ==========
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            phone TEXT PRIMARY KEY,
            nickname TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            remaining INTEGER DEFAULT 3
        )
    ''')
    # 检查旧数据库是否有 nickname 列，没有则添加（兼容旧库）
    c.execute("PRAGMA table_info(users)")
    columns = [col[1] for col in c.fetchall()]
    if 'nickname' not in columns:
        c.execute("ALTER TABLE users ADD COLUMN nickname TEXT DEFAULT '用户'")
    conn.commit()
    conn.close()

init_db()

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def register_user(phone, nickname, password):
    if not phone.isdigit() or len(phone) != 11 or phone[0] != '1':
        return False
    if not nickname or len(nickname) < 1:
        return False
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (phone, nickname, password_hash, remaining) VALUES (?, ?, ?, ?)",
                  (phone, nickname, hash_password(password), 3))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def login_user(phone, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT password_hash, remaining FROM users WHERE username = ?", (phone,))
    row = c.fetchone()
    conn.close()
    if row and verify_password(password, row[0]):
        return row[1]
    return None

def decrement_remaining(username):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("UPDATE users SET remaining = remaining - 1 WHERE username = ? AND remaining > 0", (username,))
    conn.commit()
    conn.close()

def get_remaining(username):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT remaining FROM users WHERE username = ?", (username,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else 0
def mask_phone(phone):
    if phone and len(phone) == 11:
        return phone[:3] + "****" + phone[-4:]
    return phone
# ========== 用户认证模块结束 ==========


# 顶部两列布局：左边标题（带图标），右边用户状态
col_title, col_user = st.columns([3, 1])
with col_title:
    st.markdown('<h1 style="display: inline-block;"><i class="fas fa-seedling" style="font-size: 43px; color: #4CAF50; vertical-align: top;"></i> 智壤速析</h1>', unsafe_allow_html=True)
    st.markdown("基于AI光谱技术的土壤有机质快检系统")
    st.caption("上传光谱文件 → AI秒测有机质 → 生成施肥建议")
with col_user:
    if st.session_state.logged_in:
        st.markdown(f"**{st.session_state.nickname}** ({st.session_state.phone})")
        st.markdown(f"剩余免费次数：**{st.session_state.remaining}**")
        if st.button("退出登录", key="logout_btn_unique"):
            for key in ['logged_in', 'phone', 'nickname', 'remaining']:
                st.session_state[key] = None
            st.rerun()
    else:
        st.markdown("未登录")




st.markdown("---")  # 分割线
st.markdown("""
**系统特点**：
-   快速：上传Excel/CSV，秒级预测
-   智能：基于XGBoost机器学习模型
-   直观：自动生成光谱曲线和施肥建议
-   精准：为精准农业提供数据支持
""")
st.markdown("---")
st.header("数据上传")

# 未登录时显示登录/注册界面
if not st.session_state.logged_in:
    st.markdown("---")
    st.subheader("请登录或注册后使用")
    tab1, tab2 = st.tabs(["登录", "注册"])
    with tab1:
        with st.form("login_form"):
            phone = st.text_input("手机号", max_chars=11, help="11位手机号码")
            password = st.text_input("密码", type="password")
            submitted = st.form_submit_button("登录")
            if submitted:
                remaining, nickname = login_user(phone, password)
                if remaining is not None:
                    st.session_state.logged_in = True
                    st.session_state.phone = phone
                    st.session_state.nickname = nickname
                    st.session_state.remaining = remaining
                    st.success(f"登录成功！欢迎 {nickname}，剩余免费次数：{remaining}")
                    st.rerun()
                else:
                    st.error("用户名或密码错误")
    with tab2:
        with st.form("register_form"):
            phone = st.text_input("手机号", max_chars=11, help="11位手机号码")
            nickname = st.text_input("昵称", max_chars=20, help="用于显示的称呼")
            new_password = st.text_input("密码", type="password")
            confirm = st.text_input("确认密码", type="password")
            submitted_reg = st.form_submit_button("注册")
            if submitted_reg:
                if new_password != confirm:
                    st.error("两次密码不一致")
                elif not (phone.isdigit() and len(phone) == 11 and phone[0] == '1'):
                    st.error("请输入有效的11位手机号码")
                elif not nickname.strip():
                    st.error("请输入昵称")
                else:
                    if register_user(phone, nickname, new_password):
                        st.success("注册成功！请登录")
                    else:
                        st.error("该手机号已注册")
    st.stop()  # 未登录时停止，不显示上传控件

uploaded_file = st.file_uploader("上传光谱数据文件(点击下方“Browse files”，每个文件不超过200MB。)", type=['csv', 'xlsx'],
                                   #  help="支持CSV或Excel格式，第一列为样本ID，后续列为光谱反射率"
                                  # accept_multiple_files=True,  # 关键参数，支持上传多个文件
                                 )
st.caption("支持格式版本：Excel/CSV（第一列为样本ID，后续列为光谱反射率）")


# 加载模型
@st.cache_resource
def load_model():
    return joblib.load('soil_model.pkl')


try:
    model = load_model()
    model_ready = True
except:
    model_ready = False
    st.error("模型未找到，请先运行 train.py 训练模型")

# 侧边栏信息
with st.sidebar:
    st.header("模型信息")
    st.metric("训练集R²", "0.96")
    st.metric("测试集R²", "0.92")
    st.markdown("基于100个土壤样本，1050个波段训练")
    st.markdown("---")
    st.caption("智壤速析 v1.0")
    with st.expander("📖 使用说明"):
        st.markdown("""
        **一、系统概述**  
        本系统基于近红外光谱技术和XGBoost机器学习模型，快速预测土壤有机质含量。上传光谱数据文件，系统自动完成预处理、预测并给出施肥建议，全程仅需数秒。

        **二、操作流程**  
        1. **准备数据**：CSV或Excel格式，第一列样本ID，后续列为光谱反射率（建议1050个波段）。可点击上方“下载示例文件”获取模板。  
        2. **上传文件**：点击主界面“上传光谱数据文件”按钮，支持多选（按住Ctrl键）。  
        3. **查看结果**：依次显示每个文件的预测卡片、直方图、波段重要性。  
        4. **施肥建议**：根据平均有机质自动生成。  
        5. **下载报告**：点击底部按钮导出Excel。

        **三、常见问题**  
        - 特征数量不匹配：检查波段数是否为1050。  
        - 预测值全相同：可能输入了随机噪声，请用真实数据或示例文件测试。  
        - 批量处理：上传时多选文件即可。
        """)
    with st.expander("❗ 查看上传Excel文件格式要求"):
        st.markdown("点击下载示例 Excel 文件，参照格式准备您的数据。")
        st.markdown("---")

        try:
            import pandas as pd
            from io import BytesIO

            example = pd.read_csv('soil_data.csv').head(3)
            output = BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                example.to_excel(writer, index=False, sheet_name='示例数据')
            excel_data = output.getvalue()
            st.download_button(
                label="下载示例文件 (Excel)",
                data=excel_data,
                file_name="example_soil_data.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        except:
            st.error("未找到 soil_data.csv，请先运行 make_data.py 生成示例数据")



with st.sidebar:
    # 数据格式示例说明
    with st.expander("❗ 查看上传CSV文件格式要求"):
        st.markdown("""
            **文件格式要求：**
            - 文件类型：`.csv`
            - **第一列**：样本ID（文本，如 `S001`）
            - **第二列起**：光谱反射率（数值），建议 **1050 个波段**（对应 400-2500nm，每 2nm 一个波段）
            - **最后一列**（可选）：有机质含量（数值），如果存在，系统不会使用它，只用于对比

            **示例数据（前3行）：**
            | 样本ID | 400nm | 402nm | ... | 2500nm | 有机质含量 |
            |--------|-------|-------|-----|--------|------------|
            | S001   | 0.212 | 0.385 | ... | 0.106  | 3.64       |
            | S002   | 0.362 | 0.258 | ... | 0.219  | 3.10       |

            **注意：** 如果您的光谱波段数量不是1050，模型可能报错。建议使用训练数据相同的波段数。
            """)
#问题反馈
with st.sidebar:
    with st.expander("📞 问题反馈"):
        st.markdown("欢迎提出宝贵意见或报告问题：")
        with st.form(key='feedback_form'):
            feedback = st.text_area("请描述您的问题或建议", height=100,
                                placeholder="例如：上传文件后没有反应、预测结果不准确等")
            contact_info = st.text_input("联系方式（选填）",
                                     placeholder="邮箱或微信号，方便我们回复您(例如：“微信：xxx”)")
            submit_button = st.form_submit_button(label="提交反馈")

        if submit_button:
            if feedback.strip():
                with st.spinner("正在提交反馈..."):
                    try:
                        # --- 邮件发送配置（需要修改的地方）---
                        sender_email = "3411548130@qq.com"
                        password = "sqfggyojuanncicc"
                        receiver_email = "3411548130@qq.com"

                        # SMTP服务器配置
                        smtp_server = "smtp.qq.com"  # 使用你邮箱对应的SMTP地址
                        smtp_port = 465  # QQ邮箱使用465端口
                        # ------------------------------------

                        # 构建邮件内容
                        msg = MIMEMultipart()
                        msg['From'] = sender_email
                        msg['To'] = receiver_email
                        msg['Subject'] = f"智壤速析用户反馈 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

                        # 邮件正文
                        body = f"""
                                    用户反馈内容：
                                    {feedback}

                                    用户联系方式：
                                    {contact_info if contact_info else '未提供'}

                                    提交时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                                    """
                        msg.attach(MIMEText(body, 'plain', 'utf-8'))

                        # 发送邮件
                        if smtp_port == 465:
                            with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
                                server.login(sender_email, password)
                                server.send_message(msg)
                        else:
                            with smtplib.SMTP(smtp_server, smtp_port) as server:
                                server.starttls()
                                server.login(sender_email, password)
                                server.send_message(msg)

                        st.success("感谢您的反馈！我们会尽快处理并回复。")

                    except Exception as e:
                        st.error(f"提交失败：{str(e)}\n请稍后重试或通过其他方式联系我们。")
            else:
                st.warning("请填写反馈内容")



if uploaded_file is not None and model_ready:
    # 读取数据
    # 根据文件扩展名选择读取方式
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
        # 检查剩余次数
        if st.session_state.remaining <= 0:
            st.error("### 🚀 免费次数已用完\n\n您已用完3次免费预测机会。")
            st.info(
                "**请按以下步骤续订：**\n\n1. 点击左侧边栏底部的 **「📞 问题反馈」** 展开模块。\n2. 填写您的**手机号**，并注明“申请续订”+希望续订的次数或使用时长。\n3. 支付完成后，开发者将会在24小时内为您增加免费次数。\n\n感谢您的支持！")
            # 添加一个按钮，点击后自动在侧边栏展开反馈模块（需要配合js，但Streamlit不支持直接控制侧边栏展开，所以只做提示）
            st.stop()
    else:
        df = pd.read_excel(uploaded_file, engine='openpyxl')
    st.success(f"读取成功：{len(df)}个样本")

    # 预处理
    X = df.iloc[:, 1:-1].values
    X_smooth = savgol_filter(X, 11, 3, axis=1)
    X_deriv = savgol_filter(X_smooth, 11, 3, deriv=1, axis=1)

    # 预测
    predictions = model.predict(X_deriv)

    # 显示结果
    st.subheader("预测结果")
    # 添加直方图
    st.subheader("预测值分布(有机质含量)")
    fig_hist, ax_hist = plt.subplots(figsize=(10, 4))
    ax_hist.hist(predictions, bins=20, color='green', alpha=0.7, edgecolor='black')
    ax_hist.set_xlabel('有机质含量 (%)')
    ax_hist.set_ylabel('样本数')
    ax_hist.set_title('预测值分布直方图')
    st.pyplot(fig_hist)
    for i, pred in enumerate(predictions[:5]):  # 只显示前5个
        col1, col2 = st.columns(2)
        with col1:
            st.metric(f"样本 {df.iloc[i, 0]}", f"{pred:.2f}%")
        with col2:
            if pred < 2.0:
                st.error("等级：贫瘠")
            elif pred < 3.0:
                st.warning("等级：一般")
            else:
                st.success("等级：良好")

    # 特征重要性（模型解释）
    st.subheader("波段重要性分析")
    importance = model.feature_importances_
    top_k = 20
    top_indices = np.argsort(importance)[-top_k:][::-1]
    top_importance = importance[top_indices]
    wavelengths = np.linspace(400, 2500, len(importance))
    top_wavelengths = wavelengths[top_indices]

    fig_imp, ax_imp = plt.subplots(figsize=(10, 5))
    ax_imp.barh(range(top_k), top_importance, tick_label=[f'{w:.0f}nm' for w in top_wavelengths])
    ax_imp.set_xlabel('特征重要性')
    ax_imp.set_title('Top 20 重要波段')
    st.pyplot(fig_imp)
    st.caption("注：重要性越高的波段，对有机质预测贡献越大。")

    # 下载结果
    result = pd.DataFrame({
        '样本ID': df.iloc[:, 0],
        '有机质含量(%)': predictions
    })
    avg_om = predictions.mean()
    st.subheader("🌾 施肥与改良建议")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("平均有机质", f"{avg_om:.2f}%")
    with col2:
        if avg_om < 1.0:
            st.error("有机质极低")
            suggestion = "**紧急措施**：每亩施腐熟农家肥5-8吨，深翻25cm以上；播种绿肥并翻压；连续改良3年。"
        elif avg_om < 2.0:
            st.warning("有机质偏低")
            suggestion = "**增施有机肥**：每亩施商品有机肥3-5吨或农家肥4-6吨；秸秆粉碎还田；减少单一氮肥。"
        elif avg_om < 3.0:
            st.info("有机质中等")
            suggestion = "**稳中有升**：每年施有机肥1-2吨/亩；提倡秸秆覆盖或翻压；测土配方施肥。"
        elif avg_om < 4.0:
            st.success("有机质良好")
            suggestion = "**维持优化**：化肥减量10-20%；增施生物菌肥；保护性耕作。"
        else:
            st.success("有机质丰富")
            suggestion = "**保持平衡**：以有机肥为主，化肥减量30%以上；注意中微量元素补充。"
        st.markdown(suggestion)

    # 转换为Excel格式（不乱码）
    from io import BytesIO

    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        result.to_excel(writer, index=False, sheet_name='预测结果')
    excel_data = output.getvalue()

    st.download_button(
        label="下载报告 (Excel)",
        data=excel_data,
        file_name="prediction_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    # 扣减一次免费次数（开发者不扣减）
    if st.session_state.username != "developer":
        decrement_remaining(st.session_state.username)
        st.session_state.remaining = get_remaining(st.session_state.username)
        st.info(f"本次预测消耗1次免费次数，剩余次数：{st.session_state.remaining}。免费次数用完后，请联系开发团队购买套餐。")