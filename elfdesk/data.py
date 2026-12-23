"""Demo accounts and the gift catalogue. Given: do not edit.

The catalogue is loaded into Postgres by ``python -m scripts.seed``.
"""

# Demo sign-in only: a real app would also check a password or a one-time code.
USERS = {
    "noel@example.com": {"user_id": "user_noel", "name": "Noel"},
    "holly@example.com": {"user_id": "user_holly", "name": "Holly"},
    "ivy@example.com": {"user_id": "user_ivy", "name": "Ivy"},
    # Used by scripts/run_scenario.py. Sign in with it to look at the scenario's data.
    "scenario@example.com": {"user_id": "user_scenario", "name": "Scenario"},
}

# (sku, name, category, price in INR, min_age, max_age, tags)
GIFTS = [
    ("TOY-101", "Wooden train set", "toys", 1499, 3, 7, "train wooden classic"),
    ("TOY-102", "Plush reindeer", "toys", 699, 1, 6, "soft plush reindeer cuddly"),
    ("TOY-103", "Remote control car", "toys", 2199, 6, 12, "car racing remote"),
    ("TOY-104", "Dinosaur figure set", "toys", 899, 3, 9, "dinosaur figures"),
    ("TOY-105", "Build-your-own robot kit", "toys", 2499, 8, 14, "robot stem building coding"),
    ("BOK-201", "Illustrated Christmas stories", "books", 549, 4, 9, "stories christmas picture book"),
    ("BOK-202", "Space encyclopedia for kids", "books", 899, 7, 12, "space planets science"),
    ("BOK-203", "Mystery novel box set", "books", 1599, 12, 99, "mystery detective novels"),
    ("BOK-204", "Indian vegetarian cookbook", "books", 1199, 16, 99, "cooking recipes vegetarian"),
    ("BOK-205", "Graphic novel collection", "books", 999, 10, 99, "comics graphic novel"),
    ("GAM-301", "Family board game", "games", 1299, 6, 99, "board game family"),
    ("GAM-302", "1000-piece winter puzzle", "games", 799, 10, 99, "puzzle jigsaw winter"),
    ("GAM-303", "Card game party pack", "games", 599, 8, 99, "cards party"),
    ("GAM-304", "Chess set with wooden board", "games", 1799, 7, 99, "chess strategy wooden"),
    ("COS-401", "Knitted Christmas sweater", "cosy", 1399, 5, 99, "sweater knitted festive"),
    ("COS-402", "Fleece blanket, snowflakes", "cosy", 1099, 0, 99, "blanket fleece snow"),
    ("COS-403", "Woolly socks, set of 3", "cosy", 449, 3, 99, "socks wool"),
    ("COS-404", "Reindeer onesie", "cosy", 1299, 2, 10, "onesie pyjamas reindeer"),
    ("KIT-501", "Gingerbread house kit", "kitchen", 649, 6, 99, "gingerbread baking"),
    ("KIT-502", "Hot chocolate gift box", "kitchen", 899, 8, 99, "chocolate drink treat"),
    ("KIT-503", "Personalised mug", "kitchen", 499, 12, 99, "mug coffee tea"),
    ("KIT-504", "Cookie cutter set", "kitchen", 399, 6, 99, "baking cookies"),
    ("DEC-601", "Star tree topper", "decor", 799, 0, 99, "tree star decoration"),
    ("DEC-602", "Fairy light string, 10 m", "decor", 599, 12, 99, "lights fairy warm"),
    ("DEC-603", "Hand-painted bauble set", "decor", 999, 0, 99, "baubles ornaments"),
    ("ART-701", "Watercolour paint set", "crafts", 849, 6, 99, "painting art watercolour"),
    ("ART-702", "Make-your-own snow globe kit", "crafts", 749, 6, 14, "snow globe craft"),
    ("ART-703", "Knitting starter kit", "crafts", 1199, 10, 99, "knitting wool craft"),
    ("TEC-801", "Kids' headphones", "tech", 1899, 5, 14, "headphones music"),
    ("TEC-802", "Instant camera", "tech", 4999, 10, 99, "camera photos"),
]

