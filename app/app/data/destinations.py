"""Curated destination dataset for Travel Spotlight.

Static, build-time knowledge (no external API, no DB). Each destination has
exactly 5 hand-picked places. Categories are a fixed set so badge styling
stays consistent: Landmark, Museum, Nature, Neighborhood, Food & Culture,
Religious Site, Viewpoint.
"""
from __future__ import annotations

Place = dict
Destination = dict

DESTINATIONS: list[Destination] = [
    {
        "slug": "paris",
        "display_name": "Paris, France",
        "aliases": ["city of light", "city of lights"],
        "places": [
            {"name": "Eiffel Tower", "category": "Landmark", "description": "The wrought-iron icon of Paris, best seen at dusk when it sparkles on the hour.", "why_visit": "The single most recognizable skyline view in the world."},
            {"name": "Musée du Louvre", "category": "Museum", "description": "The world's largest art museum, home to the Mona Lisa and the Venus de Milo.", "why_visit": "A lifetime of art history under one glass pyramid."},
            {"name": "Montmartre", "category": "Neighborhood", "description": "A hilltop village of cobbled streets, artists' squares, and the white domes of Sacré-Cœur.", "why_visit": "The most romantic, least hurried corner of the city."},
            {"name": "Notre-Dame Cathedral", "category": "Religious Site", "description": "A Gothic masterpiece on the Île de la Cité, still being restored after the 2019 fire.", "why_visit": "800 years of history in one building."},
            {"name": "Seine Riverbanks", "category": "Viewpoint", "description": "The tree-lined quays offer postcard views of the city's bridges and monuments.", "why_visit": "A sunset walk here is Paris at its most cinematic."},
        ],
    },
    {
        "slug": "london",
        "display_name": "London, United Kingdom",
        "aliases": ["london uk", "london england"],
        "places": [
            {"name": "Tower of London", "category": "Landmark", "description": "A nearly 1,000-year-old fortress guarding the Crown Jewels.", "why_visit": "Centuries of royal history and intrigue in one complex."},
            {"name": "British Museum", "category": "Museum", "description": "A vast free collection spanning the Rosetta Stone to the Parthenon marbles.", "why_visit": "Arguably the best free museum on the planet."},
            {"name": "Camden Town", "category": "Neighborhood", "description": "A gritty, colorful market district known for music history and street food.", "why_visit": "London's most eclectic, least polished neighborhood."},
            {"name": "Westminster Abbey", "category": "Religious Site", "description": "The coronation church of British monarchs since 1066.", "why_visit": "Where a thousand years of British history is buried and crowned."},
            {"name": "Sky Garden", "category": "Viewpoint", "description": "A free public garden and observation deck atop 20 Fenchurch Street.", "why_visit": "Skyline views that rival paid attractions, at no cost."},
        ],
    },
    {
        "slug": "rome",
        "display_name": "Rome, Italy",
        "aliases": ["the eternal city"],
        "places": [
            {"name": "Colosseum", "category": "Landmark", "description": "The largest amphitheater ever built, once host to gladiatorial games.", "why_visit": "Ancient Rome's engineering and brutality, still standing."},
            {"name": "Vatican Museums", "category": "Museum", "description": "Miles of papal art collections culminating in the Sistine Chapel ceiling.", "why_visit": "Michelangelo's ceiling alone justifies the trip."},
            {"name": "Trastevere", "category": "Neighborhood", "description": "A cobblestoned, ivy-draped district full of trattorias and nightlife.", "why_visit": "The most authentic, least touristy dinner scene in Rome."},
            {"name": "St. Peter's Basilica", "category": "Religious Site", "description": "The largest church in the world, capped by Michelangelo's dome.", "why_visit": "Climb the dome for the best rooftop view of Rome."},
            {"name": "Piazzale Gianicolo", "category": "Viewpoint", "description": "A hilltop terrace overlooking the entire historic center.", "why_visit": "The classic panoramic photo of Rome's rooftops."},
        ],
    },
    {
        "slug": "florence",
        "display_name": "Florence, Italy",
        "aliases": ["firenze"],
        "places": [
            {"name": "Florence Cathedral (Duomo)", "category": "Landmark", "description": "Brunelleschi's red-tiled dome dominates the city skyline.", "why_visit": "One of the great feats of Renaissance engineering."},
            {"name": "Uffizi Gallery", "category": "Museum", "description": "Botticelli's Birth of Venus and a who's-who of Renaissance masters.", "why_visit": "The single best Renaissance art collection anywhere."},
            {"name": "Oltrarno", "category": "Neighborhood", "description": "The artisan quarter across the river, full of workshops and quiet piazzas.", "why_visit": "Florence without the crowds, still full of craft."},
            {"name": "Basilica of Santa Croce", "category": "Religious Site", "description": "The burial place of Michelangelo, Galileo, and Machiavelli.", "why_visit": "A pantheon of Italian genius under one roof."},
            {"name": "Piazzale Michelangelo", "category": "Viewpoint", "description": "A hilltop square with a sweeping view over the Arno and the Duomo.", "why_visit": "The definitive sunset view of Florence."},
        ],
    },
    {
        "slug": "venice",
        "display_name": "Venice, Italy",
        "aliases": ["venezia"],
        "places": [
            {"name": "St. Mark's Square", "category": "Landmark", "description": "Venice's grand civic square, ringed by arcades and the Basilica.", "why_visit": "The stage set of Venice — arrive early to see it empty."},
            {"name": "Doge's Palace", "category": "Museum", "description": "The Gothic seat of Venetian power, connected to the old prisons by the Bridge of Sighs.", "why_visit": "Venice's political history told through gilded halls."},
            {"name": "Cannaregio", "category": "Neighborhood", "description": "A quieter residential sestiere with the historic Jewish Ghetto and local bacari.", "why_visit": "Real Venetian life, a five-minute walk from the crowds."},
            {"name": "St. Mark's Basilica", "category": "Religious Site", "description": "A Byzantine-domed basilica glittering with centuries of gold mosaic.", "why_visit": "Look up — the ceiling is the whole point."},
            {"name": "Rialto Bridge", "category": "Viewpoint", "description": "The oldest bridge across the Grand Canal, lined with shops.", "why_visit": "The classic Grand Canal photo, day or night."},
        ],
    },
    {
        "slug": "barcelona",
        "display_name": "Barcelona, Spain",
        "aliases": [],
        "places": [
            {"name": "Sagrada Família", "category": "Landmark", "description": "Gaudí's still-unfinished basilica, over 140 years in the making.", "why_visit": "Nothing else on Earth looks like this."},
            {"name": "Museu Picasso", "category": "Museum", "description": "The world's most extensive collection of Picasso's early work.", "why_visit": "See the artist's formative years before the fame."},
            {"name": "Gràcia", "category": "Neighborhood", "description": "A former village turned bohemian quarter of leafy plazas and indie shops.", "why_visit": "Barcelona's most local, least touristy nightlife."},
            {"name": "Sagrada Família Crypt", "category": "Religious Site", "description": "The original neo-Gothic crypt beneath Gaudí's basilica.", "why_visit": "A quieter, older layer of the same masterpiece above."},
            {"name": "Bunkers del Carmel", "category": "Viewpoint", "description": "A former anti-aircraft position turned locals' favorite sunset spot.", "why_visit": "The best 360° view of the city, without the tour buses."},
        ],
    },
    {
        "slug": "amsterdam",
        "display_name": "Amsterdam, Netherlands",
        "aliases": ["holland"],
        "places": [
            {"name": "Anne Frank House", "category": "Landmark", "description": "The canal-house annex where Anne Frank hid and wrote her diary.", "why_visit": "One of the most powerful historical sites in Europe."},
            {"name": "Rijksmuseum", "category": "Museum", "description": "The Dutch national museum, home to Rembrandt's Night Watch.", "why_visit": "The Dutch Golden Age, painting by painting."},
            {"name": "Jordaan", "category": "Neighborhood", "description": "A former working-class district now full of narrow canals and boutiques.", "why_visit": "The prettiest place to just wander without a plan."},
            {"name": "Westerkerk", "category": "Religious Site", "description": "A Protestant church with the city's tallest tower, near Anne Frank's hiding place.", "why_visit": "Climb the tower for a rooftop view of the canal ring."},
            {"name": "A'DAM Lookout", "category": "Viewpoint", "description": "A rotating observation deck across the water from Centraal Station.", "why_visit": "A wide-angle view over Amsterdam's canal grid."},
        ],
    },
    {
        "slug": "berlin",
        "display_name": "Berlin, Germany",
        "aliases": [],
        "places": [
            {"name": "Brandenburg Gate", "category": "Landmark", "description": "The 18th-century gate that became the symbol of a reunified Germany.", "why_visit": "Where Cold War history literally came down."},
            {"name": "Museum Island", "category": "Museum", "description": "Five major museums, including the Pergamon, clustered on a Spree island.", "why_visit": "A UNESCO-listed concentration of world-class antiquities."},
            {"name": "Kreuzberg", "category": "Neighborhood", "description": "A graffiti-lined, multicultural district famous for nightlife and street food.", "why_visit": "The pulse of modern Berlin's counterculture."},
            {"name": "Berlin Cathedral", "category": "Religious Site", "description": "A domed Protestant cathedral overlooking the Spree and Museum Island.", "why_visit": "Climb the dome for one of the best skyline views in the city."},
            {"name": "Teufelsberg", "category": "Viewpoint", "description": "An artificial hill topped with an abandoned Cold War listening station.", "why_visit": "Eerie, graffiti-covered, and unlike any other viewpoint in Europe."},
        ],
    },
    {
        "slug": "prague",
        "display_name": "Prague, Czech Republic",
        "aliases": ["czechia"],
        "places": [
            {"name": "Prague Castle", "category": "Landmark", "description": "The largest ancient castle complex in the world, seat of Czech rulers for a millennium.", "why_visit": "A castle, a cathedral, and a city view, all in one ticket."},
            {"name": "Museum of Communism", "category": "Museum", "description": "A sharp, sometimes wry look at four decades of Czech life under communism.", "why_visit": "Essential context for the country's recent past."},
            {"name": "Malá Strana", "category": "Neighborhood", "description": "The Lesser Town's baroque palaces and quiet, sloping lanes below the castle.", "why_visit": "Prague's most photogenic, least crowded quarter."},
            {"name": "St. Vitus Cathedral", "category": "Religious Site", "description": "A soaring Gothic cathedral inside the castle walls, burial site of Czech kings.", "why_visit": "The spiritual and architectural heart of Prague."},
            {"name": "Letná Park", "category": "Viewpoint", "description": "A hilltop park across the river with a giant metronome and skyline views.", "why_visit": "A local's sunset spot overlooking the Vltava and Old Town."},
        ],
    },
    {
        "slug": "vienna",
        "display_name": "Vienna, Austria",
        "aliases": ["wien"],
        "places": [
            {"name": "Schönbrunn Palace", "category": "Landmark", "description": "The 1,441-room summer palace of the Habsburgs, with formal gardens.", "why_visit": "Imperial grandeur on the scale of Versailles."},
            {"name": "Kunsthistorisches Museum", "category": "Museum", "description": "One of the world's great art museums, rich in Bruegel and Habsburg treasures.", "why_visit": "A masterpiece collection inside a masterpiece building."},
            {"name": "Naschmarkt", "category": "Neighborhood", "description": "Vienna's largest market street, lined with food stalls and weekend flea markets.", "why_visit": "The best place to eat your way through the city."},
            {"name": "St. Stephen's Cathedral", "category": "Religious Site", "description": "The Gothic cathedral at Vienna's heart, with a distinctive tiled roof.", "why_visit": "The symbolic center of the city for over 800 years."},
            {"name": "Danube Tower", "category": "Viewpoint", "description": "A 252-meter tower with a rotating café and observation deck.", "why_visit": "The widest view of Vienna and the Danube available."},
        ],
    },
    {
        "slug": "istanbul",
        "display_name": "Istanbul, Turkey",
        "aliases": ["constantinople"],
        "places": [
            {"name": "Hagia Sophia", "category": "Landmark", "description": "Byzantine cathedral turned mosque turned museum turned mosque again, standing since 537 AD.", "why_visit": "1,500 years of religious and imperial history in one dome."},
            {"name": "Topkapi Palace", "category": "Museum", "description": "The opulent former residence of Ottoman sultans, overlooking the Bosphorus.", "why_visit": "Ottoman power and treasure on full display."},
            {"name": "Kadıköy", "category": "Neighborhood", "description": "A lively Asian-side district known for street art, food, and a laid-back market scene.", "why_visit": "Istanbul's most local, least touristy side of the Bosphorus."},
            {"name": "Blue Mosque", "category": "Religious Site", "description": "An active mosque famed for its six minarets and hand-painted blue tiles.", "why_visit": "One of the most beautiful interiors of any working mosque."},
            {"name": "Galata Tower", "category": "Viewpoint", "description": "A medieval stone tower with a 360° observation deck over the old city.", "why_visit": "The best single view of where Europe meets Asia."},
        ],
    },
    {
        "slug": "athens",
        "display_name": "Athens, Greece",
        "aliases": [],
        "places": [
            {"name": "The Acropolis", "category": "Landmark", "description": "The ancient citadel crowned by the Parthenon, visible from across the city.", "why_visit": "The birthplace of Western architecture and democracy."},
            {"name": "Acropolis Museum", "category": "Museum", "description": "A glass-and-concrete museum built directly over ancient ruins, displaying Parthenon marbles.", "why_visit": "Context for the Acropolis you just climbed."},
            {"name": "Plaka", "category": "Neighborhood", "description": "The old town beneath the Acropolis, all neoclassical houses and taverna courtyards.", "why_visit": "The most charming base for exploring ancient Athens."},
            {"name": "Temple of Olympian Zeus", "category": "Religious Site", "description": "The towering columns of what was once Greece's largest temple.", "why_visit": "A ruin that conveys scale better than any photo."},
            {"name": "Lycabettus Hill", "category": "Viewpoint", "description": "The highest point in Athens, reachable by funicular.", "why_visit": "A sunset view over the entire city and the Acropolis."},
        ],
    },
    {
        "slug": "santorini",
        "display_name": "Santorini, Greece",
        "aliases": ["thira"],
        "places": [
            {"name": "Oia", "category": "Landmark", "description": "The whitewashed clifftop village famous for the world's most photographed sunset.", "why_visit": "The single most iconic view in the Greek islands."},
            {"name": "Akrotiri Archaeological Site", "category": "Museum", "description": "A Bronze Age settlement preserved under volcanic ash, dubbed the 'Minoan Pompeii'.", "why_visit": "A frozen-in-time city, 3,600 years old."},
            {"name": "Imerovigli", "category": "Neighborhood", "description": "A quieter clifftop village between Fira and Oia, with the same caldera views.", "why_visit": "Santorini's views without Oia's crowds."},
            {"name": "Panagia Episkopi", "category": "Religious Site", "description": "A Byzantine church in Mesa Gonia dating back nearly a thousand years.", "why_visit": "A quieter, older side of the island's religious history."},
            {"name": "Skaros Rock", "category": "Viewpoint", "description": "A rocky promontory and former Venetian fortress site above the caldera.", "why_visit": "A caldera view with none of the sunset crowds."},
        ],
    },
    {
        "slug": "lisbon",
        "display_name": "Lisbon, Portugal",
        "aliases": ["lisboa"],
        "places": [
            {"name": "Belém Tower", "category": "Landmark", "description": "A fortified 16th-century tower marking the start of the Age of Discovery voyages.", "why_visit": "The gateway monument of Portugal's golden age of exploration."},
            {"name": "National Tile Museum", "category": "Museum", "description": "A museum inside a former convent dedicated to Portugal's azulejo tile tradition.", "why_visit": "A beautiful, underrated look at Portuguese craft."},
            {"name": "Alfama", "category": "Neighborhood", "description": "The oldest district in Lisbon, a maze of tiled alleys and fado music bars.", "why_visit": "The soul of the city, best explored on foot and by ear."},
            {"name": "Jerónimos Monastery", "category": "Religious Site", "description": "An UNESCO-listed Manueline monastery funded by spice-trade riches.", "why_visit": "Portugal's most spectacular religious building."},
            {"name": "Miradouro da Senhora do Monte", "category": "Viewpoint", "description": "Lisbon's highest viewpoint, overlooking the castle and the Tagus River.", "why_visit": "The widest panoramic view in the city, and usually uncrowded."},
        ],
    },
    {
        "slug": "dublin",
        "display_name": "Dublin, Ireland",
        "aliases": [],
        "places": [
            {"name": "Trinity College & the Book of Kells", "category": "Landmark", "description": "Ireland's oldest university, home to the illuminated 9th-century manuscript.", "why_visit": "A thousand-year-old book and a stunning historic library in one stop."},
            {"name": "Guinness Storehouse", "category": "Museum", "description": "A seven-story museum on the site of the original Guinness brewery.", "why_visit": "The best rooftop bar view in Dublin comes with your ticket."},
            {"name": "Temple Bar", "category": "Neighborhood", "description": "Dublin's cobbled cultural quarter, dense with pubs and live traditional music.", "why_visit": "The liveliest few blocks in the city after dark."},
            {"name": "Christ Church Cathedral", "category": "Religious Site", "description": "A medieval cathedral with a crypt dating to the Viking era.", "why_visit": "Dublin's oldest building, still in active use."},
            {"name": "Howth Head", "category": "Viewpoint", "description": "A cliff-walk peninsula just outside the city with sweeping sea views.", "why_visit": "Dramatic coastline a short DART ride from downtown."},
        ],
    },
    {
        "slug": "edinburgh",
        "display_name": "Edinburgh, Scotland",
        "aliases": [],
        "places": [
            {"name": "Edinburgh Castle", "category": "Landmark", "description": "A fortress perched on an extinct volcano, dominating the city skyline.", "why_visit": "Scotland's most historic and most photographed building."},
            {"name": "National Museum of Scotland", "category": "Museum", "description": "A free museum spanning natural history, world cultures, and Scottish innovation.", "why_visit": "Genuinely excellent and genuinely free."},
            {"name": "Stockbridge", "category": "Neighborhood", "description": "A leafy riverside village-within-the-city known for its Sunday market.", "why_visit": "Edinburgh's most charming, least touristy neighborhood."},
            {"name": "St. Giles' Cathedral", "category": "Religious Site", "description": "The historic mother church of Scottish Presbyterianism on the Royal Mile.", "why_visit": "Gothic architecture right in the heart of the Old Town."},
            {"name": "Arthur's Seat", "category": "Viewpoint", "description": "An extinct volcano and the highest point in Edinburgh, an easy hike from downtown.", "why_visit": "The best 360° view of the city, sea, and hills for free."},
        ],
    },
    {
        "slug": "iceland",
        "display_name": "Iceland",
        "aliases": ["reykjavik"],
        "places": [
            {"name": "Golden Circle", "category": "Nature", "description": "A day-trip route linking Þingvellir National Park, Geysir, and Gullfoss waterfall.", "why_visit": "Iceland's greatest hits in a single, accessible loop."},
            {"name": "Blue Lagoon", "category": "Nature", "description": "A geothermal spa with milky-blue, mineral-rich water near Reykjavík.", "why_visit": "Iceland's most relaxing, most photographed hot spring."},
            {"name": "Hallgrímskirkja", "category": "Religious Site", "description": "Reykjavík's rocket-ship-shaped Lutheran church, the tallest building in the city.", "why_visit": "Take the elevator up for the best view of Reykjavík's rooftops."},
            {"name": "Jökulsárlón Glacier Lagoon", "category": "Nature", "description": "A glacial lake dotted with drifting icebergs on the south coast.", "why_visit": "One of the most surreal landscapes on Earth."},
            {"name": "Skógafoss", "category": "Viewpoint", "description": "A thunderous 60-meter waterfall with a staircase to a clifftop view.", "why_visit": "Iceland's waterfalls, distilled into one unforgettable stop."},
        ],
    },
    {
        "slug": "new-york-city",
        "display_name": "New York City, USA",
        "aliases": ["nyc", "the big apple", "new york"],
        "places": [
            {"name": "Statue of Liberty & Ellis Island", "category": "Landmark", "description": "The harbor monument and immigration museum that symbolize the American story.", "why_visit": "The most iconic silhouette in the country."},
            {"name": "The Metropolitan Museum of Art", "category": "Museum", "description": "One of the largest and most encyclopedic art museums in the world.", "why_visit": "You could spend a week here and still miss things."},
            {"name": "Greenwich Village", "category": "Neighborhood", "description": "A historic bohemian quarter of tree-lined streets, jazz clubs, and townhouses.", "why_visit": "The most walkable, least high-rise part of Manhattan."},
            {"name": "St. Patrick's Cathedral", "category": "Religious Site", "description": "A neo-Gothic cathedral standing amid the skyscrapers of Midtown.", "why_visit": "A striking contrast of old stone against glass towers."},
            {"name": "Top of the Rock", "category": "Viewpoint", "description": "The observation deck at Rockefeller Center, facing the Empire State Building.", "why_visit": "Many say the better skyline photo than the Empire State itself."},
        ],
    },
    {
        "slug": "san-francisco",
        "display_name": "San Francisco, USA",
        "aliases": ["sf", "the bay area"],
        "places": [
            {"name": "Golden Gate Bridge", "category": "Landmark", "description": "The Art Deco suspension bridge spanning the entrance to San Francisco Bay.", "why_visit": "Walk or bike across for the classic fog-wrapped view."},
            {"name": "de Young Museum", "category": "Museum", "description": "A fine arts museum in Golden Gate Park with a striking tower observation deck.", "why_visit": "Free rooftop views paired with a serious art collection."},
            {"name": "Mission District", "category": "Neighborhood", "description": "A vibrant Latino-rooted neighborhood known for murals and taquerias.", "why_visit": "The most colorful, food-forward part of the city."},
            {"name": "Mission Dolores", "category": "Religious Site", "description": "The oldest surviving structure in San Francisco, an 18th-century Spanish mission.", "why_visit": "The literal founding site of the city."},
            {"name": "Twin Peaks", "category": "Viewpoint", "description": "Twin hilltops offering a 360° view over the entire city and bay.", "why_visit": "The best free panoramic view in San Francisco."},
        ],
    },
    {
        "slug": "los-angeles",
        "display_name": "Los Angeles, USA",
        "aliases": ["la", "l.a."],
        "places": [
            {"name": "Griffith Observatory", "category": "Landmark", "description": "An Art Deco observatory with the Hollywood Sign visible from its lawn.", "why_visit": "Free telescopes and the best skyline-plus-sign view in the city."},
            {"name": "The Getty Center", "category": "Museum", "description": "A hilltop art museum and garden complex reachable by a free tram.", "why_visit": "World-class art, architecture, and views, all for free."},
            {"name": "Venice Beach", "category": "Neighborhood", "description": "A boardwalk neighborhood famous for street performers, murals, and Muscle Beach.", "why_visit": "LA's most eccentric, most photogenic strip of coastline."},
            {"name": "Self-Realization Fellowship Lake Shrine", "category": "Religious Site", "description": "A serene meditation garden in Pacific Palisades open to all faiths.", "why_visit": "An unexpectedly peaceful escape minutes from the coast."},
            {"name": "Runyon Canyon", "category": "Viewpoint", "description": "A popular hiking trail with sweeping views from Hollywood to the ocean.", "why_visit": "The classic LA hike-with-a-view, done by locals daily."},
        ],
    },
    {
        "slug": "chicago",
        "display_name": "Chicago, USA",
        "aliases": ["the windy city", "chi-town"],
        "places": [
            {"name": "Cloud Gate (The Bean)", "category": "Landmark", "description": "Anish Kapoor's mirrored sculpture in Millennium Park reflecting the skyline.", "why_visit": "Chicago's most photographed piece of public art."},
            {"name": "Art Institute of Chicago", "category": "Museum", "description": "One of the largest art museums in the US, holding American Gothic and Nighthawks.", "why_visit": "A concentrated, world-class collection in a walkable downtown."},
            {"name": "Wicker Park", "category": "Neighborhood", "description": "A former industrial district turned indie-music and vintage-shopping hub.", "why_visit": "Chicago's most creative, least corporate neighborhood."},
            {"name": "Fourth Presbyterian Church", "category": "Religious Site", "description": "A Gothic Revival church tucked beside the Magnificent Mile's high-rises.", "why_visit": "A quiet stone courtyard amid the busiest shopping street."},
            {"name": "360 Chicago Observation Deck", "category": "Viewpoint", "description": "A 94th-floor observation deck with a tilting glass ledge over Michigan Avenue.", "why_visit": "Lake Michigan and the skyline in one sweeping view."},
        ],
    },
    {
        "slug": "washington-dc",
        "display_name": "Washington, DC, USA",
        "aliases": ["dc", "washington dc", "the district"],
        "places": [
            {"name": "Lincoln Memorial", "category": "Landmark", "description": "The neoclassical monument overlooking the Reflecting Pool and National Mall.", "why_visit": "The site of some of the most consequential speeches in US history."},
            {"name": "Smithsonian National Air and Space Museum", "category": "Museum", "description": "The world's largest collection of historic aircraft and spacecraft, free to enter.", "why_visit": "Free, world-class, and genuinely awe-inspiring for any age."},
            {"name": "Georgetown", "category": "Neighborhood", "description": "DC's oldest neighborhood, all cobblestone streets, rowhouses, and the C&O Canal.", "why_visit": "The most historic, least government-building part of the city."},
            {"name": "Washington National Cathedral", "category": "Religious Site", "description": "A Gothic cathedral that hosts state funerals and interfaith services.", "why_visit": "Soaring architecture rivaling Europe's great cathedrals."},
            {"name": "Washington Monument", "category": "Viewpoint", "description": "The obelisk at the center of the National Mall, with an observation deck near its top.", "why_visit": "A 360° view over the entire Mall and monuments."},
        ],
    },
    {
        "slug": "toronto",
        "display_name": "Toronto, Canada",
        "aliases": [],
        "places": [
            {"name": "CN Tower", "category": "Landmark", "description": "A 553-meter communications tower with a glass floor and EdgeWalk experience.", "why_visit": "For decades the tallest freestanding structure in the Western Hemisphere."},
            {"name": "Royal Ontario Museum", "category": "Museum", "description": "Canada's largest museum, covering natural history and world cultures.", "why_visit": "A striking crystal-shaped addition houses genuinely deep collections."},
            {"name": "Kensington Market", "category": "Neighborhood", "description": "A bohemian, multicultural market district of vintage shops and food stalls.", "why_visit": "Toronto's most eclectic, least chain-store neighborhood."},
            {"name": "St. Michael's Cathedral Basilica", "category": "Religious Site", "description": "A Gothic Revival cathedral at the heart of downtown Toronto.", "why_visit": "A striking historic building among the modern towers."},
            {"name": "Toronto Islands", "category": "Viewpoint", "description": "A car-free archipelago just offshore with the city's best skyline view.", "why_visit": "The classic Toronto skyline photo, from the water looking back."},
        ],
    },
    {
        "slug": "vancouver",
        "display_name": "Vancouver, Canada",
        "aliases": [],
        "places": [
            {"name": "Stanley Park", "category": "Nature", "description": "A 1,000-acre urban park with an oceanfront seawall loop and totem poles.", "why_visit": "Old-growth forest and ocean views minutes from downtown."},
            {"name": "Museum of Anthropology", "category": "Museum", "description": "A UBC museum celebrated for its Northwest Coast First Nations collections.", "why_visit": "One of the best places anywhere to see Indigenous Pacific Northwest art."},
            {"name": "Granville Island", "category": "Neighborhood", "description": "A former industrial peninsula turned public market and artisan studio district.", "why_visit": "The best food-and-craft browsing in the city, by the water."},
            {"name": "Chinese Buddhist Temple (Kuan Yin)", "category": "Religious Site", "description": "A vividly decorated temple complex in the Fraserview neighborhood.", "why_visit": "A vibrant, lesser-known cultural landmark outside downtown."},
            {"name": "Grouse Mountain", "category": "Viewpoint", "description": "A gondola-accessed peak overlooking the city, harbor, and coastal mountains.", "why_visit": "The most dramatic view of Vancouver's mountains-meet-ocean setting."},
        ],
    },
    {
        "slug": "mexico-city",
        "display_name": "Mexico City, Mexico",
        "aliases": ["cdmx"],
        "places": [
            {"name": "Templo Mayor", "category": "Landmark", "description": "The excavated ruins of the main Aztec temple, right beside the Zócalo.", "why_visit": "The pre-Hispanic city beneath the modern capital, unearthed."},
            {"name": "Museo Frida Kahlo", "category": "Museum", "description": "The 'Casa Azul' where Frida Kahlo was born, lived, and died.", "why_visit": "An intimate look inside one of the 20th century's great artists."},
            {"name": "Coyoacán", "category": "Neighborhood", "description": "A colonial-era borough of cobblestone plazas, markets, and colorful houses.", "why_visit": "Mexico City's most charming, village-like neighborhood."},
            {"name": "Metropolitan Cathedral", "category": "Religious Site", "description": "The largest cathedral in the Americas, built atop an Aztec sacred site.", "why_visit": "Centuries of layered history in the heart of the Zócalo."},
            {"name": "Torre Latinoamericana", "category": "Viewpoint", "description": "A mid-century skyscraper with an observation deck over the historic center.", "why_visit": "A sweeping view over one of the largest cities in the world."},
        ],
    },
    {
        "slug": "rio-de-janeiro",
        "display_name": "Rio de Janeiro, Brazil",
        "aliases": ["rio"],
        "places": [
            {"name": "Christ the Redeemer", "category": "Landmark", "description": "The Art Deco statue crowning Corcovado mountain, one of the New Seven Wonders.", "why_visit": "The defining symbol of Rio, with a view to match."},
            {"name": "Museu do Amanhã", "category": "Museum", "description": "A striking waterfront science museum focused on sustainability and the future.", "why_visit": "Rio's most architecturally ambitious modern building."},
            {"name": "Santa Teresa", "category": "Neighborhood", "description": "A hillside bohemian district of tram tracks, artist studios, and colonial houses.", "why_visit": "Rio's most artistic, least beach-focused neighborhood."},
            {"name": "Igreja de São Francisco da Penitência", "category": "Religious Site", "description": "A baroque church famed for its gold-leaf interior in the old city center.", "why_visit": "One of the most opulent baroque interiors in South America."},
            {"name": "Sugarloaf Mountain", "category": "Viewpoint", "description": "A granite peak reached by cable car, overlooking the bay and beaches.", "why_visit": "The best coastal panorama in a city famous for them."},
        ],
    },
    {
        "slug": "buenos-aires",
        "display_name": "Buenos Aires, Argentina",
        "aliases": [],
        "places": [
            {"name": "Recoleta Cemetery", "category": "Landmark", "description": "An open-air museum of elaborate mausoleums, including Eva Perón's tomb.", "why_visit": "One of the most beautiful cemeteries in the world."},
            {"name": "MALBA", "category": "Museum", "description": "The Museum of Latin American Art, spanning the region's modern masters.", "why_visit": "The best single stop for Latin American art in the city."},
            {"name": "San Telmo", "category": "Neighborhood", "description": "Buenos Aires' oldest barrio, known for tango, antiques, and a Sunday street fair.", "why_visit": "The most atmospheric neighborhood for tango and history."},
            {"name": "Buenos Aires Metropolitan Cathedral", "category": "Religious Site", "description": "The neoclassical cathedral where Pope Francis once served as archbishop.", "why_visit": "A striking facade facing the historic Plaza de Mayo."},
            {"name": "Puente de la Mujer Waterfront", "category": "Viewpoint", "description": "A modern footbridge and promenade in the redeveloped Puerto Madero district.", "why_visit": "The best contrast of old and new Buenos Aires skylines."},
        ],
    },
    {
        "slug": "cusco",
        "display_name": "Cusco, Peru",
        "aliases": ["machu picchu"],
        "places": [
            {"name": "Machu Picchu", "category": "Landmark", "description": "The 15th-century Inca citadel set high in the Andes above the Urubamba River.", "why_visit": "The single most awe-inspiring ancient site in the Americas."},
            {"name": "Museo Inka", "category": "Museum", "description": "A colonial-mansion museum housing one of Peru's best Inca artifact collections.", "why_visit": "Essential context before or after visiting Machu Picchu."},
            {"name": "San Blas", "category": "Neighborhood", "description": "Cusco's steep, artisan quarter of narrow lanes and craft workshops.", "why_visit": "The most charming, least crowded part of the historic center."},
            {"name": "Qorikancha (Temple of the Sun)", "category": "Religious Site", "description": "The Inca Empire's most important temple, now topped by a colonial church.", "why_visit": "Inca stonework and Spanish colonial architecture, fused."},
            {"name": "Sacsayhuamán", "category": "Viewpoint", "description": "A massive Inca fortress on a hill overlooking Cusco's rooftops.", "why_visit": "Monumental stonework with a view over the whole city."},
        ],
    },
    {
        "slug": "tokyo",
        "display_name": "Tokyo, Japan",
        "aliases": [],
        "places": [
            {"name": "Senso-ji Temple", "category": "Religious Site", "description": "Tokyo's oldest temple, approached through the bustling Nakamise shopping street.", "why_visit": "The most iconic traditional scene in a hyper-modern city."},
            {"name": "teamLab Planets", "category": "Museum", "description": "An immersive digital art museum you walk through barefoot, often through water.", "why_visit": "Unlike any museum experience elsewhere in the world."},
            {"name": "Shimokitazawa", "category": "Neighborhood", "description": "A bohemian district of vintage shops, indie theaters, and tiny bars.", "why_visit": "Tokyo's most creative, least corporate neighborhood."},
            {"name": "Meiji Shrine", "category": "Religious Site", "description": "A forested Shinto shrine dedicated to Emperor Meiji, minutes from Harajuku.", "why_visit": "A tranquil forest inside one of the busiest districts in Tokyo."},
            {"name": "Shibuya Sky", "category": "Viewpoint", "description": "An open-air rooftop observation deck above the Shibuya Crossing.", "why_visit": "The best view of Tokyo's famous scramble crossing and skyline."},
        ],
    },
    {
        "slug": "kyoto",
        "display_name": "Kyoto, Japan",
        "aliases": [],
        "places": [
            {"name": "Fushimi Inari Taisha", "category": "Religious Site", "description": "A mountainside shrine famous for its thousands of vermilion torii gates.", "why_visit": "The single most photographed spot in Kyoto, for good reason."},
            {"name": "Kyoto National Museum", "category": "Museum", "description": "A museum of Japanese art and antiquities spanning prehistory to the 19th century.", "why_visit": "The deep cultural context behind everything else you'll see in Kyoto."},
            {"name": "Gion", "category": "Neighborhood", "description": "The historic geisha district of wooden teahouses and lantern-lit lanes.", "why_visit": "The best chance to glimpse Kyoto's living traditional culture."},
            {"name": "Kinkaku-ji (Golden Pavilion)", "category": "Landmark", "description": "A Zen temple covered in gold leaf, reflected perfectly in its pond.", "why_visit": "One of the most beautiful buildings in Japan."},
            {"name": "Arashiyama Bamboo Grove", "category": "Nature", "description": "A towering, sound-filled path through dense bamboo on Kyoto's outskirts.", "why_visit": "An otherworldly walk unlike anywhere else in the city."},
        ],
    },
    {
        "slug": "osaka",
        "display_name": "Osaka, Japan",
        "aliases": [],
        "places": [
            {"name": "Osaka Castle", "category": "Landmark", "description": "A rebuilt 16th-century castle set in a park with cherry trees and a moat.", "why_visit": "The most historic skyline anchor in the city."},
            {"name": "Osaka Museum of History", "category": "Museum", "description": "A museum with panoramic city views, built atop ancient palace ruins.", "why_visit": "History and skyline views in the same building."},
            {"name": "Dotonbori", "category": "Neighborhood", "description": "A neon-lit canal-side district packed with street food and giant illuminated signs.", "why_visit": "The most energetic, most photographed nightlife strip in Japan."},
            {"name": "Shitennō-ji Temple", "category": "Religious Site", "description": "One of Japan's oldest official temples, founded in 593 AD.", "why_visit": "A rare glimpse of Japan's very earliest Buddhist architecture."},
            {"name": "Umeda Sky Building", "category": "Viewpoint", "description": "A twin-tower complex with an open-air 'Floating Garden' observatory on top.", "why_visit": "A striking architectural view over all of Osaka."},
        ],
    },
    {
        "slug": "seoul",
        "display_name": "Seoul, South Korea",
        "aliases": [],
        "places": [
            {"name": "Gyeongbokgung Palace", "category": "Landmark", "description": "The largest of Seoul's Five Grand Palaces, with a changing-of-the-guard ceremony.", "why_visit": "The grandest surviving monument of the Joseon dynasty."},
            {"name": "National Museum of Korea", "category": "Museum", "description": "The country's flagship museum, covering millennia of Korean history and art.", "why_visit": "The single best overview of Korean civilization."},
            {"name": "Bukchon Hanok Village", "category": "Neighborhood", "description": "A hillside neighborhood of traditional hanok houses between two palaces.", "why_visit": "Seoul's most photogenic traditional streetscape."},
            {"name": "Jogyesa Temple", "category": "Religious Site", "description": "The leading Buddhist temple in central Seoul, lively during lantern festivals.", "why_visit": "A serene temple courtyard amid downtown skyscrapers."},
            {"name": "N Seoul Tower", "category": "Viewpoint", "description": "A communications tower atop Namsan Mountain with a 360° observation deck.", "why_visit": "The classic panoramic view of the entire city."},
        ],
    },
    {
        "slug": "beijing",
        "display_name": "Beijing, China",
        "aliases": ["peking"],
        "places": [
            {"name": "The Great Wall (Mutianyu)", "category": "Landmark", "description": "One of the best-preserved, least crowded sections of the Great Wall, near Beijing.", "why_visit": "The most famous structure on Earth, in an accessible day trip."},
            {"name": "Palace Museum (Forbidden City)", "category": "Museum", "description": "The former imperial palace, with nearly 1,000 buildings across 180 acres.", "why_visit": "600 years of imperial China behind one set of red walls."},
            {"name": "Hutong Districts", "category": "Neighborhood", "description": "Narrow alleyways of traditional courtyard homes near the city center.", "why_visit": "Old Beijing life, still standing amid the skyscrapers."},
            {"name": "Temple of Heaven", "category": "Religious Site", "description": "A Ming-dynasty complex where emperors once prayed for good harvests.", "why_visit": "Some of the finest religious architecture in China."},
            {"name": "Jingshan Park", "category": "Viewpoint", "description": "An artificial hill just north of the Forbidden City, built from its excavated earth.", "why_visit": "The single best view straight down over the Forbidden City's rooftops."},
        ],
    },
    {
        "slug": "shanghai",
        "display_name": "Shanghai, China",
        "aliases": [],
        "places": [
            {"name": "The Bund", "category": "Landmark", "description": "A waterfront promenade of colonial-era buildings facing Pudong's futuristic skyline.", "why_visit": "Old and new Shanghai, face to face across the river."},
            {"name": "Shanghai Museum", "category": "Museum", "description": "A leading museum of Chinese ancient art, bronze, ceramics, and calligraphy.", "why_visit": "A deep, well-curated introduction to Chinese art history."},
            {"name": "Tianzifang", "category": "Neighborhood", "description": "A maze of shikumen alleyways turned boutiques, galleries, and cafes.", "why_visit": "Old Shanghai architecture repurposed with real character."},
            {"name": "Jing'an Temple", "category": "Religious Site", "description": "A gold-topped Buddhist temple standing amid Shanghai's shopping district.", "why_visit": "A striking splash of gold against the surrounding skyscrapers."},
            {"name": "Shanghai Tower Observation Deck", "category": "Viewpoint", "description": "One of the world's tallest buildings, with an observatory near the top.", "why_visit": "A view over the entire Pudong skyline and beyond."},
        ],
    },
    {
        "slug": "hong-kong",
        "display_name": "Hong Kong",
        "aliases": ["hk"],
        "places": [
            {"name": "Victoria Peak", "category": "Viewpoint", "description": "Hong Kong Island's highest point, reached by a historic funicular tram.", "why_visit": "The most famous skyline view in Asia."},
            {"name": "Hong Kong Museum of History", "category": "Museum", "description": "A museum tracing 400 million years of natural and cultural history.", "why_visit": "Genuinely thorough context on how the city became what it is."},
            {"name": "Sham Shui Po", "category": "Neighborhood", "description": "A working-class district of electronics markets and old-school street food.", "why_visit": "The most authentic, least polished side of Hong Kong."},
            {"name": "Man Mo Temple", "category": "Religious Site", "description": "A 19th-century temple famous for its giant incense coils hanging from the ceiling.", "why_visit": "A striking, atmospheric contrast to the city's glass towers."},
            {"name": "Tian Tan Buddha (Big Buddha)", "category": "Landmark", "description": "A giant bronze Buddha statue on Lantau Island, reached by cable car.", "why_visit": "A monumental statue paired with a scenic cable car ride."},
        ],
    },
    {
        "slug": "singapore",
        "display_name": "Singapore",
        "aliases": [],
        "places": [
            {"name": "Gardens by the Bay", "category": "Landmark", "description": "A futuristic park of Supertree structures and climate-controlled biodomes.", "why_visit": "Singapore's most surreal, most photographed skyline feature."},
            {"name": "National Gallery Singapore", "category": "Museum", "description": "The world's largest collection of Southeast Asian modern art.", "why_visit": "Housed in two beautifully restored colonial-era buildings."},
            {"name": "Tiong Bahru", "category": "Neighborhood", "description": "A 1930s Art Deco housing estate turned hip cafe and bookshop district.", "why_visit": "Singapore's most charming, least mall-like neighborhood."},
            {"name": "Sri Mariamman Temple", "category": "Religious Site", "description": "Singapore's oldest Hindu temple, with an elaborately sculpted gopuram tower.", "why_visit": "A vivid burst of color in the middle of Chinatown."},
            {"name": "Marina Bay Sands SkyPark", "category": "Viewpoint", "description": "An observation deck atop the iconic three-tower hotel, with an infinity pool.", "why_visit": "The definitive view of the Marina Bay skyline."},
        ],
    },
    {
        "slug": "bangkok",
        "display_name": "Bangkok, Thailand",
        "aliases": [],
        "places": [
            {"name": "Grand Palace", "category": "Landmark", "description": "The dazzling former royal residence, including the Temple of the Emerald Buddha.", "why_visit": "The single most opulent site in Thailand."},
            {"name": "Bangkok National Museum", "category": "Museum", "description": "Southeast Asia's largest museum, covering Thai art and history.", "why_visit": "The best grounding in Thai history before exploring the temples."},
            {"name": "Chinatown (Yaowarat)", "category": "Neighborhood", "description": "A neon-lit maze of street food stalls, gold shops, and night markets.", "why_visit": "Bangkok's best street food, concentrated into a few electric blocks."},
            {"name": "Wat Arun", "category": "Religious Site", "description": "The 'Temple of Dawn', a riverside spire encrusted with porcelain fragments.", "why_visit": "Best seen at sunset from across the Chao Phraya River."},
            {"name": "Golden Mount (Wat Saket)", "category": "Viewpoint", "description": "An artificial hill temple with a golden chedi and city views from the top.", "why_visit": "A panoramic view over Bangkok's old town rooftops."},
        ],
    },
    {
        "slug": "bali",
        "display_name": "Bali, Indonesia",
        "aliases": ["ubud"],
        "places": [
            {"name": "Tegallalang Rice Terraces", "category": "Nature", "description": "Iconic stepped rice paddies carved into the hills near Ubud.", "why_visit": "The image most people picture when they think of Bali."},
            {"name": "Ubud Palace", "category": "Landmark", "description": "A historic royal compound in the heart of Ubud, hosting nightly dance performances.", "why_visit": "Traditional Balinese architecture and culture in one accessible stop."},
            {"name": "Ubud Center", "category": "Neighborhood", "description": "Bali's cultural hub of art markets, yoga studios, and jungle-edge cafes.", "why_visit": "The best base for Bali's arts, wellness, and nature scene."},
            {"name": "Tanah Lot", "category": "Religious Site", "description": "A Hindu sea temple perched on a rock formation just offshore.", "why_visit": "One of the most dramatic temple settings in Southeast Asia."},
            {"name": "Mount Batur", "category": "Viewpoint", "description": "An active volcano climbed before dawn for a sunrise view over the caldera lake.", "why_visit": "The most rewarding sunrise hike on the island."},
        ],
    },
    {
        "slug": "hanoi",
        "display_name": "Hanoi, Vietnam",
        "aliases": [],
        "places": [
            {"name": "Hoan Kiem Lake", "category": "Landmark", "description": "A central lake with a red bridge to a small temple island, the city's spiritual heart.", "why_visit": "The calm center of Hanoi's chaotic Old Quarter."},
            {"name": "Vietnam Museum of Ethnology", "category": "Museum", "description": "An outstanding museum on Vietnam's 54 ethnic groups, with outdoor house exhibits.", "why_visit": "The best cultural context you'll get anywhere in the country."},
            {"name": "Old Quarter", "category": "Neighborhood", "description": "A dense maze of 36 historic guild streets, now packed with food stalls and shops.", "why_visit": "Hanoi's most atmospheric, most walkable district."},
            {"name": "Temple of Literature", "category": "Religious Site", "description": "Vietnam's first national university, dedicated to Confucius, dating to 1070.", "why_visit": "Nearly a thousand years of Vietnamese scholarly history."},
            {"name": "Train Street", "category": "Viewpoint", "description": "A narrow residential street where a working railway passes feet from cafe tables.", "why_visit": "A uniquely Hanoi spectacle, best watched with a coffee in hand."},
        ],
    },
    {
        "slug": "dubai",
        "display_name": "Dubai, UAE",
        "aliases": [],
        "places": [
            {"name": "Burj Khalifa", "category": "Landmark", "description": "The tallest building in the world, with observation decks on the 124th and 148th floors.", "why_visit": "A view no other building on Earth can currently match."},
            {"name": "Museum of the Future", "category": "Museum", "description": "A striking torus-shaped building exploring speculative future technology.", "why_visit": "One of the most architecturally bold museums built this decade."},
            {"name": "Al Fahidi Historical Neighbourhood", "category": "Neighborhood", "description": "Dubai's oldest quarter, with wind-tower architecture along the Dubai Creek.", "why_visit": "Old Dubai, a world away from the glass towers downtown."},
            {"name": "Jumeirah Mosque", "category": "Religious Site", "description": "One of the few mosques in the UAE open to non-Muslim visitors for guided tours.", "why_visit": "A rare, welcoming introduction to Islamic architecture and culture."},
            {"name": "Dubai Frame", "category": "Viewpoint", "description": "A 150-meter picture-frame-shaped structure with a glass-floor skybridge.", "why_visit": "A view spanning both old Dubai and the new skyline in one frame."},
        ],
    },
    {
        "slug": "cairo",
        "display_name": "Cairo, Egypt",
        "aliases": [],
        "places": [
            {"name": "Pyramids of Giza", "category": "Landmark", "description": "The last surviving wonder of the ancient world, alongside the Great Sphinx.", "why_visit": "4,500 years old and still the most awe-inspiring monument on Earth."},
            {"name": "Egyptian Museum", "category": "Museum", "description": "Home to over 120,000 ancient artifacts, including Tutankhamun's treasures.", "why_visit": "The single greatest collection of ancient Egyptian art anywhere."},
            {"name": "Islamic Cairo", "category": "Neighborhood", "description": "A UNESCO-listed district of medieval mosques, madrasas, and the Khan el-Khalili bazaar.", "why_visit": "One of the best-preserved medieval Islamic cityscapes in the world."},
            {"name": "Al-Azhar Mosque", "category": "Religious Site", "description": "A 970 AD mosque and one of the oldest continuously operating universities on Earth.", "why_visit": "A living center of Islamic scholarship over a thousand years old."},
            {"name": "Al-Azhar Park", "category": "Viewpoint", "description": "A hilltop park built over a former rubble dump, with views across Islamic Cairo.", "why_visit": "A green, peaceful panorama over the old city's minarets."},
        ],
    },
    {
        "slug": "marrakech",
        "display_name": "Marrakech, Morocco",
        "aliases": [],
        "places": [
            {"name": "Jemaa el-Fnaa", "category": "Landmark", "description": "The main square and marketplace, alive with food stalls, musicians, and storytellers at night.", "why_visit": "The most electric public square in North Africa."},
            {"name": "Musée Yves Saint Laurent", "category": "Museum", "description": "A museum dedicated to the designer's work, beside the Majorelle Garden.", "why_visit": "A striking modern building paired with a genuinely great collection."},
            {"name": "The Medina", "category": "Neighborhood", "description": "The old walled city, a dense maze of souks, riads, and hidden courtyards.", "why_visit": "Getting pleasantly lost here is the whole point of visiting Marrakech."},
            {"name": "Koutoubia Mosque", "category": "Religious Site", "description": "The largest mosque in Marrakech, its minaret visible across the city.", "why_visit": "The architectural anchor and skyline marker of the whole city."},
            {"name": "Saadian Tombs Rooftop Views", "category": "Viewpoint", "description": "Nearby rooftop cafes overlook the restored 16th-century royal necropolis.", "why_visit": "A quiet historic counterpoint to the chaos of the souks."},
        ],
    },
    {
        "slug": "cape-town",
        "display_name": "Cape Town, South Africa",
        "aliases": [],
        "places": [
            {"name": "Table Mountain", "category": "Nature", "description": "The flat-topped mountain overlooking the city, reachable by cable car.", "why_visit": "One of the most dramatic natural backdrops of any city in the world."},
            {"name": "District Six Museum", "category": "Museum", "description": "A museum documenting the forced removals of a once-vibrant multiracial community.", "why_visit": "Essential, moving context for understanding modern Cape Town."},
            {"name": "Bo-Kaap", "category": "Neighborhood", "description": "A hillside neighborhood of brightly painted houses and Cape Malay heritage.", "why_visit": "The most colorful, most photographed streets in the city."},
            {"name": "Auwal Mosque", "category": "Religious Site", "description": "South Africa's oldest mosque, founded in the Bo-Kaap in 1794.", "why_visit": "A cornerstone of the Cape Malay Muslim community's history."},
            {"name": "Signal Hill", "category": "Viewpoint", "description": "A lower ridge beside Table Mountain, popular for sunset views over the city and Atlantic.", "why_visit": "A quicker, easier sunset view than the main mountain."},
        ],
    },
    {
        "slug": "sydney",
        "display_name": "Sydney, Australia",
        "aliases": [],
        "places": [
            {"name": "Sydney Opera House", "category": "Landmark", "description": "Jørn Utzon's sail-shaped icon on Sydney Harbour, a UNESCO World Heritage Site.", "why_visit": "One of the most instantly recognizable buildings on Earth."},
            {"name": "Art Gallery of New South Wales", "category": "Museum", "description": "Australia's leading art museum, with strong Aboriginal and contemporary collections.", "why_visit": "A serious collection right beside the Royal Botanic Garden."},
            {"name": "Bondi", "category": "Neighborhood", "description": "Sydney's most famous beach suburb, home to the scenic Bondi-to-Coogee coastal walk.", "why_visit": "Beach culture, surf, and one of the world's best coastal walks."},
            {"name": "St. Mary's Cathedral", "category": "Religious Site", "description": "A Gothic Revival cathedral near Hyde Park, seat of Sydney's Catholic Archdiocese.", "why_visit": "A striking counterpoint to the harbor's modern icons."},
            {"name": "Sydney Harbour Bridge Pylon Lookout", "category": "Viewpoint", "description": "A lookout inside the bridge's southeast pylon, cheaper than the full bridge climb.", "why_visit": "Harbour and Opera House views without the climb's price tag."},
        ],
    },
    {
        "slug": "melbourne",
        "display_name": "Melbourne, Australia",
        "aliases": [],
        "places": [
            {"name": "Federation Square", "category": "Landmark", "description": "Melbourne's civic heart, a striking fractal-patterned public plaza and cultural precinct.", "why_visit": "The best single starting point for exploring the city center."},
            {"name": "National Gallery of Victoria", "category": "Museum", "description": "Australia's oldest and most visited art museum, spanning old masters to contemporary work.", "why_visit": "A genuinely world-class collection, and free to enter."},
            {"name": "Fitzroy", "category": "Neighborhood", "description": "Melbourne's oldest suburb, now a hub of street art, indie boutiques, and laneway bars.", "why_visit": "The most creative, least touristy inner suburb in the city."},
            {"name": "St. Paul's Cathedral", "category": "Religious Site", "description": "A Gothic Revival Anglican cathedral facing Flinders Street Station.", "why_visit": "A striking historic anchor at the city's busiest intersection."},
            {"name": "Melbourne's Laneways", "category": "Viewpoint", "description": "A network of graffiti-lined alleys (Hosier Lane chief among them) threading downtown.", "why_visit": "Ever-changing street art that makes every visit different."},
        ],
    },
]

