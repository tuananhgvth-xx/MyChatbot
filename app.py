import streamlit as st
from openai import OpenAI

# 1. Cấu hình tiêu đề và giao diện trang web
st.set_page_config(page_title="Trợ lý Soạn Giáo Án", page_icon="📚")

st.title("📚 Trợ lý AI Soạn Giáo Án")
st.write("Chào thầy/cô! Tôi có thể giúp gì cho bài giảng hôm nay?")

# 2. Tạo thanh bên trái (Sidebar) để nhập mật khẩu (API Key)
with st.sidebar:
    st.header("Cài đặt")
    openai_api_key = st.text_input("Nhập OpenAI API Key", key="chatbot_api_key", type="password")
    st.markdown("[Lấy API Key tại đây](https://platform.openai.com/account/api-keys)")

# 3. Khởi tạo lịch sử chat (nếu chưa có)
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "Tôi là trợ lý ảo chuyên hỗ trợ soạn giáo án. Hãy đưa cho tôi chủ đề bài học!"}]

# 4. Hiển thị lịch sử chat ra màn hình
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# 5. Xử lý khi người dùng nhập câu hỏi
if prompt := st.chat_input():
    if not openai_api_key:
        st.info("Vui lòng nhập OpenAI API Key ở cột bên trái để tiếp tục.")
        st.stop()

    # Lưu câu hỏi của người dùng vào lịch sử
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # Gửi câu hỏi lên OpenAI (ChatGPT) để lấy câu trả lời
    client = OpenAI(api_key=openai_api_key)
    
    # Đây là phần "System Prompt" - dạy cho AI biết nó là ai
    messages_to_send = [
        {"role": "system", "content": "Bạn là một chuyên gia giáo dục, chuyên hỗ trợ giáo viên soạn giáo án chi tiết, sáng tạo và chuẩn sư phạm."}
    ] + st.session_state.messages

    response = client.chat.completions.create(model="gpt-3.5-turbo", messages=messages_to_send)
    msg = response.choices[0].message.content
    
    # Lưu câu trả lời của AI và hiển thị
    st.session_state.messages.append({"role": "assistant", "content": msg})
    st.chat_message("assistant").write(msg)