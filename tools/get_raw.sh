#!/bin/sh
# Archive material for "What Happened to Kenosha After AMC?" — public domain, CC0, CC BY and CC BY-SA (licences logged in SOURCES.jsonl).
# Aerials (raw/aerial from the Wisconsin Historic Aerial Imagery archive, raw/usgs from EarthExplorer) and NYPL catalogue pages (raw/nypl)
# were downloaded during research; their records are added by tools/log_bulk.py.
cd "$(dirname "$0")/.." || exit 1
PY=${PY:-python -I}
F="$PY tools/footage.py fetch"
big() {   # name, commons file title, credit, licence, width
  ls raw/$1.* >/dev/null 2>&1 && return 0
  enc=$($PY -c "import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1].replace(' ','_')))" "$2")
  $F "https://commons.wikimedia.org/wiki/Special:FilePath/$enc?width=${5:-2600}" --name "$1" \
    --page "https://commons.wikimedia.org/wiki/File:$enc" --license "$4" --credit "$3"; sleep 3
}
fl() {    # name, owner, photo id
  ls raw/$1.* >/dev/null 2>&1 && return 0
  $PY tools/flickr_get.py "$1" "$2" "$3"; sleep 6
}
PD="Public domain"; NARA="Public domain (U.S. National Archives, War Department 165-WW)"

# ── Jeffery and Nash, 1900–1954 ──
big jeffery_drawing "Thomas B Jeffery Works Drawing.jpg" "Thomas B. Jeffery Company works, Kenosha, c.1916" "$PD" 1400
big rambler1901 "1901 Rambler A -Charles T. Jeffery.jpg" "Charles T. Jeffery in the 1901 Rambler prototype" "$PD" 1400
big tbjeffery "Thomasbjeffery.gif" "Thomas B. Jeffery (1845–1910)" "$PD" 400
big cnash "Charles Williams Nash.jpg" "Charles W. Nash, Nash Motors" "$PD" 400
big nash_share "Nash Motors Comp. 1919.jpg" "Nash Motors Company share certificate, 1919" "$PD" 2600
big nara_die "Motor Vehicles - Motor Trucks - Manufacturers - Making die in plant of the Nash Motors Co., Kenosha, Wisconsin - NARA - 45505336.jpg" "Making a die, Nash Motors, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_gears "Motor Vehicles - Motor Trucks - Manufacturers - Testing gears in the Nash Motors Co., Kenosha, Wisconsin - NARA - 45505332.jpg" "Testing gears, Nash Motors, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_aisle "Motor Vehicles - Motor Trucks - Parts - Chassis & Engines - Main aisle of Nash Motor Co. Plant. Showing transmission cases - NARA - 45505993.jpg" "Main aisle, Nash Motors plant, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_smith "Motor Vehicles - Motor Trucks - Manufacturers - Blacksmith Shop - NARA - 45505348.jpg" "Blacksmith shop, Nash Motors, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_wheel "Motor Vehicles - Motor Trucks - Manufacturers - Working on wheel housings and other parts of machines - NARA - 45505350.jpg" "Wheel housings, Nash Motors, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_carloads "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - 44 carloads of Nash Quads in railroad yards - NARA - 45507768.jpg" "44 carloads of Nash Quads, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_forge "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - 7,000 pound drop forge - NARA - 45507754.jpg" "7,000-pound drop forge, Nash Motors, Kenosha (National Archives)" "$NARA" 2600
big nara_foundry "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - In the big Nash foundry - NARA - 45507746.jpg" "The Nash foundry, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_pour "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - Pouring off in the foundry - NARA - 45507734.jpg" "Pouring off in the foundry, Nash Motors, Kenosha (National Archives)" "$NARA" 2600
big nara_lathe "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - Interior of lathe room - NARA - 45507750.jpg" "Lathe room, Nash Motors, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_pistons "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - Fitting and testing connecting rods and pistons - NARA - 45507738.jpg" "Fitting connecting rods and pistons, Nash Motors, Kenosha (National Archives)" "$NARA" 2600
big nara_cutgears "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - Cutting gears - NARA - 45507752.jpg" "Cutting gears, Nash Motors, Kenosha, 1917–18 (National Archives)" "$NARA" 2600
big nara_billets "Motor Vehicles - Motor Trucks - Types - Manufacturers - Nash Quad - Breaking up steel billets - NARA - 45507740.jpg" "Breaking up steel billets, Nash Motors, Kenosha (National Archives)" "$NARA" 2600
big nara_packing "Motor Vehicles - Motor Trucks - Shipments - Crating & Shipping - Packing Nash Quad Truck for shipment - NARA - 45507104.jpg" "Packing a Nash Quad for shipment, Kenosha (National Archives)" "$NARA" 2600
big nara_quad "111-SC-4156 - Nash Motor Company, Kenosha, Wis. Ammunition truck, 2-ton. - NARA - 55169618.jpg" "Nash 2-ton ammunition truck, Kenosha, June 1918 (National Archives)" "$PD" 2600
big main_park1910 "Corner of Main and Park Avenue, Kenosha, Wisconsin.jpg" "Main and Park Avenue, Kenosha, postcard c.1907–15 (E. A. Bishop)" "$PD" 1600
big greetings1945 "Greetings from Kenosha, Wisconsin - Large Letter Postcard (8141253813).jpg" "Greetings from Kenosha, 1945 postcard (Curt Teich) — scan by Steve Shook" "CC BY 2.0" 1000
big brass_mill "VIEW FROM SOUTHEAST CORNER OF SHOP FLOOR, SHOWING MILL IN OPERATION; EIGHT MEN WORKED THE NO. 31 MILL DURING THE EIGHT-HOUR SHIFT - American Brass Company, Kenosha Works, Hot Roll HAER WIS,30-KEN,1A-5.tif" "American Brass, Kenosha Works, hot roll mill (HAER, Library of Congress)" "$PD" 2600

