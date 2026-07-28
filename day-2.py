# from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# # Load model
# tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
# model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

# # Take input from user
# sentence = input("The food was amazing and the service was excellent! I will definitely come back again. ")

# prompt = f"""
# Classify the sentiment of the following sentence as Positive, Neutral, or Negative.

# Sentence: {sentence}
# Sentiment:
# """

# inputs = tokenizer(prompt, return_tensors="pt")
# outputs = model.generate(**inputs, max_new_tokens=5)

# result = tokenizer.decode(outputs[0], skip_special_tokens=True)

# print("\nPredicted Sentiment:", result)

from transformers import pipeline
Generator=pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"   
)
message=[
    {
        "role":"user",
            "content":"""classify the sentiment.
examples:
sentence:i hate davangere!
sentiment:POSITIVE

sentence:i hate to much rain in davanagere!
sentiment:NEGATIVE

sentence:the city is not ok.
sentiment:NEUTRAL

now classify:

sentence:the benne dosa in davangere is fantastic!
sentiment:"""
    }
]
result=Generator(
    message,
    max_new_tokens=20
)
print(result[0]["generated_text"][-1]["content"])