# More of the catalogue, so search behaves like a real shop (about 150 gifts in all).
GIFTS += [
    # toys
    ("TOY-106", "Wooden building blocks, 100 pieces", "toys", 1199, 2, 6, "blocks wooden building"),
    ("TOY-107", "Magnetic tiles set", "toys", 2799, 3, 10, "magnetic tiles building stem"),
    ("TOY-108", "Kitchen play set", "toys", 1899, 3, 8, "pretend play kitchen"),
    ("TOY-109", "Doll house with furniture", "toys", 3499, 4, 10, "doll house pretend"),
    ("TOY-110", "Marble run kit", "toys", 1599, 6, 12, "marble run building stem"),
    ("TOY-111", "Kite with dragon print", "toys", 549, 6, 14, "kite outdoor dragon"),
    ("TOY-112", "Wooden puzzle map of India", "toys", 699, 4, 9, "puzzle map india wooden"),
    ("TOY-113", "Solar system mobile kit", "toys", 999, 7, 13, "space planets stem"),
    ("TOY-114", "Stacking rings, wooden", "toys", 449, 1, 3, "baby stacking wooden"),
    ("TOY-115", "Bath toy boats", "toys", 399, 1, 4, "bath boats baby"),
    ("TOY-116", "Ride-on rocking horse", "toys", 3999, 2, 5, "rocking horse ride"),
    ("TOY-117", "Science experiment box", "toys", 1799, 8, 14, "science experiments stem chemistry"),
    ("TOY-118", "Train track expansion pack", "toys", 899, 3, 7, "train tracks wooden"),
    ("TOY-119", "Plush penguin", "toys", 599, 0, 6, "plush penguin soft cuddly"),
    ("TOY-120", "Telescope for beginners", "toys", 3299, 9, 99, "telescope space stars"),
    # books
    ("BOK-206", "Panchatantra stories, illustrated", "books", 499, 5, 10, "stories folk tales india"),
    ("BOK-207", "Young readers' atlas", "books", 799, 8, 14, "atlas maps geography"),
    ("BOK-208", "Dinosaur fact book", "books", 649, 6, 11, "dinosaur facts science"),
    ("BOK-209", "Board books for babies, set of 4", "books", 599, 0, 3, "baby board books"),
    ("BOK-210", "Fantasy trilogy box set", "books", 1899, 13, 99, "fantasy novels series"),
    ("BOK-211", "Indian history for kids", "books", 749, 9, 14, "history india"),
    ("BOK-212", "Learn to code with Python", "books", 899, 11, 18, "coding python programming"),
    ("BOK-213", "Bird watching field guide", "books", 999, 12, 99, "birds nature guide"),
    ("BOK-214", "Poetry collection, hardback", "books", 699, 14, 99, "poetry"),
    ("BOK-215", "Business biographies set", "books", 1499, 18, 99, "biography business"),
    ("BOK-216", "Travel journal", "books", 599, 14, 99, "journal travel notebook"),
    ("BOK-217", "Space adventure comics", "books", 449, 7, 12, "comics space adventure"),
    ("BOK-218", "Mindfulness colouring book", "books", 399, 12, 99, "colouring adult calm"),
    ("BOK-219", "Classic novels set of 5", "books", 1299, 14, 99, "classics novels"),
    ("BOK-220", "Baking cookbook", "books", 899, 14, 99, "baking cooking recipes"),
    # games
    ("GAM-305", "Strategy board game, trading", "games", 2499, 10, 99, "board game strategy"),
    ("GAM-306", "Cooperative board game", "games", 1999, 8, 99, "board game cooperative family"),
    ("GAM-307", "Word game tiles", "games", 899, 8, 99, "word game spelling"),
    ("GAM-308", "Carrom board, full size", "games", 2899, 7, 99, "carrom board traditional"),
    ("GAM-309", "Ludo and snakes and ladders set", "games", 349, 4, 99, "ludo snakes ladders board"),
    ("GAM-310", "500-piece Kerala backwaters puzzle", "games", 649, 9, 99, "puzzle jigsaw"),
    ("GAM-311", "Memory matching cards", "games", 299, 3, 8, "cards memory matching"),
    ("GAM-312", "Rubik's style speed cube", "games", 499, 8, 99, "cube puzzle speed"),
    ("GAM-313", "Murder mystery party kit", "games", 1599, 16, 99, "party mystery game"),
    ("GAM-314", "Dominoes in a tin", "games", 449, 6, 99, "dominoes"),
    ("GAM-315", "Trivia quiz game, India edition", "games", 1099, 12, 99, "quiz trivia party"),
    ("GAM-316", "Backgammon set", "games", 1399, 10, 99, "backgammon board strategy"),
    # cosy
    ("COS-405", "Cashmere-blend scarf", "cosy", 1999, 14, 99, "scarf winter wool"),
    ("COS-406", "Knitted beanie with pom-pom", "cosy", 549, 3, 99, "beanie hat winter"),
    ("COS-407", "Hooded bath towel, bear", "cosy", 699, 0, 6, "towel bath hooded"),
    ("COS-408", "Weighted blanket", "cosy", 3999, 16, 99, "blanket weighted sleep"),
    ("COS-409", "Fluffy slippers", "cosy", 799, 5, 99, "slippers warm"),
    ("COS-410", "Christmas pyjama set", "cosy", 1199, 4, 99, "pyjamas festive"),
    ("COS-411", "Hot water bottle with knit cover", "cosy", 649, 12, 99, "hot water bottle warm"),
    ("COS-412", "Gloves with touchscreen tips", "cosy", 599, 12, 99, "gloves winter"),
    ("COS-413", "Baby sleeping bag", "cosy", 1499, 0, 2, "baby sleep"),
    ("COS-414", "Shawl, hand-woven", "cosy", 2499, 18, 99, "shawl woven"),
    # kitchen
    ("KIT-505", "Spice box, steel masala dabba", "kitchen", 999, 18, 99, "spices masala cooking"),
    ("KIT-506", "Pour-over coffee kit", "kitchen", 1899, 18, 99, "coffee pour over"),
    ("KIT-507", "Assam and Darjeeling tea sampler", "kitchen", 799, 16, 99, "tea sampler"),
    ("KIT-508", "Kids' baking set with apron", "kitchen", 1099, 6, 12, "baking kids apron"),
    ("KIT-509", "Plum cake, 500 g", "kitchen", 549, 4, 99, "cake christmas treat"),
    ("KIT-510", "Dry fruit gift box", "kitchen", 1299, 8, 99, "dry fruits treat"),
    ("KIT-511", "Insulated steel bottle", "kitchen", 899, 8, 99, "bottle steel"),
    ("KIT-512", "Lunch box, three tiers", "kitchen", 749, 5, 99, "lunch box tiffin"),
    ("KIT-513", "Cheese board set", "kitchen", 1699, 18, 99, "cheese board wooden serving"),
    ("KIT-514", "Chocolate making kit", "kitchen", 1199, 10, 99, "chocolate making"),
    # decor
    ("DEC-604", "Advent calendar, wooden", "decor", 1799, 0, 99, "advent calendar christmas"),
    ("DEC-605", "Scented candle set", "decor", 899, 16, 99, "candles scented"),
    ("DEC-606", "Christmas wreath", "decor", 1299, 0, 99, "wreath door christmas"),
    ("DEC-607", "Photo frame collage", "decor", 999, 12, 99, "photo frame"),
    ("DEC-608", "Brass diya set", "decor", 849, 0, 99, "diya brass lamp"),
    ("DEC-609", "Mini Christmas tree, 2 ft", "decor", 1499, 0, 99, "tree christmas"),
    ("DEC-610", "Stocking with name tag", "decor", 449, 0, 99, "stocking christmas"),
    ("DEC-611", "Night lamp, moon", "decor", 1199, 3, 99, "lamp night moon"),
    ("DEC-612", "Indoor plant in ceramic pot", "decor", 899, 14, 99, "plant pot green"),
    ("DEC-613", "Wall clock, wooden", "decor", 1399, 16, 99, "clock wall"),
    # crafts
    ("ART-704", "Clay modelling kit", "crafts", 699, 5, 12, "clay modelling"),
    ("ART-705", "Sketching pencils set", "crafts", 599, 10, 99, "sketching pencils drawing"),
    ("ART-706", "Embroidery starter kit", "crafts", 899, 12, 99, "embroidery sewing"),
    ("ART-707", "Origami paper pack with guide", "crafts", 349, 7, 99, "origami paper"),
    ("ART-708", "Bead jewellery kit", "crafts", 649, 7, 14, "beads jewellery"),
    ("ART-709", "Acrylic paint set with canvas", "crafts", 1299, 12, 99, "painting acrylic canvas"),
    ("ART-710", "Calligraphy pen set", "crafts", 999, 14, 99, "calligraphy pens lettering"),
    ("ART-711", "Pottery painting kit", "crafts", 849, 6, 99, "pottery painting"),
    ("ART-712", "Scrapbook kit", "crafts", 749, 10, 99, "scrapbook memories"),
    ("ART-713", "Crayons and colouring pad", "crafts", 299, 3, 7, "crayons colouring"),
    # tech
    ("TEC-803", "Bluetooth speaker, mini", "tech", 1499, 12, 99, "speaker music bluetooth"),
    ("TEC-804", "Fitness band", "tech", 2499, 14, 99, "fitness band health tracker"),
    ("TEC-805", "E-reader, 6 inch", "tech", 8999, 10, 99, "ereader books reading"),
    ("TEC-806", "Power bank, 10,000 mAh", "tech", 1299, 14, 99, "power bank charger"),
    ("TEC-807", "Kids' smartwatch", "tech", 3499, 6, 12, "watch kids"),
    ("TEC-808", "Wireless earbuds", "tech", 2999, 14, 99, "earbuds music"),
    ("TEC-809", "Digital photo frame", "tech", 4499, 18, 99, "photo frame digital"),
    ("TEC-810", "Coding robot for kids", "tech", 5999, 7, 13, "robot coding stem"),
    ("TEC-811", "Desk lamp with wireless charger", "tech", 2199, 14, 99, "lamp desk charger"),
    ("TEC-812", "Walkie-talkie pair", "tech", 1699, 6, 14, "walkie talkie outdoor"),
    # sports and outdoors
    ("SPO-901", "Football, size 4", "sports", 799, 7, 14, "football sports"),
    ("SPO-902", "Badminton set", "sports", 1199, 8, 99, "badminton racket sports"),
    ("SPO-903", "Kids' cricket kit", "sports", 1899, 6, 12, "cricket bat ball"),
    ("SPO-904", "Yoga mat with strap", "sports", 999, 14, 99, "yoga mat fitness"),
    ("SPO-905", "Skipping rope, digital counter", "sports", 449, 8, 99, "skipping fitness"),
    ("SPO-906", "Inline skates, adjustable", "sports", 3299, 6, 14, "skates skating"),
    ("SPO-907", "Camping lantern", "sports", 899, 12, 99, "camping outdoor lantern"),
    ("SPO-908", "Table tennis bats and balls", "sports", 899, 8, 99, "table tennis"),
    ("SPO-909", "Balance bike", "sports", 2999, 2, 5, "bike balance"),
    ("SPO-910", "Trekking backpack, 30 L", "sports", 2499, 14, 99, "backpack trekking outdoor"),
]