_CATEGORIES = {
    "Landmark", "Museum", "Nature", "Neighborhood",
    "Food & Culture", "Religious Site", "Viewpoint",
}

FEATURED_SLUGS = [
    "paris", "tokyo", "new-york-city", "rome",
    "bali", "cape-town", "sydney", "iceland",
]


def _normalize(text: str) -> str:
    return " ".join(text.strip().lower().split())


def _build_lookup() -> dict[str, str]:
    lookup: dict[str, str] = {}
    for dest in DESTINATIONS:
        keys = [dest["display_name"], dest["slug"].replace("-", " "), *dest["aliases"]]
        city_part = dest["display_name"].split(",")[0]
        keys.append(city_part)
        for key in keys:
            norm = _normalize(key)
            lookup.setdefault(norm, dest["slug"])
    return lookup


_LOOKUP = _build_lookup()
_BY_SLUG = {d["slug"]: d for d in DESTINATIONS}


def find_destination(query: str) -> Destination | None:
    """Resolve free-text input to a curated Destination, or None if uncovered."""
    norm = _normalize(query)
    if not norm:
        return None
    slug = _LOOKUP.get(norm)
    if slug:
        return _BY_SLUG[slug]
    return None


def featured_destinations() -> list[Destination]:
    return [_BY_SLUG[slug] for slug in FEATURED_SLUGS]
