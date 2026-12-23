PRICES = {"claude-sonnet-5-6": {"input": 2.0, "output": 10.0}, "claude-opus-5-6": {"input": 4.0, "output": 20.0}}
def cost(model, input_tokens, output_tokens):
    p = PRICES[model]
    i = input_tokens / 1000000 * p["input"]
    o = output_tokens / 1000000 * p["output"]
    return i, o, i + o
def show(label, input_tokens, output_tokens):
    print(label, input_tokens, "input +", output_tokens, "output tokens")
    for model in PRICES:
        i, o, t = cost(model, input_tokens, output_tokens)
        print(model, "input $%.2f + output $%.2f = total $%.2f" % (i, o, t))
if __name__ == "__main__":
    show("Bara kaam", 100000, 20000)
    show("Chhota kaam", 10000, 2000)
    show("500 chats", 500000, 250000)
