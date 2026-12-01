#!/usr/bin/env python3
"""Episode 7 script, written from the Episode 7 plan (research/plan.pdf): the plan's cold open, then one drive across Kenosha, west to east,
nine stops in the plan's order, each with the plan's shape (where we are, what happened here, what stands here now) and ending on the plan's question.
Output: audio/lines.json (for the AI33 narrator) and script.md (readable). Every fact is in FACTS.md.
Entry: id, chapter, text (spoken, numbers as words), subs (caption lines, digits). Quote cards (Q) are silent: sourced words on screen; 'hold' = seconds."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_0dPqNXnhg2bmxQv1WKDp'   # Storyteller Oxley (AI33 Pro / ElevenLabs)
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))
def Q(ch, i, hold, **card): C.append((ch, i, '', [])); CARDS[i] = dict(hold=hold, **card)

# ── cold open (the plan's hook, Checkpoint 3) ──
L('hook', 'h01', "In the week before Christmas, nineteen eighty-eight, the last car rolled off the line in Kenosha, Wisconsin. A Dodge Omni.",
  "In the week before Christmas, 1988, the last car", "rolled off the line in Kenosha, Wisconsin.", "A Dodge Omni.")
L('hook', 'h02', "Behind it, eighty-six years of car-making, and five thousand five hundred jobs.",
  "Behind it, 86 years of car-making,", "and 5,500 jobs.")
L('hook', 'h03', "You've probably heard this story before. A big company leaves, and a town dies.",
  "You've probably heard this story before.", "A big company leaves, and a town dies.")
L('hook', 'h04', "Except here is the number nobody puts in that story. In nineteen eighty, Kenosha had seventy-seven thousand, six hundred and eighty-five people. In twenty twenty, it had ninety-nine thousand, nine hundred and eighty-six.",
  "Except here is the number nobody puts in that story.", "In 1980, Kenosha had 77,685 people.", "In 2020, it had 99,986.")
L('hook', 'h05', "So we're going to take a drive. One route across Kenosha, nine stops. At each one, you'll see the same spot twice: the way it was, and the way it is now. By the end, you'll know what this town lost, and how it got back up.",
  "So we're going to take a drive.", "One route across Kenosha, nine stops.", "At each one, you'll see the same spot twice:",
  "the way it was, and the way it is now.", "By the end, you'll know what this town lost,", "and how it got back up.")
L('hook', 'h06', "And if your family ever built a Rambler, a Nash or a Jeep engine here, this one is for you.",
  "And if your family ever built a Rambler, a Nash", "or a Jeep engine here, this one is for you.")
L('hook', 'h07', "This is Mill Town.", "This is Mill Town.")   # the title sequence starts on this line

# ── stop 1 · 52nd Street & 30th Avenue, 1988 ──
L('s1', 'a01', "Stop one. Fifty-second Street and Thirtieth Avenue. Nineteen eighty-eight.", "Stop 1 · 52nd Street and 30th Avenue · 1988")
L('s1', 'a02', "This corner was the front door of the Kenosha Main Plant. Here it is from the air in September nineteen eighty-six. Roofs, rail spurs and parking lots, a hundred and seven acres of them, with streets of houses pressed right up against the fence.",
  "This corner was the front door of the Kenosha Main Plant.", "Here it is from the air in September 1986.",
  "Roofs, rail spurs and parking lots, 107 acres of them,", "with streets of houses pressed right up against the fence.")
L('s1', 'a03', "By then it belonged to the Chrysler Corporation. In nineteen eighty-eight, the cars still came down the line: Dodge Omnis, Plymouth Horizons, and big rear-wheel-drive sedans.",
  "By then it belonged to the Chrysler Corporation.", "In 1988, the cars still came down the line:",
  "Dodge Omnis, Plymouth Horizons,", "and big rear-wheel-drive sedans.")
L('s1', 'a04', "In the plant's last days, those Omnis and Horizons were rated number one for quality in the whole company.",
  "In the plant's last days, those Omnis and Horizons", "were rated number one for quality in the whole company.")
L('s1', 'a05', "On the final day of production, workers gathered at the gate. And outside, one man kept a silent vigil, dressed as the Grim Reaper.",
  "On the final day of production, workers gathered at the gate.", "And outside, one man kept a silent vigil,", "dressed as the Grim Reaper.")
L('s1', 'a06', "The last car was a maroon Dodge Omni. The local paper's records don't even agree on the day: the twenty-first of December, or the twenty-third. Either way, it was the week before Christmas.",
  "The last car was a maroon Dodge Omni.", "The records don't even agree on the day:",
  "21 December, or the 23rd.", "Either way, it was the week before Christmas.")
L('s1', 'a07', "Now look at the same ground today. The roofs are gone. Most of it is open grass.",
  "Now look at the same ground today.", "The roofs are gone. Most of it is open grass.")
L('s1', 'a08', "So how did a car plant this big end up on this corner at all? For that, we stay right here, and go back eighty-six years.",
  "So how did a car plant this big end up on this corner at all?", "For that, we stay right here, and go back 86 years.")

# ── stop 2 · same corner, 1902 ──
L('s2', 'b01', "Stop two. The same corner. Nineteen oh two.", "Stop 2 · The same corner · 1902")
L('s2', 'b02', "Thomas B. Jeffery was a Chicago bicycle maker, an Englishman who had come to America as a young man. His company made the Rambler bicycle, one of the best-sellers of the eighteen nineties.",
  "Thomas B. Jeffery was a Chicago bicycle maker,", "an Englishman who had come to America as a young man.",
  "His company made the Rambler bicycle,", "one of the best-sellers of the 1890s.")
L('s2', 'b03', "In nineteen hundred, he sold that business, and bought an empty bicycle factory here, in Kenosha, for sixty-five thousand dollars.",
  "In 1900, he sold that business,", "and bought an empty bicycle factory here, in Kenosha,", "for $65,000.")
L('s2', 'b04', "His son Charles had been building motor cars. In nineteen oh two, the Jefferys began making them for sale. They kept the old bicycle name. The Rambler.",
  "His son Charles had been building motor cars.", "In 1902, the Jefferys began making them for sale.", "They kept the old bicycle name. The Rambler.")
L('s2', 'b05', "That June, the town paper could hardly keep up.",
  "That June, the town paper could hardly keep up.")
Q('s2', 'q01', 7.2, kind='paper', date='19 June 1902', paper='THE TELEGRAPH-COURIER, KENOSHA', head='RAMBLER WAS FIRST',
  q=['The great sale of the Rambler automobile', 'is proving a surprise to even', 'the managers of the factory.'],
  page='sn85040310/1902-06-19/ed-1/?sp=1')
L('s2', 'b06', "That first year, Kenosha built about fifteen hundred cars. Only Oldsmobile, in Michigan, was building them in numbers like that. Kenosha had become the second place in America to mass-produce the automobile. Henry Ford's company did not even exist yet.",
  "That first year, Kenosha built about 1,500 cars.", "Only Oldsmobile, in Michigan,", "was building them in numbers like that.",
  "Kenosha had become the second place in America", "to mass-produce the automobile.", "Henry Ford's company did not even exist yet.")
L('s2', 'b07', "The factory kept growing along these streets. By nineteen oh nine, the company's own catalogue called it the largest automobile factory in the world. It even had its own test track.",
  "The factory kept growing along these streets.", "By 1909, the company's own catalogue called it", "the largest automobile factory in the world.",
  "It even had its own test track.")
L('s2', 'b08', "In the spring of nineteen ten, Thomas Jeffery died suddenly on a trip to Italy, at a hotel in Pompeii.",
  "In the spring of 1910, Thomas Jeffery died suddenly", "on a trip to Italy, at a hotel in Pompeii.")
L('s2', 'b09', "Charles took over. Five years later, he was on board the Lusitania when it was torpedoed off Ireland. For a night, Kenosha thought he was dead. Then word came that he was among the few saved, and the men at the plant threw him a party.",
  "Charles took over. Five years later, he was on board the Lusitania", "when it was torpedoed off Ireland.",
  "For a night, Kenosha thought he was dead.", "Then word came that he was among the few saved,", "and the men at the plant threw him a party.")
L('s2', 'b10', "But after that, Charles Jeffery was ready to sell. So what happens to a town's biggest factory when the family that built it walks away?",
  "But after that, Charles Jeffery was ready to sell.", "So what happens to a town's biggest factory",
  "when the family that built it walks away?")

# ── stop 3 · the Nash years, 1916–1954 ──
L('s3', 'c01', "Stop three. Still on Thirtieth Avenue. The Nash years.", "Stop 3 · Still on 30th Avenue · The Nash years, 1916–1954")
L('s3', 'c02', "Charles W. Nash had started out as a farm boy in Michigan, and worked his way up to president of General Motors.",
  "Charles W. Nash had started out as a farm boy in Michigan,", "and worked his way up to president of General Motors.")
L('s3', 'c03', "In July nineteen sixteen, he bought the Jeffery company. Kenosha's paper called the sale the biggest event in the town's recent history. And then it wrote this.",
  "In July 1916, he bought the Jeffery company.", "Kenosha's paper called the sale the biggest event",
  "in the town's recent history. And then it wrote this.")
Q('s3', 'q02', 7.4, kind='paper', date='20 July 1916', paper='THE TELEGRAPH-COURIER, KENOSHA', head='The Sale of the Jeffery Plant',
  q=['The Jeffery plant was regarded', 'as a fixture in Kenosha.'], page='sn85040310/1916-07-20/ed-1/?sp=4')
L('s3', 'c04', "A fixture. It would stay one for a long time. Nash put his own name over the door, Nash Motors, and a year later America was at war.",
  "A fixture. It would stay one for a long time.", "Nash put his own name over the door, Nash Motors,",
  "and a year later America was at war.")
L('s3', 'c05', "These photographs were taken inside this plant for the army in nineteen seventeen and eighteen. The foundry. The lathe room. Die-sinkers at work. Men testing gears.",
  "These photographs were taken inside this plant", "for the army in 1917 and 1918.",
  "The foundry. The lathe room.", "Die-sinkers at work. Men testing gears.")
L('s3', 'c06', "Kenosha built four-wheel-drive army trucks, the Nash Quad, and sent them to France by the trainload. Forty-four freight cars of them in a single photograph.",
  "Kenosha built four-wheel-drive army trucks, the Nash Quad,", "and sent them to France by the trainload.",
  "44 freight cars of them in a single photograph.")
L('s3', 'c07', "After the war came cars again. In nineteen thirty-seven, Nash joined with the refrigerator maker Kelvinator. And in May nineteen fifty-four, Nash-Kelvinator merged with Hudson of Detroit. The new company was called American Motors.",
  "After the war came cars again.", "In 1937, Nash joined with the refrigerator maker Kelvinator.",
  "And in May 1954, Nash-Kelvinator merged with Hudson of Detroit.", "The new company was called American Motors.")
L('s3', 'c08', "So American Motors didn't build Kenosha. Kenosha had been building cars for fifty-two years before American Motors existed.",
  "So American Motors didn't build Kenosha.", "Kenosha had been building cars for 52 years", "before American Motors existed.")
L('s3', 'c09', "But what was it like to live next to it?", "But what was it like to live next to it?")

# ── stop 4 · the neighbourhood, the 1950s and 60s ──
L('s4', 'd01', "Stop four. The side streets around the plant. The nineteen fifties and sixties.", "Stop 4 · The side streets · The 1950s and 60s")
L('s4', 'd02', "This is the same ground in nineteen fifty-six, photographed from a government survey plane. The plant in the middle. And all around it, block after block of small houses, close enough to walk to work.",
  "This is the same ground in 1956, photographed from", "a government survey plane. The plant in the middle.",
  "And all around it, block after block of small houses,", "close enough to walk to work.")
L('s4', 'd03', "And what those people were building was about to make American Motors famous. The Rambler was back.",
  "And what those people were building", "was about to make American Motors famous.", "The Rambler was back.")
L('s4', 'd04', "In nineteen fifty, Nash had brought back the old name for a small, sensible car. Then its boss, George Romney, bet the whole company on it. While Detroit built bigger and bigger cars, Kenosha built smaller ones.",
  "In 1950, Nash had brought back the old name", "for a small, sensible car.", "Then its boss, George Romney, bet the whole company on it.",
  "While Detroit built bigger and bigger cars,", "Kenosha built smaller ones.")
L('s4', 'd05', "In the recession of nineteen fifty-eight, Rambler was the only American make that sold more cars than the year before. By nineteen sixty-one, it was the third best-selling car in the country, ahead of Plymouth.",
  "In the recession of 1958, Rambler was the only American make", "that sold more cars than the year before.",
  "By 1961, it was the third best-selling car in the country,", "ahead of Plymouth.")
L('s4', 'd06', "Kenosha's union, Local seventy-two of the United Auto Workers, reached fourteen thousand three hundred members in November nineteen sixty. Well over ten thousand people worked in Kenosha's car plants.",
  "Kenosha's union, Local 72 of the United Auto Workers,", "reached 14,300 members in November 1960.",
  "Well over 10,000 people worked in Kenosha's car plants.")
L('s4', 'd07', "And the plant wasn't the only factory in town. There was brass, there were mattresses, there was underwear. Kenosha made a lot of things. But cars were the biggest.",
  "And the plant wasn't the only factory in town.", "There was brass, there were mattresses, there was underwear.",
  "Kenosha made a lot of things. But cars were the biggest.")
L('s4', 'd08', "Today, the same streets are still there. The houses still stand. It's the factory between them that's missing.",
  "Today, the same streets are still there.", "The houses still stand.", "It's the factory between them that's missing.")
L('s4', 'd09', "But one factory wasn't enough for all those Ramblers. So why build a second one, on the lake?",
  "But one factory wasn't enough for all those Ramblers.", "So why build a second one, on the lake?")

# ── stop 5 · the lakefront, 1960 ──
L('s5', 'e01', "Stop five. Two miles east, at the harbour. Nineteen sixty.", "Stop 5 · Two miles east, at the harbour · 1960")
L('s5', 'e02', "On Kenosha's lakefront stood the factory of the Simmons Company, which in nineteen sixteen the town paper called the world's biggest metal bed factory.",
  "On Kenosha's lakefront stood the factory of the Simmons Company,", "which in 1916 the town paper called", "the world's biggest metal bed factory.")
L('s5', 'e03', "When Simmons moved its work away, American Motors took the buildings over in nineteen sixty and started building cars beside Lake Michigan. The union made sure the people who'd made mattresses got the first chance at the new jobs.",
  "When Simmons moved its work away, American Motors", "took the buildings over in 1960", "and started building cars beside Lake Michigan.",
  "The union made sure the people who'd made mattresses", "got the first chance at the new jobs.")
L('s5', 'e04', "Here it is in nineteen sixty-three. Hold on to this picture. We'll come back to it.",
  "Here it is in 1963.", "Hold on to this picture. We'll come back to it.")
L('s5', 'e05', "For almost thirty years, Kenosha had two car plants: the Main Plant on Thirtieth Avenue, and the Lakefront. Ramblers, Ambassadors, Rebels, Hornets, Gremlins, Matadors.",
  "For almost 30 years, Kenosha had two car plants:", "the Main Plant on 30th Avenue, and the Lakefront.",
  "Ramblers, Ambassadors, Rebels, Hornets, Gremlins, Matadors.")
L('s5', 'e06', "But by the late seventies, American Motors was the smallest of America's carmakers, and losing money. The French company Renault bought into it. And in April nineteen eighty-two, Kenosha began building a French-designed car, the Renault Alliance.",
  "But by the late 70s, American Motors was the smallest", "of America's carmakers, and losing money.",
  "The French company Renault bought into it.", "And in April 1982, Kenosha began building", "a French-designed car, the Renault Alliance.")
L('s5', 'e07', "Motor Trend named it Car of the Year. Then sales fell away. By the mid-eighties, thousands of Kenosha workers were laid off.",
  "Motor Trend named it Car of the Year.", "Then sales fell away.", "By the mid-80s, thousands of Kenosha workers were laid off.")
L('s5', 'e08', "Renault wanted out. So who would buy a company like this?", "Renault wanted out.", "So who would buy a company like this?")

# ── stop 6 · 27 January 1988 ──
L('s6', 'f01', "Stop six. Back at the Main Plant gate. The twenty-seventh of January, nineteen eighty-eight.",
  "Stop 6 · Back at the Main Plant gate · 27 January 1988")
L('s6', 'f02', "In nineteen eighty-seven, the Chrysler Corporation bought American Motors. What Chrysler's chairman, Lee Iacocca, wanted most was Jeep.",
  "In 1987, the Chrysler Corporation bought American Motors.", "What Chrysler's chairman, Lee Iacocca,", "wanted most was Jeep.")
L('s6', 'f03', "But the deal came with Kenosha. And that summer, the union, the city and the state all gave Chrysler concessions. In return, Chrysler wrote to the city.",
  "But the deal came with Kenosha. And that summer,", "the union, the city and the state all gave Chrysler concessions.",
  "In return, Chrysler wrote to the city.")
Q('s6', 'q03', 7.2, kind='card', q=['The company committed itself', 'to maintaining auto production', 'for 3 to 5 years.'],
  who='Roger Bybee, on Chrysler’s letter to the city of 26 June 1987', role='EDITOR, RACINE LABOR · TESTIMONY TO CONGRESS',
  src='CONGRESSIONAL RECORD, 25 FEBRUARY 1988')
L('s6', 'f04', "Seven months later, on the twenty-seventh of January, Chrysler announced that car assembly in Kenosha would end that year.",
  "Seven months later, on 27 January,", "Chrysler announced that car assembly in Kenosha", "would end that year.")
L('s6', 'f05', "Chrysler gave its reasons as market demand and production inefficiencies. A company spokesman said later that Iacocca had only ever said Chrysler could stay five years, not that it would.",
  "Chrysler gave its reasons as market demand", "and production inefficiencies.",
  "A company spokesman said later that Iacocca had only ever said", "Chrysler could stay five years, not that it would.")
L('s6', 'f06', "Kenosha heard it differently. Governor Tommy Thompson, a Republican, threatened to sue. The day after the announcement, a tavern across from the plant put its answer on its sign.",
  "Kenosha heard it differently.", "Governor Tommy Thompson, a Republican, threatened to sue.",
  "The day after the announcement, a tavern across from the plant", "put its answer on its sign.")
L('s6', 'f07', "A month later, the president of Local seventy-two, Ed Steagall, went to Washington and told a congressional hearing what it felt like.",
  "A month later, the president of Local 72, Ed Steagall,", "went to Washington and told a congressional hearing",
  "what it felt like.")
Q('s6', 'q04', 7.6, kind='card', q=['Kenoshans, after 89 years of service,', 'are being told they will no longer', 'be employed by Chrysler.'],
  who='Ed Steagall', role='PRESIDENT, UAW LOCAL 72 · KENOSHA', src='TESTIMONY · CONGRESSIONAL RECORD, 25 FEBRUARY 1988')
L('s6', 'f08', "The union didn't stop there. For months it ran a campaign that reached across the country. In the end, Chrysler agreed to a package for the workers worth more than two hundred million dollars: insurance, early retirement, retraining, and production kept going to the end of the year.",
  "The union didn't stop there. For months it ran", "a campaign that reached across the country.",
  "In the end, Chrysler agreed to a package for the workers", "worth more than $200 million: insurance, early retirement,",
  "retraining, and production kept going to the end of the year.")
L('s6', 'f09', "It was one of the biggest plant-closing agreements of its time. It did not keep the cars.",
  "It was one of the biggest plant-closing agreements of its time.", "It did not keep the cars.")
L('s6', 'f10', "Seventy-two years after the town paper called the plant a fixture in Kenosha, five thousand five hundred people lost their jobs.",
  "72 years after the town paper called the plant", "a fixture in Kenosha,", "5,500 people lost their jobs.")
L('s6', 'f11', "But was that the end of car-making in Kenosha?", "But was that the end of car-making in Kenosha?")

# ── stop 7 · the engine plant, 2010 ──
L('s7', 'g01', "Stop seven. Thirtieth Avenue, one more time. The engine plant. Twenty ten.", "Stop 7 · 30th Avenue, one more time · The engine plant · 2010")
L('s7', 'g02', "Here's the part most versions of this story leave out. Chrysler kept one part of the plant running. The engine plant.",
  "Here's the part most versions of this story leave out.", "Chrysler kept one part of the plant running.", "The engine plant.")
L('s7', 'g03', "For twenty-two more years, about a thousand people, and at times more, built engines on Thirtieth Avenue. Engines for Jeeps, and later, V-sixes for Chrysler's cars and minivans.",
  "For 22 more years, about a thousand people, and at times more,", "built engines on 30th Avenue.",
  "Engines for Jeeps, and later,", "V6s for Chrysler's cars and minivans.")
L('s7', 'g04', "In two thousand and seven, Chrysler announced four hundred and fifty million dollars to retool it for a new engine. It looked like the plant had a future.",
  "In 2007, Chrysler announced $450 million", "to retool it for a new engine.", "It looked like the plant had a future.")
L('s7', 'g05', "Then came two thousand and nine. Chrysler went bankrupt, and on the first of May, it put Kenosha Engine on the list of plants to close.",
  "Then came 2009. Chrysler went bankrupt,", "and on 1 May, it put Kenosha Engine", "on the list of plants to close.")
L('s7', 'g06', "That same month, Kenosha did what it had done in nineteen eighty-eight. It went out to the gate with signs. Workers, and their families.",
  "That same month, Kenosha did what it had done in 1988.", "It went out to the gate with signs.", "Workers, and their families.")
L('s7', 'g07', "This time it didn't work. The last engine was built on the twenty-second of October, twenty ten. Five hundred and seventy-five jobs went with it, a hundred and eight years after the first Rambler.",
  "This time it didn't work.", "The last engine was built on 22 October 2010.",
  "575 jobs went with it,", "108 years after the first Rambler.")
L('s7', 'g08', "Watch the same ground from the air. Twenty ten. Then twenty thirteen. Between December twenty twelve and April twenty thirteen, the whole plant came down.",
  "Watch the same ground from the air. 2010.", "Then 2013. Between December 2012 and April 2013,", "the whole plant came down.")
L('s7', 'g09', "That left a hundred and seven empty acres in the middle of a city. What do you do with that?",
  "That left 107 empty acres in the middle of a city.", "What do you do with that?")

# ── stop 8 · the lakefront, now ──
L('s8', 'k01', "Stop eight. Back to the harbour. The picture we held on to.", "Stop 8 · Back to the harbour · Now")
L('s8', 'k02', "The Lakefront plant came down in nineteen eighty-nine, the year after the cars stopped. Five years later, the city bought the land from Chrysler. The price was one dollar.",
  "The Lakefront plant came down in 1989,", "the year after the cars stopped.", "Five years later, the city bought the land from Chrysler.", "The price was one dollar.")
L('s8', 'k03', "Getting it ready was not cheap. The city raised about eighteen and a half million dollars to clean up the ground and build the streets. And this is what it became.",
  "Getting it ready was not cheap.", "The city raised about $18.5 million", "to clean up the ground and build the streets.",
  "And this is what it became.")
L('s8', 'k04', "HarborPark. Sixty-nine acres on the lake. A promenade along the water. Town houses and flats where the assembly halls stood.",
  "HarborPark. 69 acres on the lake.", "A promenade along the water.", "Town houses and flats where the assembly halls stood.")
L('s8', 'k05', "Two museums. The Civil War Museum. And the Kenosha Public Museum, where the star is a woolly mammoth, dug out of a farmer's field in Kenosha County.",
  "Two museums. The Civil War Museum.", "And the Kenosha Public Museum, where the star is a woolly mammoth,",
  "dug out of a farmer's field in Kenosha County.")
L('s8', 'k06', "And since June two thousand, a loop of old electric streetcars, each painted in the colours of a different city, running past the museums to the train station.",
  "And since June 2000, a loop of old electric streetcars,", "each painted in the colours of a different city,",
  "running past the museums to the train station.")
L('s8', 'k07', "Back on Thirtieth Avenue, the empty acres are filling too. In October twenty twenty-five, a twenty-three-and-a-half-million-dollar innovation centre opened on the old engine plant site. Its first tenant was a high school.",
  "Back on 30th Avenue, the empty acres are filling too.", "In October 2025, a $23.5 million innovation centre",
  "opened on the old engine plant site.", "Its first tenant was a high school.")
L('s8', 'k08', "So did Kenosha really come back? That depends on what you count.",
  "So did Kenosha really come back?", "That depends on what you count.")

# ── stop 9 · the count ──
L('s9', 'i01', "Stop nine. Downtown. The count.", "Stop 9 · Downtown · The count")
L('s9', 'i02', "Start with what didn't come back.", "Start with what didn't come back.")
L('s9', 'i03', "After nineteen eighty-eight, a nine-million-dollar programme retrained Chrysler workers. Sixty per cent of them ended up in jobs paying the equivalent of twenty-eight thousand dollars a year or less. One in five still had no job three years later.",
  "After 1988, a $9 million programme retrained Chrysler workers.", "60% of them ended up in jobs paying",
  "the equivalent of $28,000 a year or less.", "One in five still had no job three years later.")
L('s9', 'i04', "Kenosha isn't a car town any more. Its biggest private employers today are out by the interstate: Amazon, with more than three thousand workers, and Uline, the shipping-supply company, which has its headquarters here.",
  "Kenosha isn't a car town any more.", "Its biggest private employers today are out by the interstate:",
  "Amazon, with more than 3,000 workers,", "and Uline, the shipping-supply company,", "which has its headquarters here.")
L('s9', 'i05', "Some of that work pays well. A lot of it pays less than the line did. In twenty sixteen, a study for the county found its wages still behind its neighbours'.",
  "Some of that work pays well.", "A lot of it pays less than the line did.",
  "In 2016, a study for the county found", "its wages still behind its neighbours'.")
L('s9', 'i06', "And factory work is coming back in a new form. Just west of the city, a drug company is building a three-billion-dollar plant, for about seven hundred and fifty jobs.",
  "And factory work is coming back in a new form.", "Just west of the city, a drug company is building",
  "a $3 billion plant, for about 750 jobs.")
L('s9', 'i07', "Now the other number.", "Now the other number.")
L('s9', 'i08', "Nineteen eighty: seventy-seven thousand, six hundred and eighty-five people. Nineteen ninety: eighty thousand. Two thousand: ninety thousand. Twenty twenty: ninety-nine thousand, nine hundred and eighty-six.",
  "1980: 77,685 people. 1990: 80,426.", "2000: 90,352. 2020: 99,986.")
L('s9', 'i09', "Part of that growth is land the city added on its western edge. But the whole county grew too, from a hundred and twenty-three thousand people to a hundred and sixty-nine thousand. People came.",
  "Part of that growth is land the city added on its western edge.", "But the whole county grew too,",
  "from 123,137 people to 169,151.", "People came.")
L('s9', 'i10', "Kenosha sits between Chicago and Milwaukee, on the interstate, the railway and the lake. When the plant left, the town still had all of that. And it used it.",
  "Kenosha sits between Chicago and Milwaukee,", "on the interstate, the railway and the lake.",
  "When the plant left, the town still had all of that.", "And it used it.")
L('s9', 'i11', "The town came back. Not every family did. Both of those things are true.",
  "The town came back. Not every family did.", "Both of those things are true.")
L('s9', 'i12', "And every three years, something else comes back too.", "And every three years, something else comes back too.")
L('s9', 'i13', "Rambler owners, Nash owners, American Motors owners, from all over the country, drive their old cars home to Kenosha for the Homecoming. The Kenosha History Center puts it on. The last one was in July twenty twenty-five.",
  "Rambler owners, Nash owners, American Motors owners,", "from all over the country, drive their old cars home",
  "to Kenosha for the Homecoming. The Kenosha History Center", "puts it on. The last one was in July 2025.")
L('s9', 'i14', "They line up on the grass by the lake, a short drive from where the Lakefront plant stood. Some of those cars were built right here.",
  "They line up on the grass by the lake,", "a short drive from where the Lakefront plant stood.",
  "Some of those cars were built right here.")
L('s9', 'i15', "The next Homecoming is in twenty twenty-eight. If your family built them, you might want to be there.",
  "The next Homecoming is in 2028.", "If your family built them, you might want to be there.")
L('s9', 'i16', "Next time on Mill Town: the television towns. Zenith, and R.C.A.",
  "Next time on Mill Town: the television towns.", "Zenith, and RCA.")

os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V, text=sp, subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open', 's1': 'Stop 1 · 52nd Street & 30th Avenue, 1988', 's2': 'Stop 2 · Same corner, 1902', 's3': 'Stop 3 · The Nash years, 1916–1954',
         's4': 'Stop 4 · The neighbourhood, the 1950s and 60s', 's5': 'Stop 5 · The lakefront, 1960', 's6': 'Stop 6 · 27 January 1988',
         's7': 'Stop 7 · The engine plant, 2010', 's8': 'Stop 8 · The lakefront, now', 's9': 'Stop 9 · The count'}
out, last = ['# What Happened to Kenosha After AMC? The Car Town That Came Back — script', '',
             'Follows the Episode 7 plan: the plan\'s cold open, then nine stops west to east; each stop ends on the plan\'s question. Quote cards are silent.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else:
        c = CARDS[i]; src = (c.get('paper', '') + ', ' + c.get('date', '')) if c.get('kind') == 'paper' else f'{c["who"]}, {c["role"]}'
        out.append(f'**{i}** *[on screen, silent]* “{" ".join(c["q"])}” — {src}')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _ in C))
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 66]; print('long caption lines:', long)