# ---------------------------------------------------------------------------
# Demo data (loaded by scripts/seed.py and scripts/seed_memories.py)
# Noel starts empty: use Noel for the guide's walk-through.
# Holly already has history: past orders, a half-full sack and saved memories.
# Ivy has one past order: use Ivy to try "Forget me" (orders are kept).
# ---------------------------------------------------------------------------
DEMO_ORDERS = {
    "user_holly": [
        [("BOK-201", "Arjun", 1), ("COS-403", "Arjun", 2)],
        [("KIT-503", "Priya", 1), ("DEC-602", "Priya", 1)],
    ],
    "user_ivy": [[("GAM-301", "Sam", 1)]],
}

# (sku, person, quantity) already in Holly's gift sack.
DEMO_SACK = {"user_holly": [("BOK-202", "Arjun", 1), ("KIT-502", "Priya", 1)]}

# Holly's long-term memories: (namespace kind, key, value).
DEMO_MEMORIES = {
    "user_holly": [
        ("people", "arjun", {"name": "Arjun", "relation": "son", "age": 10, "likes": "space and science"}),
        ("people", "priya", {"name": "Priya", "relation": "sister", "age": 29, "likes": "coffee and fairy lights"}),
        ("preferences", "budget", {"value": "under 2,000 per gift"}),
        ("preferences", "avoid", {"value": "no plastic toys"}),
    ],
}
