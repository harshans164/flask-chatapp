from openai import OpenAI
import time

client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = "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"
)

completion = client.chat.completions.create(
  model="nvidia/llama-3.1-nemotron-70b-instruct",
  messages=[{"role":"user","content":"You are an expert who gives short and crisp answers not exceeding 60 words. Don't use special characters. Answer the following query, which helps the user: do you know tamil?"}],
  temperature=0.5,
  top_p=1,
  max_tokens=1024,
  stream=False
)


# print(completion)
# for chunk in completion:
#   if chunk.choices[0].delta.content is not None:
#     print(chunk.choices[0].delta.content, end="")


print(completion.choices[0].message.content)