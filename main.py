import os

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]
with open(os.path.join(input_dir, name), "rb") as fh:
    data = fh.read()

# Commas and quotes are ASCII, so scan raw bytes without decoding.
lines = data.split(b"\n")
if lines and lines[-1] == b"":
    lines.pop()

QUOTE, COMMA = 34, 44
results = []
for line in lines:
    count = 1
    in_quotes = False
    i = 0
    end = len(line)
    while i < end:
        byte = line[i]
        if in_quotes:
            if byte == QUOTE:
                if i + 1 < end and line[i + 1] == QUOTE:
                    i += 1  # doubled quote: one literal quote, stay quoted
                else:
                    in_quotes = False
        elif byte == QUOTE:
            in_quotes = True
        elif byte == COMMA:
            count += 1
        i += 1
    results.append(str(count))

os.makedirs(output_dir, exist_ok=True)
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open(os.path.join(output_dir, out_name), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(results) + ("\n" if results else ""))
