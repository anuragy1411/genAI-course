import tiktoken

enc=tiktoken.encoding_for_model("gpt-4")

text="Hello, I am Anurag Yadav"
token = enc.encode(text)
print("Tokens:",token)

decode =[13225, 11, 357, 939, 1689, 330, 348, 865, 110810]
decoded=enc.decode(decode)
print("decoded text:",decoded)