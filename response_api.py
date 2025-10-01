from openai import OpenAI

class ResponseAPI:
    def __init__(self, query):
        self.client = OpenAI(
            base_url = "https://integrate.api.nvidia.com/v1",
            api_key = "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"
        )

        prompt = """ You are an expert who gives short and crisp answers not exceeding 60 words if needed, if its a simple questions you answer in lesser than 20 words. 
        Don't use special characters like * < >, use normal texts and punctuations alone. 
        Answer in a single paragraph.
        Answer the following query, which helps the user: """
        self.query = prompt + query
        self.response = self.get_response()
        
    def get_response(self):
        completion = self.client.chat.completions.create(
            model="nvidia/llama-3.1-nemotron-70b-instruct",
            messages=[{"role":"user","content":self.query}],
            temperature=0.5,
            top_p=1,
            max_tokens=1024,
            stream=False
        )
        return completion.choices[0].message.content
    

if __name__ == "__main__":
    query = "Explain the theory of relativity in brief"
    response_api = ResponseAPI(query)
    print(response_api.get_response())