from copywriter import generate_copy

print("=" * 50)
print("AI COPYWRITER & TONE TRANSFORMER")
print("=" * 50)

product_name = input("Product Name: ")
description = input("Product Description: ")
platform = input("Platform (Instagram/LinkedIn/Email): ")
tone = input("Tone (Professional/Friendly/Funny/Witty): ")

try:

    result = generate_copy(
        product_name,
        description,
        platform,
        tone
    )

    print("\n" + "=" * 50)
    print("GENERATED MARKETING COPY")
    print("=" * 50 + "\n")

    print(result)

except Exception as e:
    print(f"Error: {e}")