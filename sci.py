# the words of the Maths and Science games (owner, 23 Dec 2026: "kids need to understand") – one place, so the voice files and the games say exactly the same
NW = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
C = lambda w: w[0].upper() + w[1:]
FLOAT = [("🦆", "the rubber duck"), ("🍃", "the leaf"), ("🪵", "the wood"), ("⚽", "the ball"), ("🍎", "the apple"), ("🛶", "the boat"), ("🧽", "the sponge"), ("🪶", "the feather"), ("🥥", "the coconut"), ("🎈", "the balloon")]
SINK = [("🪨", "the stone"), ("🔑", "the key"), ("🪙", "the coin"), ("🥄", "the spoon"), ("⚓", "the anchor"), ("🔨", "the hammer"), ("💍", "the ring"), ("🔩", "the bolt"), ("🧲", "the magnet"), ("🧱", "the brick")]
HOMES = [("🐦", "A bird", "🪺", "lives in a nest"), ("🐟", "A fish", "🌊", "lives in water"), ("🐒", "A monkey", "🌳", "lives in a tree"), ("🐫", "A camel", "🏜️", "lives in the desert"),
         ("🐧", "A penguin", "🧊", "lives on the ice"), ("🐸", "A frog", "🪷", "lives in a pond"), ("🐇", "A rabbit", "🕳️", "lives in a hole"), ("🕷️", "A spider", "🕸️", "lives in a web"),
         ("🐄", "A cow", "🛖", "lives in a shed"), ("🐕", "A dog", "🏠", "lives in our house")]
EATS = [("🐄", "A cow", "🌾", "eats grass"), ("🐒", "A monkey", "🍌", "eats bananas"), ("🐰", "A rabbit", "🥕", "eats carrots"), ("🐭", "A mouse", "🧀", "eats cheese"), ("🐼", "A panda", "🎋", "eats bamboo"),
        ("🐕", "A dog", "🦴", "eats bones"), ("🐈", "A cat", "🐟", "eats fish"), ("🐝", "A bee", "🌻", "drinks from flowers"), ("🐿️", "A squirrel", "🥜", "eats nuts"), ("🐻", "A bear", "🍯", "eats honey")]
SENSES = [("👀", "our eyes", "see", [("🌈", "the rainbow"), ("📖", "the book"), ("🎆", "the fireworks"), ("⭐", "the stars")]),
          ("👂", "our ears", "hear", [("🎵", "the music"), ("🔔", "the bell"), ("🥁", "the drum"), ("📢", "the loud sound")]),
          ("👃", "our nose", "smell", [("🌸", "the flower"), ("🧄", "the garlic"), ("☕", "the tea"), ("🌹", "the rose")]),
          ("👅", "our tongue", "taste", [("🍦", "the ice cream"), ("🍋", "the lemon"), ("🍯", "the honey"), ("🍬", "the sweet")]),
          ("✋", "our hands", "feel", [("🧸", "the soft teddy"), ("🌵", "the prickly cactus"), ("🧊", "the cold ice"), ("🪶", "the soft feather")])]
GOOD = [("🍎", "An apple"), ("🥕", "A carrot"), ("🥦", "Broccoli"), ("🍌", "A banana"), ("🥛", "Milk"), ("🍇", "Grapes"), ("🍊", "An orange"), ("🥚", "An egg"), ("🍚", "Rice"), ("🥗", "Salad"), ("🥒", "A cucumber"), ("🍉", "Watermelon")]
JUNK = [("🍭", "A lollipop"), ("🍬", "A sweet"), ("🍩", "A doughnut"), ("🍟", "Chips"), ("🍔", "A burger"), ("🥤", "A cold drink"), ("🍰", "Cake"), ("🍫", "Chocolate"), ("🧁", "A cupcake"), ("🍕", "Pizza")]
IRON = [("📎", "The paper clip"), ("🔑", "The key"), ("🔩", "The bolt"), ("🪛", "The screwdriver"), ("✂️", "The scissors"), ("🧷", "The safety pin"), ("🔧", "The spanner"), ("🪝", "The hook")]
NOT = [("🪵", "The wood"), ("🧸", "The teddy"), ("🍎", "The apple"), ("🪶", "The feather"), ("🧽", "The sponge"), ("🧦", "The sock"), ("🖍️", "The crayon"), ("🎈", "The balloon"), ("📄", "The paper"), ("🥥", "The coconut")]
WEATHER = [("☀️", "sun", "It is sunny. What does Sravani need?", [("🕶️", "Sunglasses keep the bright sun out of our eyes."), ("🧢", "A cap keeps the hot sun off our head."), ("👒", "A sun hat keeps us cool.")],
            [("☂️", "an umbrella"), ("🧣", "a scarf"), ("🧤", "gloves"), ("👢", "rain boots")]),
           ("🌧️", "rain", "It is raining. What does Sravani need?", [("☂️", "An umbrella keeps the rain off."), ("👢", "Rain boots keep our feet dry."), ("🧥", "A raincoat keeps us dry.")],
            [("🕶️", "sunglasses"), ("👒", "a sun hat"), ("🧣", "a scarf"), ("🩴", "slippers")]),
           ("❄️", "snow", "It is cold. What does Sravani need?", [("🧣", "A scarf keeps our neck warm."), ("🧤", "Gloves keep our hands warm."), ("🧥", "A sweater keeps us warm.")],
            [("🕶️", "sunglasses"), ("🩴", "slippers"), ("👒", "a sun hat"), ("☂️", "an umbrella")])]