# ── AMC, Chrysler, the engine plant ──
big engine_line1997 "Engine Conveyor (3946792114).jpg" "Kenosha Engine assembly line, 1997 — Jim Trottier" "CC BY-SA 2.0" 640
big amc_four "Kenosha History Center August 2026 11 (2.5 L AMC Straight Four).jpg" "AMC 2.5 L engine, Kenosha History Center — Michael Barera" "CC BY-SA 4.0" 2600
big alliance "1984 AMC-Renault Alliance Limousine.JPG" "1984 AMC-Renault Alliance — CZmarlin (Christopher Ziemnowicz)" "$PD" 2600
big hornets_lake "AMC Hornets in Kenosha Wisconsin.JPG" "AMC Hornets by the lake in Kenosha — CZmarlin" "$PD" 2600
big javelin_kenosha "1971 AMC Javelin SST red Kenosha street.JPG" "1971 AMC Javelin in Kenosha — CZmarlin" "$PD" 2600
big andys "AMCs at Andy's Drive-in - Kenosha Wisconsin 2.jpg" "AMC and Rambler clubs at Andy's Drive-In, Kenosha — CZmarlin" "$PD" 2600
big metro_lake "Metropolitan convertible red by lake.JPG" "Metropolitan at the Rambler centennial, Kenosha, 2002 — CZmarlin" "$PD" 2600
big rambler1911 "1911 Rambler automobile in Kenosha WI reproduction.jpg" "1911 Rambler in Kenosha — CZmarlin" "$PD" 2600
big rambler_hc "Kenosha History Center August 2026 12 (1902-03 Rambler Runabout).jpg" "1902–03 Rambler, Kenosha History Center — Michael Barera" "CC BY-SA 4.0" 2600
big hc_inside "Kenosha History Center August 2026 01.jpg" "Kenosha History Center — Michael Barera" "CC BY-SA 4.0" 2600
big home25a "1974 AMC Ambassador Brougham sedan all black with 401 V8 in 2025 Kenosha 01of15.jpg" "1974 AMC Ambassador at the 2025 Kenosha Homecoming — CZmarlin" "CC BY 4.0" 2600
big home25b "1973 AMC Ambassador Brougham hardtop in Cordoba Brown and cinnamon with 401 at 2025 Kenosha 1of6.jpg" "1973 AMC Ambassador at the 2025 Kenosha Homecoming — CZmarlin" "CC BY 4.0" 2600
big home25c "1974 AMC Ambassador Brougham sedan all black with 401 V8 in 2025 Kenosha 05of15.jpg" "1974 AMC Ambassador at the 2025 Kenosha Homecoming — CZmarlin" "CC BY 4.0" 2600
big uaw2010 "Tom Barrett in Kenosha (4349399161).jpg" "UAW retiree breakfast, Kenosha, Feb 2010 — Tom Barrett campaign" "CC BY 2.0" 2600
fl rally09_quality 26467954@N04 3544431424
fl rally09_needs 26467954@N04 3543625505
fl rally09_gate 26467954@N04 3544491498
fl rally09_plant 26467954@N04 3544489262
fl rally09_kid 26467954@N04 3544495160
fl rally09_invest 26467954@N04 3543623451
fl rally09_fence 26467954@N04 3544433424
fl rally09_hall 26467954@N04 3502292661
fl rally09_open 26467954@N04 3503135810
fl rally09_keep 26467954@N04 3543652551
fl rally09_tax 26467954@N04 3543621175
fl rally09_wall 26467954@N04 3543647083

