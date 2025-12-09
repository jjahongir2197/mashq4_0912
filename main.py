Tuple Comprehension

1 - misol

result = tuple(x ** 2 for x in range(1, 21) if x % 2 == 0)
print(result)

2 - misol

result = tuple(x for x in range(1, 51) if x % 3 == 0)
print(result)

3 - misol

words = ["hello", "world", "python"]
result = tuple(len(w) for w in words)
print(result)

4 - misol

result = tuple(x for x in range(1, 101) if (x // 10 + x % 10) % 2 == 0)
print(result)

5 - misol

words = ["python", "tuple", "set", "loop"]
result = tuple(w[0] for w in words)
print(result)