WEATHER_NOT = {"sun": "Not today. It is sunny!", "rain": "Not today. It is raining!", "snow": "Not today. It is cold!"}
CYCLES = [(["🌰", "🌱", "🪴", "🌻"], "First the seed, then a little plant, then a big plant, and then a flower!"),
          (["🥚", "🐣", "🐥", "🐔"], "First the egg, then the chick comes out, the chick grows, and it becomes a hen!"),
          (["🥚", "🐛", "🦋"], "First the egg, then a caterpillar, and then a butterfly!"),
          (["👶", "🧒", "🧑", "👵"], "First a baby, then a child, then a grown up, and then a grandma!"),
          (["🌱", "🌿", "🌳", "🍎"], "First a little plant, then it grows, it becomes a tree, and the tree gives apples!"),
          (["🫘", "🌱", "🌾", "🍚"], "First the seed, then a little plant, then rice grows, and we cook it!")]


def data():
    W = {}
    W["float"] = [[e, 0, "%s is light. It floats!" % C(n)] for e, n in FLOAT] + [[e, 1, "%s is heavy. It sinks!" % C(n)] for e, n in SINK]
    W["homes"] = [[a, h, "%s %s." % (an, w)] for a, an, h, w in HOMES]
    W["eats"] = [[a, h, "%s %s." % (an, w)] for a, an, h, w in EATS]
    W["senses"] = [[o, [[t, "We %s %s with %s." % (v, tn, on)] for t, tn in things]] for o, on, v, things in SENSES]
    W["food"] = [[e, 0, "%s makes us strong. Good every day!" % n] for e, n in GOOD] + [[e, 1, "%s has lots of sugar or oil. Only sometimes!" % n] for e, n in JUNK]
    W["magnet"] = [[e, 0, "%s is made of iron. The magnet pulls it!" % n] for e, n in IRON] + [[e, 1, "%s is not iron. The magnet cannot pull it." % n] for e, n in NOT]
    W["weather"] = [[s, k, ask, [[e, why] for e, why in good], [[e, WEATHER_NOT[k]] for e, n in bad]] for s, k, ask, good, bad in WEATHER]
    W["cycles"] = [[c, why] for c, why in CYCLES]
    return W


def lines():
    """every sentence these games say (for the voice files)"""
    out = []
    W = data()
    for k in ("float", "food", "magnet"):
        out += [x[2] for x in W[k]]
    out += [x[2] for x in W["homes"] + W["eats"]]
    out += [t[1] for s in W["senses"] for t in s[1]]
    for s, k, ask, good, bad in W["weather"]:
        out += [ask] + [g[1] for g in good] + [b[1] for b in bad]
    out += [c[1] for c in W["cycles"]]
    for n in range(2, 11):
        for k in range(1, n):
            out.append("%s take away %s leaves %s." % (C(NW[n]), NW[k], NW[n - k]))
    for f in range(2, 6):
        for e in range(2, 5):
            out.append("%s groups of %s make %s!" % (C(NW[f]), NW[e], NW[f * e]))
    for e in range(2, 5):
        out.append("Everyone has %s. That is fair!" % NW[e])
    out += ["This side has more!", "This side has less!", "This number is bigger. It is more!", "This number is smaller. It is less!", "Count them. Which side has more?", "Count them. Which side has less?",
            "Wait! Give everyone one first.", "One for you, one for you. Give one to everyone.",
            "This one is longer!", "This one is shorter!", "This one is taller!", "This one is the longest!", "This one is the shortest!", "This one is heavier!", "This one is lighter!",
            "The seed sleeps in the soil.", "Water helps the seed wake up and grow.", "The sun gives it food to grow. Look, a flower!", "First the seed. Then water. Then the sun.",
            "What comes first? Look at the smallest one."]
    return out