# ── Kenosha now ──
big harbor26 "Kenosha August 2026 10 (HarborPark).jpg" "HarborPark, Aug 2026 — Michael Barera" "CC BY-SA 4.0" 2600
big celebration26 "Kenosha August 2026 09 (Celebration Place at HarborPark).jpg" "Celebration Place, HarborPark, 2026 — Michael Barera" "CC BY-SA 4.0" 2600
big streetcar26 "Kenosha August 2026 01 (streetcar at Promenade-Art Walk).jpg" "Streetcar at the Promenade, 2026 — Michael Barera" "CC BY-SA 4.0" 2600
big streetcar22 "Kenosha July 2022 023 (streetcar at Promenade-Art Walk).jpg" "Streetcar at the Promenade, 2022 — Michael Barera" "CC BY-SA 4.0" 2600
big streetcar_orange "Kenosha streetcar 4615 on 56th St at 1st Ave in 2005.jpg" "Streetcar 4615 on 56th Street, 2005 — David Wilson" "CC BY 2.0" 1113
big harbor_pd "Kenosha Harborpark.jpg" "HarborPark with a streetcar, 2007 — Kenokewl" "$PD" 2600
big harbor_view "Kenosha Harborpark 2.jpg" "HarborPark across the harbour — Kenokewl" "CC BY-SA 3.0" 750
big harbor22 "Kenosha July 2022 009 (HarborPark).jpg" "HarborPark, 2022 — Michael Barera" "CC BY-SA 4.0" 2600
big museum22 "Kenosha July 2022 005 (Kenosha Public Museum).jpg" "Kenosha Public Museum — Michael Barera" "CC BY-SA 4.0" 2600
big mammoth "Samantha Machalik & Mammoth.jpg" "The Schaefer mammoth, Kenosha Public Museum — Samantha Machalik" "CC BY-SA 4.0" 2000
big lighthouse "Kenosha July 2022 012 (Kenosha North Pier Light).jpg" "Kenosha North Pier Light — Michael Barera" "CC BY-SA 4.0" 2600
big southport "Kenosha Southport Lighthouse.jpg" "Southport Lighthouse — Dave Piasecki" "$PD" 1640
big st56_26 "Kenosha August 2026 06 (56th Street).jpg" "56th Street, 2026 — Michael Barera" "CC BY-SA 4.0" 2600
big downtown06 "Kenosha WI Downtown.jpg" "Downtown Kenosha, 2006 — Richie Diesterheft" "CC BY 2.0" 1600
big sixth15 "South on 6th Ave. from 56th St., Kenosha, WI.jpg" "6th Avenue from 56th Street, 2015 — artistmac" "CC BY-SA 2.0" 2600
big ave30_25 "30th Ave at 89th St - Kenosha, WI - June 2025.jpg" "30th Avenue, June 2025 — AlphaBeta135" "CC BY 4.0" 2600
big townhouses25 "Townhouses at 56th St - Kenosha, WI - June 2025.jpg" "Townhouses on 56th Street, 2025 — AlphaBeta135" "CC BY 4.0" 2600
big lakefront20 "Kenosha Lakefront.jpg" "Kenosha lakefront, 2020 — Asher Heimermann" "CC BY 3.0" 2600
big station16 "Kenosha Station.jpg" "Kenosha Metra station — Adam Moss" "CC BY-SA 2.0" 2600
fl streetshop14 32693718@N07 15598539123
fl lake_jim25 42546226@N08 3954744912
fl lake_jim13 42546226@N08 3953936461
big omni "1985 Dodge Omni in Graphic Red, front right, 04-23-2024.jpg" "1985 Dodge Omni, photographed in Pennsylvania — Cutlass" "CC0" 2600
big nash1925 "1925 Nash automobile.JPG" "1925 Nash at a car show in Kenosha — CZmarlin (Christopher Ziemnowicz)" "$PD" 1550
