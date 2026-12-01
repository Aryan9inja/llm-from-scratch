from tokenizer import CharTokenizer

text = "hello world"

tokenizer = CharTokenizer(text)

encoded = tokenizer.encode("hello")
decoded = tokenizer.decode(encoded)

print("Vocabulary:", tokenizer.chars)
print("Encoded:", encoded)
print("Decoded:", decoded)
print("Vocab size:", tokenizer.vocab_size)