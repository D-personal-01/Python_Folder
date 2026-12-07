nums = [10, 20, 30]
print("List id before:", id(nums))
nums.append(40)
print("List id after:", id(nums), "->", nums)
text = "Hello"
print("String id before:", id(text))
text = text + " World"
print("String id after:", id(text), "->", text)
