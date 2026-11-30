dataset = [
    {"text": "  GREAT phone ", "label": "positive"},
    {"text": "bad battery", "label": "negative"},
    {"text": "Love it!!", "label": "positive"},
]

print(len(dataset))

print(dataset[0]["text"].strip().lower())

dataset.append({"text": "screen broke", "label": "negative"})
print(len(dataset))

unique_labels = {
    dataset[0]["label"],
    dataset[1]["label"],
    dataset[2]["label"],
    dataset[3]["label"],
}

num_labels = len(unique_labels)
print(num_labels)

label2id = {"negative": 0, "positive": 1}

print(label2id[dataset[-1]["label"]])

print(f"Dataset: {len(dataset)} rows | {num_labels} classes")
