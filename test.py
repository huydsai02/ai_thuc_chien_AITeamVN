from openai import OpenAI
# --- Cấu hình ---
# Thay <your_api_key> bằng API key của bạn
client = OpenAI(
  api_key="sk-gSdUmXHQqISm3ad81cbC2Q",
  base_url="https://api.thucchien.ai"
)

# --- Thực thi ---
response = client.chat.completions.create(
  model="gemini-2.5-flash", # Chọn model bạn muốn
  messages=[
      {
          "role": "user",
          "content": "hi."
      }
  ]
)

print(response.choices[0].message.content)

