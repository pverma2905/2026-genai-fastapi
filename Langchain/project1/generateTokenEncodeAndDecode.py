text="Who is the pm of india ?"
import tiktoken

tokenizer = tiktoken.encoding_for_model(model_name="gpt-4")
tokenIds = tokenizer.encode(text)
print(tokenIds)

resultIds = tokenizer.decode(tokenIds)
print(resultIds)