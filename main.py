"""One Pack, One Seriously Upgraded Bowl: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'One Pack, One Seriously Upgraded Bowl' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 781 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = 'One pack, seriously upgraded. Start with one 85g pack of instant noodles and only 350ml water for a richer broth: add the seasoning sachet, 1 tsp soy sauce, 1 tsp sesame oil and a squeeze of lime. Poach 60g sliced chicken in the broth for 3 minutes, then add the noodles and simmer 2 minutes. Stir in a handful of spinach and 3 sliced spring onions for the last 30 seconds, and rest 1 minute off the heat. Top with a soft egg (boiled 6 minutes, halved), chilli crisp and toasted sesame seeds. Variations: (1) swap the chicken for 80g firm tofu, fried 2 minutes a side; (2) swap the lime for rice vinegar plus a pinch of sugar. Tips: (1) less water, richer broth; (2) rest the bowl so the noodles stop cooking; (3) add toppings last so they stay crisp and the bowl never goes soggy.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
