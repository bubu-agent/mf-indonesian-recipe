#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one complete, cookable recipe for Rendang Sapi (Minangkabau,
West Sumatra) to /output/entry.txt. Python stdlib only, deterministic.
"""

import os

RECIPE = """RENDANG SAPI - Minangkabau, West Sumatra. Beef slow-braised in spiced coconut milk until dark, glossy and meltingly tender. Serves 4.

Ingredients: 500 g beef chuck, in 4 cm cubes; 400 ml coconut milk; 2 stalks lemongrass, bruised; 3 kaffir lime leaves; 1 turmeric leaf (or 1 tsp turmeric); 2 tbsp oil. Spice paste: 8 dried red chillies, 6 shallots, 4 garlic cloves, 3 cm ginger, 3 cm galangal, 1 tsp ground coriander, 1 tsp salt.

1. Blend the paste smooth. Fry in oil over medium heat 3 min until fragrant.
2. Add beef, lemongrass and leaves; stir 2 min to coat.
3. Pour in coconut milk. Bring to a gentle boil, then simmer on low 2.5-3 hours, stirring every 15 min, until the sauce thickens, darkens and the oil splits.
4. Taste and season. Rest 10 min. Serve with steamed rice.

Tips: keep the heat low so the coconut milk never splits early; the rendang is done when the beef shreds with a fork and the sauce clings dark and glossy. It tastes even better the next day."""

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = RECIPE.strip()
    # Gate guard: the sealed scorer requires UTF-8 text of 1-1000
    # characters, not only whitespace.
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"recipe is {len(text)} chars, outside the 1-1000 gate")
    if not text.strip():
        raise SystemExit("recipe is only whitespace")
    text.encode("utf-8")  # fail fast on any non-UTF-8 content
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read-back check: what the grader will see must match the gate.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch"
    assert 1 <= len(written) <= 1000 and written.strip()
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
