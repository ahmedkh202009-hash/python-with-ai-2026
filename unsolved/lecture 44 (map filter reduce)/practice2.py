# Use filter to keep words starting with s from ["sun", "moon", "star", "sky"]. Expected: ["sun", "star", "sky"].
words = ["sun", "moon", "star", "sky"]
print(list(filter(lambda w: w.startswith("s"), words)))
