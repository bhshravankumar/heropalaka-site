"""bank.py — every picture word of the site in one place (owner, 18 Dec 2026: "chala options undali"): Words, Colours sort, Find it and Count all take
from here, so a child gets something new nearly every round. Pictures are the phone's own emoji, or our own drawings (art.PICS, space.py).

Each word: (name, emoji or "" for our drawing, colour letter for the Colours game or "").
Colours: r red · b blue · g green · y yellow · o orange · p pink · u purple · n brown · k black · w white.
No meat, no weapons, nothing scary; emoji old enough to show on older phones.
"""

GROUPS = [
    ("Animals", "🐘", "animals", [
        ("Cow", "🐄", "w"), ("Elephant", "🐘", ""), ("Monkey", "🐒", "n"), ("Horse", "🐎", "n"), ("Lion", "🦁", "y"), ("Tiger", "🐅", "o"), ("Bear", "🐻", "n"),
        ("Panda", "🐼", "w"), ("Rabbit", "🐇", "w"), ("Dog", "🐕", "n"), ("Cat", "🐈", ""), ("Goat", "🐐", "w"), ("Sheep", "🐑", "w"), ("Pig", "🐖", "p"),
        ("Camel", "🐫", "n"), ("Giraffe", "🦒", "y"), ("Zebra", "🦓", ""), ("Deer", "🦌", "n"), ("Rhino", "🦏", ""), ("Hippo", "🦛", ""), ("Fox", "🦊", "o"),
        ("Squirrel", "🐿️", "n"), ("Mouse", "🐁", ""), ("Hedgehog", "🦔", "n"), ("Kangaroo", "🦘", "n"), ("Gorilla", "🦍", "k"), ("Buffalo", "🐃", "k"),
        ("Koala", "🐨", ""), ("Frog", "🐸", "g"), ("Snail", "🐌", ""), ("Crocodile", "🐊", "g"), ("Turtle", "🐢", "g"), ("Lizard", "🦎", "g"), ("Sloth", "🦥", "n"),
        ("Llama", "🦙", "w"), ("Raccoon", "🦝", "")]),
    ("Birds", "🦜", "birds", [
        ("Hen", "🐔", "w"), ("Chick", "🐥", "y"), ("Duck", "🦆", ""), ("Parrot", "🦜", "r"), ("Peacock", "🦚", "b"), ("Owl", "🦉", "n"), ("Eagle", "🦅", "n"),
        ("Swan", "🦢", "w"), ("Penguin", "🐧", "k"), ("Flamingo", "🦩", "p"), ("Rooster", "🐓", ""), ("Turkey", "🦃", "n"), ("Dove", "🕊️", "w"), ("Bird", "🐦", "b")]),
    ("Sea", "🐳", "sea", [
        ("Fish", "🐟", "b"), ("Whale", "🐳", "b"), ("Dolphin", "🐬", "b"), ("Octopus", "🐙", "p"), ("Crab", "🦀", "r"), ("Shark", "🦈", ""), ("Seal", "🦭", ""),
        ("Shrimp", "🦐", "o"), ("Squid", "🦑", "p"), ("Puffer fish", "🐡", ""), ("Tropical fish", "🐠", "y"), ("Lobster", "🦞", "r"), ("Shell", "🐚", "")]),
    ("Bugs", "🐞", "bugs", [
        ("Butterfly", "🦋", "b"), ("Ladybird", "🐞", "r"), ("Bee", "🐝", "y"), ("Ant", "🐜", "k"), ("Caterpillar", "🐛", "g"), ("Spider", "🕷️", "k"),
        ("Cricket", "🦗", "g"), ("Beetle", "🪲", ""), ("Mosquito", "🦟", "")]),
    ("Fruits", "🍎", "fruits", [
        ("Apple", "🍎", "r"), ("Banana", "🍌", "y"), ("Mango", "🥭", "o"), ("Grapes", "🍇", "u"), ("Watermelon", "🍉", "r"), ("Orange", "🍊", "o"),
        ("Pineapple", "🍍", "y"), ("Strawberry", "🍓", "r"), ("Cherries", "🍒", "r"), ("Lemon", "🍋", "y"), ("Pear", "🍐", "g"), ("Peach", "🍑", "o"),
        ("Coconut", "🥥", "n"), ("Kiwi", "🥝", "g"), ("Green apple", "🍏", "g"), ("Melon", "🍈", "g"), ("Blueberries", "🫐", "b"), ("Avocado", "🥑", "g")]),
    ("Vegetables", "🥕", "veg", [
        ("Carrot", "🥕", "o"), ("Tomato", "🍅", "r"), ("Potato", "🥔", "n"), ("Onion", "", "u"), ("Brinjal", "", "u"), ("Corn", "🌽", "y"), ("Cucumber", "🥒", "g"),
        ("Broccoli", "🥦", "g"), ("Chilli", "🌶️", "r"), ("Garlic", "🧄", "w"), ("Mushroom", "🍄", "r"), ("Capsicum", "🫑", "g"), ("Peanuts", "🥜", "n"),
        ("Sweet potato", "🍠", ""), ("Lettuce", "🥬", "g")]),
    ("Food", "🍚", "food", [
        ("Rice", "🍚", "w"), ("Bread", "🍞", "n"), ("Milk", "🥛", "w"), ("Egg", "🥚", "w"), ("Cake", "🎂", "p"), ("Ice cream", "🍦", "w"), ("Biscuit", "🍪", "n"),
        ("Chocolate", "🍫", "n"), ("Sweet", "🍬", "p"), ("Lollipop", "🍭", "p"), ("Popcorn", "🍿", "w"), ("Honey", "🍯", "y"), ("Cheese", "🧀", "y"),
        ("Butter", "🧈", "y"), ("Juice", "🧃", ""), ("Tea", "🍵", "g"), ("Pizza", "🍕", ""), ("Doughnut", "🍩", "p"), ("Cupcake", "🧁", "p"), ("Pancakes", "🥞", "n"),
        ("Salt", "🧂", "w"), ("Water", "💧", "b"), ("Croissant", "🥐", "n"), ("Waffle", "🧇", "y"), ("Momo", "🥟", "w"), ("Pudding", "🍮", "y"), ("Pie", "🥧", "n")]),
    ("Flowers", "🌸", "flowers", [
        ("Rose", "🌹", "r"), ("Sunflower", "🌻", "y"), ("Tulip", "🌷", "p"), ("Cherry blossom", "🌸", "p"), ("Hibiscus", "🌺", "r"), ("Daisy", "🌼", "y"),
        ("Lotus", "", "p"), ("Jasmine", "", "w"), ("Marigold", "", "o"), ("Bouquet", "💐", ""), ("White flower", "💮", "w")]),
    ("Going places", "🚌", "travel", [
        ("Car", "🚗", "r"), ("Bus", "🚌", "y"), ("Train", "🚆", ""), ("Auto", "", "y"), ("Cycle", "🚲", ""), ("Boat", "⛵", "w"), ("Aeroplane", "✈️", ""),
        ("Bike", "🏍️", ""), ("Scooter", "🛵", ""), ("Lorry", "🚚", ""), ("Tractor", "🚜", "g"), ("Ambulance", "🚑", "w"), ("Fire engine", "🚒", "r"),
        ("Police car", "🚓", ""), ("Taxi", "🚕", "y"), ("Helicopter", "🚁", ""), ("Rocket", "🚀", ""), ("Ship", "🚢", ""), ("Jeep", "🚙", "b"), ("Tram", "🚋", ""),
        ("Racing car", "🏎️", "r"), ("Skateboard", "🛹", ""), ("Van", "🚐", "w"), ("Truck", "🚛", ""), ("Steam engine", "🚂", ""), ("Speedboat", "🚤", ""), ("Canoe", "🛶", "n"),
        ("Small plane", "🛩️", ""), ("Cable car", "🚠", ""), ("Kick scooter", "🛴", ""), ("Auto rickshaw", "🛺", "y")]),
    ("At home", "🏠", "home", [
        ("House", "🏠", ""), ("Chair", "", "r"), ("Bed", "🛏️", ""), ("Door", "🚪", "n"), ("Fan", "", ""), ("Clock", "🕒", ""), ("Book", "📖", ""), ("Cup", "☕", "w"),
        ("Key", "🔑", "y"), ("Lamp", "🪔", "o"), ("Umbrella", "☂️", "u"), ("Bucket", "🪣", ""), ("Broom", "🧹", ""), ("Soap", "🧼", ""), ("Toothbrush", "🪥", ""),
        ("Phone", "📱", "k"), ("TV", "📺", ""), ("Light bulb", "💡", "y"), ("Candle", "🕯️", "w"), ("Basket", "🧺", "n"), ("Scissors", "✂️", ""), ("Bell", "🔔", "y"),
        ("Gift", "🎁", "r"), ("Spoon", "🥄", ""), ("Plate", "🍽️", "w"), ("Mirror", "🪞", ""), ("Window", "🪟", ""), ("Sofa", "🛋️", ""), ("Bathtub", "🛁", "w"),
        ("Pot", "🍲", "")]),
    ("Clothes", "👕", "clothes", [
        ("Shirt", "👕", "b"), ("Dress", "👗", "b"), ("Saree", "🥻", "p"), ("Shorts", "🩳", "b"), ("Jeans", "👖", "b"), ("Socks", "🧦", "r"), ("Shoe", "👟", ""),
        ("Cap", "🧢", "b"), ("Hat", "👒", ""), ("Glasses", "👓", "k"), ("Sunglasses", "🕶️", "k"), ("Gloves", "🧤", "g"), ("Scarf", "🧣", "r"), ("Coat", "🧥", "n"),
        ("Bag", "🎒", "r"), ("Crown", "👑", "y"), ("Ring", "💍", ""), ("Boots", "👢", "n"), ("Slippers", "🩴", ""), ("Ribbon", "🎀", "p")]),
    ("Toys and play", "🧸", "toys", [
        ("Teddy bear", "🧸", "n"), ("Ball", "⚽", "w"), ("Balloon", "🎈", "r"), ("Kite", "🪁", ""), ("Puzzle", "🧩", "g"), ("Doll", "🪆", "r"), ("Blocks", "🧱", "r"), ("Dice", "🎲", "w"), ("Drum", "🥁", ""), ("Yo-yo", "🪀", ""), ("Robot", "🤖", ""), ("Game", "🎮", "k"), ("Magic hat", "🎩", "k"),
        ("Paint", "🎨", ""), ("Crayon", "🖍️", "r"), ("Swing", "", ""), ("Slide", "", "")]),
    ("School", "🎒", "school", [
        ("Pencil", "✏️", "y"), ("Pen", "🖊️", "b"), ("Book", "📕", "r"), ("Notebook", "📒", "y"), ("Ruler", "📏", "y"), ("Bag", "🎒", "r"), ("Slate", "", "k"), ("Globe", "🌍", "b"), ("Bus", "🚌", "y"), ("Clock", "⏰", "r"), ("Paper clip", "📎", ""), ("Calculator", "🧮", ""), ("Pin", "📌", "r"), ("Set square", "📐", ""), ("Books", "📚", ""), ("Paintbrush", "🖌️", ""), ("Microscope", "🔬", "")]),
    ("Sky and weather", "🌈", "sky", [
        ("Sun", "☀️", "y"), ("Moon", "🌙", "y"), ("Star", "⭐", "y"), ("Cloud", "☁️", "w"), ("Rain", "🌧️", ""), ("Rainbow", "🌈", ""), ("Snowman", "⛄", "w"),
        ("Snowflake", "❄️", "b"), ("Thunder", "⚡", "y"), ("Wind", "🌬️", ""), ("Fire", "🔥", "o"), ("Wave", "🌊", "b"), ("Umbrella", "☔", "u"), ("Tornado", "🌪️", ""),
        ("Fog", "🌫️", ""), ("Hot", "🥵", "r"), ("Cold", "🥶", "b")]),
    ("Space", "🪐", "space", [
        ("Sun", "", "y"), ("Mercury", "", ""), ("Venus", "", ""), ("Earth", "", "b"), ("Mars", "", "r"), ("Jupiter", "", ""), ("Saturn", "", ""), ("Uranus", "", ""),
        ("Neptune", "", "b"), ("Moon", "", ""), ("Star", "🌟", "y"), ("Rocket", "🚀", ""), ("Satellite", "🛰️", ""), ("Comet", "☄️", ""), ("Telescope", "🔭", ""),
        ("Astronaut", "🧑‍🚀", "w"), ("Flying saucer", "🛸", ""), ("Full moon", "🌕", "y"), ("New moon", "🌑", ""), ("Half moon", "🌓", ""), ("Crescent moon", "🌒", "")]),
    ("Trees and nature", "🌳", "nature", [
        ("Tree", "🌳", "g"), ("Leaf", "🍃", "g"), ("Cactus", "🌵", "g"), ("Palm tree", "🌴", "g"), ("Plant", "🌱", "g"), ("Maple leaf", "🍁", "r"),
        ("Clover", "🍀", "g"), ("Mountain", "⛰️", ""), ("Volcano", "🌋", ""), ("Island", "🏝️", ""), ("Rock", "🪨", ""), ("Wood", "🪵", "n"), ("Pine tree", "🌲", "g"),
        ("Leaves", "🍂", "o"), ("Herb", "🌿", "g"), ("Sea", "🌊", "b"), ("Desert", "🏜️", ""), ("Tent", "⛺", ""), ("Feather", "🪶", "")]),
    ("Music", "🎵", "music", [
        ("Drum", "🥁", ""), ("Guitar", "🎸", ""), ("Violin", "🎻", "n"), ("Trumpet", "🎺", "y"), ("Piano", "🎹", ""), ("Flute", "", "n"), ("Saxophone", "🎷", "y"),
        ("Microphone", "🎤", ""), ("Bell", "🔔", "y"), ("Headphones", "🎧", ""), ("Radio", "📻", ""), ("Music note", "🎵", ""), ("Banjo", "🪕", "n"), ("Accordion", "🪗", ""), ("Long drum", "🪘", "n")]),
    ("Sports", "⚽", "sports", [
        ("Football", "⚽", "w"), ("Cricket", "🏏", ""), ("Basketball", "🏀", "o"), ("Tennis", "🎾", "y"), ("Badminton", "🏸", ""), ("Volleyball", "🏐", "w"),
        ("Table tennis", "🏓", ""), ("Running", "🏃", ""), ("Swimming", "🏊", ""), ("Cycling", "🚴", ""), ("Medal", "🏅", "y"), ("Trophy", "🏆", "y"),
        ("Chess", "♟️", "k"), ("Skating", "⛸️", ""), ("Bowling", "🎳", ""), ("Golf", "⛳", "")]),
    ("Helpers", "👩‍⚕️", "helpers", [
        ("Doctor", "🧑‍⚕️", ""), ("Teacher", "🧑‍🏫", ""), ("Farmer", "🧑‍🌾", ""), ("Cook", "🧑‍🍳", ""), ("Police", "👮", ""), ("Firefighter", "🧑‍🚒", ""),
        ("Pilot", "🧑‍✈️", ""), ("Mechanic", "🧑‍🔧", ""), ("Builder", "👷", ""), ("Painter", "🧑‍🎨", ""), ("Scientist", "🧑‍🔬", ""),
        ("Singer", "🧑‍🎤", "")]),
    ("My body", "👋", "body", [
        ("Eyes", "👀", ""), ("Nose", "👃", ""), ("Ear", "👂", ""), ("Mouth", "👄", "r"), ("Hand", "✋", ""), ("Foot", "👣", ""), ("Tooth", "🦷", "w"),
        ("Tongue", "👅", "p"), ("Leg", "🦵", ""), ("Arm", "💪", ""), ("Heart", "❤️", "r"), ("Brain", "🧠", "p"), ("Thumb", "👍", "")]),
    ("Feelings", "😀", "feelings", [
        ("Happy", "😀", "y"), ("Sad", "😢", "y"), ("Angry", "😠", "y"), ("Sleepy", "😴", "y"), ("Surprised", "😲", "y"), ("Laughing", "😂", "y"),
        ("Yummy", "😋", "y"), ("Love", "🥰", "y"), ("Thinking", "🤔", "y"), ("Scared", "😨", "y"), ("Sick", "🤒", "y"), ("Cool", "😎", "y")]),
    ("Places", "🏫", "places", [
        ("School", "🏫", ""), ("Hospital", "🏥", "w"), ("Temple", "🛕", ""), ("Shop", "🏪", ""), ("Bank", "🏦", ""), ("Hotel", "🏨", ""), ("Castle", "🏰", ""),
        ("Factory", "🏭", ""), ("Post office", "🏣", ""), ("Bridge", "🌉", ""), ("Stadium", "🏟️", ""), ("Tower", "🗼", "r"), ("Fountain", "⛲", "b"),
        ("Park", "🏞️", "g"), ("Beach", "🏖️", ""), ("Hut", "🛖", "n"), ("Building", "🏢", ""), ("City", "🏙️", ""), ("Station", "🚉", ""), ("Fuel pump", "⛽", "r"),
        ("Traffic light", "🚦", ""), ("Bus stop", "🚏", ""), ("Ferris wheel", "🎡", ""), ("Carousel", "🎠", ""), ("Circus tent", "🎪", "r")]),
    ("Tools", "🔨", "tools", [
        ("Hammer", "🔨", ""), ("Spanner", "🔧", ""), ("Screwdriver", "🪛", ""), ("Saw", "🪚", ""), ("Ladder", "🪜", "n"), ("Magnet", "🧲", "r"), ("Lock", "🔒", "y"),
        ("Torch", "🔦", ""), ("Battery", "🔋", "g"), ("Plug", "🔌", "k"), ("Bolt", "🔩", ""), ("Gear", "⚙️", ""), ("Thread", "🧵", "r"), ("Wool", "🧶", "r"),
        ("Safety pin", "🧷", ""), ("Brick", "🧱", "r"), ("Compass", "🧭", ""), ("Watering can", "", "g"), ("Shovel", "", "")]),
    ("Kitchen", "🍳", "kitchen", [
        ("Pan", "🍳", "k"), ("Bowl", "🥣", ""), ("Glass", "🥛", "w"), ("Teapot", "🫖", ""), ("Jar", "🫙", ""), ("Fork", "🍴", ""), ("Chopsticks", "🥢", ""),
        ("Kettle", "", ""), ("Fridge", "", "w"), ("Baby bottle", "🍼", ""), ("Cup and saucer", "☕", "w"), ("Rolling pin", "", "n"), ("Cutting board", "", "n"),
        ("Plate of rice", "🍛", "y"), ("Soup", "🍜", ""), ("Salad", "🥗", "g"), ("Sandwich", "🥪", ""), ("Idli", "", "w"), ("Dosa", "", "y"), ("Laddu", "", "o")]),
    ("Festivals", "🪔", "festivals", [
        ("Diya", "🪔", "o"), ("Kite", "🪁", ""), ("Fireworks", "🎆", ""), ("Sparkler", "🎇", "y"), ("Rangoli", "", ""), ("Coconut", "🥥", "n"), ("Banana leaf", "", "g"),
        ("Flower garland", "💐", ""), ("Bell", "🔔", "y"), ("Drum", "🥁", ""), ("Gift", "🎁", "r"), ("Balloon", "🎈", "r"), ("Party popper", "🎉", ""),
        ("Lantern", "🏮", "r"), ("Sweets", "🍬", "p"), ("Paddy", "🌾", "y"), ("Sugarcane", "", "g"), ("Pot", "🏺", "n"), ("Conch", "🐚", "w"), ("Lotus", "", "p")]),
    ("More animals", "🦓", "wild", [
        ("Wolf", "🐺", ""), ("Leopard", "🐆", "y"), ("Bat", "🦇", "k"), ("Polar bear", "🐻‍❄️", "w"), ("Beaver", "🦫", "n"), ("Otter", "🦦", "n"), ("Skunk", "🦨", "k"),
        ("Badger", "🦡", ""), ("Bison", "🦬", "n"), ("Mammoth", "🦣", "n"), ("Ox", "🐂", "n"), ("Ram", "🐏", "w"), ("Poodle", "🐩", "w"),
        ("Hamster", "🐹", ""), ("Unicorn", "🦄", "w"), ("Dragon", "🐉", "g"), ("Dinosaur", "🦕", "g"), ("T-rex", "🦖", "g"), ("Snake", "🐍", "g"),
        ("Parrot fish", "🐠", "y"), ("Worm", "🪱", "p"), ("Fly", "🪰", ""), ("Dodo", "🦤", ""), ("Monkey face", "🐵", "n"), ("Tiger face", "🐯", "o")]),
    ("Animal faces", "🐶", "faces", [
        ("Dog face", "🐶", ""), ("Cat face", "🐱", "y"), ("Mouse face", "🐭", ""), ("Rabbit face", "🐰", "w"), ("Fox face", "🦊", "o"), ("Bear face", "🐻", "n"),
        ("Panda face", "🐼", "w"), ("Koala face", "🐨", ""), ("Tiger face", "🐯", "o"), ("Lion face", "🦁", "y"), ("Cow face", "🐮", "w"), ("Pig face", "🐷", "p"),
        ("Frog face", "🐸", "g"), ("Monkey face", "🐵", "n"), ("Hen face", "🐔", "w"), ("Horse face", "🐴", "n"), ("Unicorn face", "🦄", "w"), ("Wolf face", "🐺", "")]),
    ("Shapes", "🔺", "shapes", [
        ("Circle", "", ""), ("Square", "", ""), ("Triangle", "", ""), ("Rectangle", "", ""), ("Star", "", ""), ("Heart", "", ""), ("Oval", "", ""),
        ("Diamond", "", ""), ("Half circle", "", ""), ("Hexagon", "", "")]),
]

# groups of one family are never the "wrong" ones for each other in Find it (a duck is an animal too)
FAMILY = {"animals": "a", "birds": "a", "sea": "a", "bugs": "a", "fruits": "f", "veg": "f", "food": "f", "sky": "s", "space": "s", "nature": "s",
          "toys": "t", "sports": "t", "music": "t", "school": "h", "home": "h", "clothes": "h", "helpers": "p", "feelings": "p", "body": "p", "wild": "a", "kitchen": "f", "places": "pl", "tools": "h", "festivals": "fe", "faces": "a"}

COLOUR = {"r": "Red", "b": "Blue", "g": "Green", "y": "Yellow", "o": "Orange", "p": "Pink", "u": "Purple", "n": "Brown", "k": "Black", "w": "White"}


def words():
    """[(group name, group icon, key, [(name, emoji, colour)])] – a word that has no emoji needs our own drawing (pictures.py)."""
    return GROUPS


def count():
    seen = set()
    for _g, _i, _k, its in GROUPS:
        for n, e, _c in its:
            seen.add((n, e))
    return len(seen)
