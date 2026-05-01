import matplotlib.pyplot as plt

ref = "hello my name is haris"
pred = "hello my name haris"

plt.figure(figsize=(10, 2))

plt.text(0.1, 0.6, f"Reference: {ref}", fontsize=12)
plt.text(0.1, 0.3, f"Predicted: {pred}", fontsize=12)

plt.title("Word Error Rate Example")
plt.axis('off')

plt.savefig("wer_demo.png", dpi=300)
plt.show()