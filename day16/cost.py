import argparse

# USD per million tokens: (input, output). Checked 30 December 2026.
PRICES = {
    "claude-haiku-5-5": (0.10, 0.50),  # prompts up to 100,000 tokens
    "claude-sonnet-5-6": (2.00, 10.00),
    "claude-opus-5-6": (4.00, 20.00),
}


def cost(model, input_tokens, output_tokens):
    input_price, output_price = PRICES[model]
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000


def main():
    parser = argparse.ArgumentParser(description="Estimate model cost")
    parser.add_argument("input_tokens", type=int)
    parser.add_argument("output_tokens", type=int)
    parser.add_argument("--calls", type=int, default=1000, help="calls per day")
    args = parser.parse_args()

    print(f"{'model':20} {'one call':>12} {'30 days':>12}")
    for model in PRICES:
        one = cost(model, args.input_tokens, args.output_tokens)
        month = one * args.calls * 30
        print(f"{model:20} {one:>12.6f} {month:>12.2f}")


if __name__ == "__main__":
    main()