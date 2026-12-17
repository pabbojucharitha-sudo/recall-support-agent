from agent import respond

print("=== MEMORY OFF ===")
print(respond("priya", "Hi, still getting 504 errors", use_memory=False)[0])

print("\n=== MEMORY ON ===")
reply, cm, pb = respond("priya", "Hi, still getting 504 errors", use_memory=True)
print(reply)
