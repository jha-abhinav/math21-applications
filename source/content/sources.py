"""Source cards: every published value used anywhere in the collection.

Each card was opened and read on December 7, 2026 (or the date in its note).
`rows` hold the exact published values used, as written by the source (units included).
Secondary sources are labeled as secondary in their notes.
"""

ACCESSED = "2026-12-07"

S = {}

def card(key, title, url, kind, note, rows, headers=("Quantity", "Published value")):
    S[key] = {"title": title, "url": url, "kind": kind, "note": note,
              "headers": list(headers), "rows": [list(r) for r in rows]}

# ---------------------------------------------------------------- Week 2
card("tnau_rice", "Rice: application of inorganic fertilizers (TNAU Agritech Portal)",
     "https://agritech.tnau.ac.in/agriculture/agri_cropproduction_cereals_rice_tranpudlow_mainfield_nutrient_mgmt_inorganic.html",
     "Published agricultural recommendation",
     "Tamil Nadu Agricultural University, Coimbatore, India; accessed December 7, 2026. The page recommends soil-test-based doses first and "
     "gives these blanket recommendations for transplanted rice when that is not possible.",
     [("Short-duration varieties, Cauvery delta and Coimbatore tract (N : P2O5 : K2O)", "150 : 50 : 50 kg/ha"),
      ("Short-duration varieties, other tracts", "120 : 40 : 40 kg/ha"),
      ("Medium- and long-duration varieties (wet season)", "150 : 50 : 50 kg/ha"),
      ("Hybrid rice", "175 : 60 : 60 kg/ha")])
card("vt_grades", "Calculating fertilizer rates (Virginia Cooperative Extension publication 424-035)",
     "https://pubs.ext.vt.edu/424/424-035.html",
     "Published extension guidance",
     "Virginia Tech and Virginia State University extension; accessed December 7, 2026. A grade such as 18-46-0 means a minimum of "
     "18% N, 46% P2O5, and 0% K2O by weight.",
     [("Urea", "46-0-0"), ("Diammonium phosphate (DAP)", "18-46-0"), ("Potassium chloride (muriate of potash)", "0-0-60")])
card("icao_v3", "ICAO Carbon Emissions Calculator, methodology version 3 (August 2010)",
     "https://www.icao.int/sites/default/files/sp-files/environmental-protection/CarbonOffset/Documents/ICAO%20MethodologyV3.pdf",
     "Published methodology",
     "International Civil Aviation Organization, Montreal; accessed December 7, 2026. Later ICAO calculator documents round the same constant to 3.16.",
     [("Constant: tonnes of CO2 produced by burning a tonne of aviation fuel", "3.157")])
card("ciaaw", "Standard atomic weights (IUPAC Commission on Isotopic Abundances and Atomic Weights)",
     "https://www.ciaaw.org/atomic-weights.htm",
     "Published reference values",
     "CIAAW 2024 values, accessed December 7, 2026. Bracketed values are intervals for normal materials; the problems use the "
     "conventional values H 1.008, C 12.011, O 15.999, Na 22.990, Cl 35.45, K 39.098, Ca 40.078, and S 32.06.",
     [("Hydrogen", "[1.007 84, 1.008 11]"), ("Carbon", "[12.0096, 12.0116]"), ("Oxygen", "[15.999 03, 15.999 77]"),
      ("Sodium", "22.989 769 28(2)"), ("Chlorine", "[35.446, 35.457]"), ("Potassium", "39.0983(1)"), ("Calcium", "40.078(4)"), ("Sulfur", "[32.059, 32.076]")])
card("fao_nile", "The Nile Basin, in Irrigation potential in Africa: a basin approach (FAO, 1997)",
     "https://www.fao.org/4/w4347e/w4347e0k.htm",
     "Published agency report",
     "Food and Agriculture Organization of the United Nations; accessed December 7, 2026. The report notes that average discharges vary "
     "greatly with the period considered, and that less than half of the water entering the Sudd flows out into the White Nile.",
     [("Mongalla (White Nile), 1912–1982", "33.1 km³/yr"), ("Malakal (White Nile), 1912–1982", "29.6 km³/yr"),
      ("Khartoum (Blue Nile), 1912–1982", "50.1 km³/yr"), ("Mouth of the Atbara, 1912–1982", "10.6 km³/yr"),
      ("Dongola (Nile), 1912–1982", "82.7 km³/yr"),
      ("Sudd, 1905–1980: discharge at Mongalla / at tail of swamps / disappeared", "33.0 / 16.1 / 16.9 km³/yr (51.2%)")])

# ---------------------------------------------------------------- Week 3
card("ioc_medals", "Paris 2024: the Olympic and Paralympic medals have been revealed (IOC, 8 February 2024)",
     "https://www.olympics.com/ioc/news/paris-2024-olympic-paralympic-medals-reveal-eiffel-tower",
     "Published organizer figures",
     "International Olympic Committee news, accessed December 7, 2026. The article lists 18 g of Eiffel Tower iron among its key figures; "
     "news reports (AP) state that the iron piece in each medal weighs 18 g.",
     [("Medals produced", "5,084"), ("Gold medal", "529 g"), ("Silver medal", "525 g"), ("Bronze medal", "455 g"),
      ("Iron from the Eiffel Tower", "18 g"), ("Diameter / thickness", "85 mm / 9.2 mm")])
card("npr_medals", "The Paris Olympics medals will have pieces of the Eiffel Tower (NPR / Associated Press, 9 February 2024)",
     "https://www.npr.org/2024/02/09/1230330335/paris-olympics-medals-eiffel-tower",
     "News report (secondary)",
     "Accessed December 7, 2026. Secondary source for the composition of the medals.",
     [("Iron pieces embedded in the center of each medal", "18 grams each"),
      ("Gold medals", "529 grams; made of silver and plated with 6 grams of gold"),
      ("Bronze medals", "455 grams; a copper, tin and zinc alloy")])
card("doe_smr", "Hydrogen Production: Natural Gas Reforming (U.S. Department of Energy)",
     "https://www.energy.gov/node/807286",
     "Published agency information",
     "Hydrogen and Fuel Cell Technologies Office, accessed December 7, 2026.",
     [("Share of U.S. hydrogen made by natural gas reforming", "95%"),
      ("Steam-methane reforming reaction", "CH4 + H2O (+ heat) → CO + 3H2"),
      ("Water-gas shift reaction", "CO + H2O → CO2 + H2 (+ small amount of heat)"),
      ("Partial oxidation of methane", "CH4 + ½O2 → CO + 2H2 (+ heat)")])
card("usgs_lp_mech", "Aftershock slip behavior of the 1989 Loma Prieta, California earthquake (Oppenheimer, 1990)",
     "https://www.usgs.gov/publications/aftershock-slip-behavior-1989-loma-prieta-california-earthquake",
     "Peer-reviewed paper (USGS record)",
     "Geophysical Research Letters 17, 1199–1202; abstract on the USGS publications page, accessed December 7, 2026.",
     [("Main shock mechanism", "strike N130°E, dip 70°SW, rake 140°")])
card("usgs_lp_slip", "Geodetic estimate of coseismic slip during the 1989 Loma Prieta, California, earthquake (Lisowski et al., 1990)",
     "https://www.usgs.gov/publications/geodetic-estimate-coseismic-slip-during-1989-loma-prieta-california-earthquake",
     "Peer-reviewed paper (USGS record)",
     "Geophysical Research Letters 17, 1437–1440; abstract accessed December 7, 2026. The Berkeley Seismological Laboratory’s summary "
     "quotes the two slip components the other way round (1.2 m strike slip, 1.6 m reverse); the problems follow this USGS paper.",
     [("Rupture", "37 km along strike, dipping 70° to the SW, from about 5 to 17.5 km depth"),
      ("Right-lateral strike slip", "1.6 ± 0.3 m"), ("Reverse slip", "1.2 ± 0.3 m")])

# ---------------------------------------------------------------- Week 4
card("w3c_conv", "CSS Color Module Level 4: sample code for color conversions (W3C, conversions.js)",
     "https://drafts.csswg.org/css-color-4/conversions.js",
     "Published standard (sample code)",
     "World Wide Web Consortium, CSS Working Group; accessed December 7, 2026. The matrices are given as exact fractions or decimals.",
     [("lin_sRGB_to_XYZ, row X", "506752/1228815, 87881/245763, 12673/70218"),
      ("lin_sRGB_to_XYZ, row Y", "87098/409605, 175762/245763, 12673/175545"),
      ("lin_sRGB_to_XYZ, row Z", "7918/409605, 87881/737289, 1001167/1053270"),
      ("D65 white", "[0.3127/0.3290, 1, (1 − 0.3127 − 0.3290)/0.3290]"),
      ("D50 white", "[0.3457/0.3585, 1, (1 − 0.3457 − 0.3585)/0.3585]"),
      ("D65_to_D50 (Bradford), row 1", "1.0479297925449969, 0.022946870601609652, −0.05019226628920524"),
      ("D65_to_D50, row 2", "0.02962780877005599, 0.9904344267538799, −0.017073799063418826"),
      ("D65_to_D50, row 3", "−0.009243040646204504, 0.015055191490298152, 0.7518742814281371")])
card("alma_site", "ALMA site (ALMA Science Portal, ESO)",
     "https://almascience.eso.org/about-alma/alma-site",
     "Published observatory information",
     "European Southern Observatory for the ALMA partnership; accessed December 7, 2026.",
     [("Antennas", "Chajnantor plateau of the Chilean Andes, altitude 5000 meters"),
      ("Geographical location", "latitude: −23.029°; longitude: −67.755°")])
card("icomos_jm", "Jantar Mantar (India) No 1338: ICOMOS evaluation of the nomination (UNESCO World Heritage Centre)",
     "https://whc.unesco.org/document/152416",
     "Published heritage evaluation",
     "ICOMOS advisory evaluation, 2010; accessed December 7, 2026. Elsewhere the same document gives the instrument’s height as 27 m; "
     "the problems use the detailed dimensions below.",
     [("Brihat Samrat Yantra gnomon (triangular meridian wall)", "height 22.6 m, including 3.5 m below ground; hypotenuse 50.1 m"),
      ("Quadrant scales", "two, with a 15.15 m radius")])
card("wiki_jm", "Jantar Mantar, Jaipur (Wikipedia)",
     "https://en.wikipedia.org/wiki/Jantar_Mantar,_Jaipur",
     "Encyclopedia (secondary)",
     "Accessed December 7, 2026; secondary source for the coordinates and the gnomon’s orientation.",
     [("Coordinates", "26°55′29″N 75°49′29″E"), ("Completed", "1734, by Maharaja Sawai Jai Singh II"), ("Samrat Yantra gnomon", "hypotenuse parallel to the Earth’s axis")])

# ---------------------------------------------------------------- Week 5
card("unicef_ors", "ORS low osm. 20.5g/1L, product S1561143 (UNICEF Supply Catalogue)",
     "https://supply.unicef.org/s1561143.html",
     "Published product specification",
     "UNICEF Supply Division, Copenhagen; accessed December 7, 2026. The same formula is on the WHO Model List of Essential Medicines.",
     [("Anhydrous glucose", "13.5 g"), ("Sodium chloride", "2.6 g"), ("Trisodium citrate, dihydrate", "2.9 g"),
      ("Potassium chloride", "1.5 g"), ("Sodium / chloride / citrate / potassium", "75 / 65 / 10 / 20 mmol/l ± 10 %"),
      ("Glucose", "75 mmol/l ± 10 %"), ("Osmolarity of prepared solution", "245 mOsm/l")])

# ---------------------------------------------------------------- Week 6
card("cod_gypsum", "Gypsum, entry 5000039 (Crystallography Open Database; Cole and Lancucki, Acta Cryst. B 30, 921–929, 1974)",
     "https://www.crystallography.net/cod/5000039.html",
     "Published crystal structure (database)",
     "Accessed December 7, 2026. Other refinements give slightly different cells (for example a = 5.679, b = 15.202, c = 6.522 Å, β = 118.43°).",
     [("a, b, c", "5.670(2), 15.201(2), 6.533(2) Å"), ("α, β, γ", "90°, 118.60(7)°, 90°"),
      ("Cell volume", "494.4 Å³"), ("Formula units per cell, Z", "4"), ("Measured density", "2.31 g/cm³")])

card("omlc_hb", "Tabulated molar extinction coefficient for hemoglobin in water (Oregon Medical Laser Center)",
     "https://omlc.org/spectra/hemoglobin/summary.html",
     "Published reference data",
     "Compiled by Scott Prahl from data of W. B. Gratzer and N. Kollias, 1998; accessed December 7, 2026. Absorbance = e × (molar "
     "concentration) × (path length in cm), with 64,500 g/mole for hemoglobin; a typical whole-blood value is 150 g Hb/liter.",
     [("660 nm: HbO2 / Hb", "319.6 / 3226.56 cm⁻¹/M"), ("800 nm: HbO2 / Hb", "816 / 761.72 cm⁻¹/M"),
      ("940 nm: HbO2 / Hb", "1214 / 693.44 cm⁻¹/M"), ("Gram molecular weight of hemoglobin", "64,500 g/mole")])
card("britannica_polynesia", "Polynesian culture (Encyclopaedia Britannica)",
     "https://www.britannica.com/place/Polynesia",
     "Encyclopedia (secondary)",
     "Accessed December 7, 2026.",
     [("Extent", "a huge triangular area of the east-central Pacific Ocean, apex at the Hawaiian Islands, base angles at New Zealand (Aotearoa) and Easter Island (Rapa Nui)")])

# ---------------------------------------------------------------- Week 7
card("hamming1950", "Error detecting and error correcting codes (R. W. Hamming, Bell System Technical Journal 29, 147–160, April 1950)",
     "https://zoo.cs.yale.edu/classes/cs323/doc/Hamming.pdf",
     "Peer-reviewed paper (copy hosted for a Yale course)",
     "Accessed December 7, 2026. Also archived at archive.org (bstj29-2-147).",
     [("Check positions", "1, 2, 4, 8, ..."), ("Check 1 / 2 / 3 (7-position code)", "positions 1,3,5,7 / 2,3,6,7 / 4,5,6,7"),
      ("Checking number", "the position of any single error, with the zero value meaning no error"),
      ("Seven-position single error correcting code", "admits of 16 code symbols"),
      ("Double error detection", "add one more position for checking all the previous positions, using an even parity check")])
card("noaa_harcon", "Harmonic constituents, Monterey, CA, station 9413450 (NOAA Tides and Currents, CO-OPS metadata API)",
     "https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/9413450/harcon.json?units=metric",
     "Published agency data",
     "NOAA Center for Operational Oceanographic Products and Services; accessed December 7, 2026. Amplitudes in meters, phases in degrees, "
     "speeds in degrees per hour. (The Santa Cruz station, 9413745, has no published constituents.)",
     [("M2: amplitude, local phase, speed", "0.491 m, 309.4°, 28.984104 °/h"), ("S2", "0.13 m, 300.1°, 30.0 °/h"),
      ("N2", "0.112 m, 287.5°, 28.43973 °/h"), ("K1", "0.366 m, 99.3°, 15.041069 °/h"),
      ("O1", "0.229 m, 92.0°, 13.943035 °/h"), ("P1", "0.115 m, 96.2°, 14.958931 °/h")],
     headers=("Constituent", "Published value"))
card("noaa_ozone_q8", "Twenty Questions and Answers About the Ozone Layer: 2022 Update, Q8 (NOAA Chemical Sciences Laboratory / WMO–UNEP)",
     "https://csl.noaa.gov/assessments/ozone/2022/downloads/twentyquestions/Q8.pdf",
     "Published scientific assessment",
     "Accessed December 7, 2026. Polar Cycle 2 dominates in the Antarctic late winter and spring, when ClO abundances are large.",
     [("Cycle 1", "ClO + O → Cl + O2; Cl + O3 → ClO + O2; net O + O3 → 2O2"),
      ("Polar Cycle 2", "ClO + ClO → (ClO)2; (ClO)2 + sunlight → ClOO + Cl; ClOO → Cl + O2; 2(Cl + O3 → ClO + O2); net 2O3 → 3O2")])

# ---------------------------------------------------------------- Week 8
card("cccbdb_co2", "Experimental vibrational frequencies of CO2 (NIST Computational Chemistry Comparison and Benchmark Database)",
     "https://cccbdb.nist.gov/exp2x.asp?casno=124389&charge=0",
     "Published reference data",
     "National Institute of Standards and Technology; values from G. Herzberg (1945). Accessed December 7, 2026.",
     [("Mode 1, Σg, symmetric stretch", "1333 cm⁻¹"), ("Mode 2, Σu, antisymmetric stretch", "2349 cm⁻¹"), ("Mode 3, Πu, bend", "667 cm⁻¹")])
card("crowder1994", "Predicting the impact of turtle excluder devices on loggerhead sea turtle populations (Crowder et al., Ecological Applications 4, 437–445, 1994)",
     "https://kevintshoemaker.github.io/NRES-470/Crowder1994.pdf",
     "Peer-reviewed paper (copy hosted for a University of Nevada, Reno course)",
     "Accessed December 7, 2026. The paper reduces the seven-stage model of Crouse, Crowder and Caswell (1987) to five stages; with the revised "
     "small-juvenile survivorship it reports a calculated decline of 4.96% per year.",
     [("Row 1 (fecundities)", "0, 0, 0, 4.665, 61.896"), ("Row 2", ".675, .703, 0, 0, 0"), ("Row 3", "0, .047, .657, 0, 0"),
      ("Row 4", "0, 0, .019, 0.682, 0"), ("Row 5", "0, 0, 0, 0.061, 0.8091"),
      ("Stages", "eggs/hatchlings, small juveniles, large juveniles, subadults, adults"),
      ("Stable stage distribution (Table 3)", "0.2385, 0.6478, 0.1033, 0.0073, 0.0031"),
      ("With seasonal turtle excluder device rules", "the population grows at 3.6%/yr")])
card("mindat_calcite", "Calcite (Mindat.org, Hudson Institute of Mineralogy)",
     "https://www.mindat.org/min-859.html",
     "Mineral database",
     "Accessed December 7, 2026. Indices for yellow light; calcite is optically uniaxial (−).",
     [("RI values", "nω = 1.658, nε = 1.486"), ("Maximum birefringence", "δ = 0.172")])
card("rs_sunstone", "Mysteries of the Viking sunstone (The Royal Society, news, 2 November 2011)",
     "https://royalsociety.org/news/2011/mysteries-of-the-viking-sunstone/",
     "Published news release about a peer-reviewed paper",
     "Accessed December 7, 2026. Reports research by Ropars and colleagues in Proceedings of the Royal Society A.",
     [("Summary", "Research published in Proceedings of the Royal Society A suggests that Vikings may have used Iceland spar to navigate at sea"),
      ("Finding", "Iceland spar, a transparent variety of calcite, could well be the material of the ’sunstone’ of the sagas")])

# ---------------------------------------------------------------- Week 9
card("brin_page", "The anatomy of a large-scale hypertextual Web search engine (S. Brin and L. Page, Stanford University, 1998)",
     "http://infolab.stanford.edu/~backrub/google.html",
     "Peer-reviewed conference paper (authors’ copy)",
     "Accessed December 7, 2026. Published in the Proceedings of the Seventh International World Wide Web Conference (1998).",
     [("PageRank of page A", "PR(A) = (1-d) + d (PR(T1)/C(T1) + ... + PR(Tn)/C(Tn))"), ("Damping factor", "We usually set d to 0.85"),
      ("Interpretation", "The probability that the random surfer visits a page is its PageRank"),
      ("Computation", "PageRank can be calculated using a simple iterative algorithm, and corresponds to the principal eigenvector of the normalized link matrix of the web")])
card("swinton2016", "Novel Fibonacci and non-Fibonacci structure in the sunflower: results of a citizen science experiment (Swinton, Ochu et al., Royal Society Open Science 3: 160091, 2016)",
     "https://pmc.ncbi.nlm.nih.gov/articles/PMC4892450/",
     "Peer-reviewed paper (open access)",
     "Turing’s Sunflowers project, Museum of Science and Industry, Manchester, 2012; accessed December 7, 2026.",
     [("Sunflowers with data collected", "657"), ("Parastichy numbers evaluated (most reliable subset)", "768"),
      ("Fibonacci numbers / with Fibonacci structure", "565 / 632 (82%)"), ("Without Fibonacci structure", "136 (18%)")])
card("eccc_gl", "Great Lakes maps: physical features of the Great Lakes basin (Environment and Climate Change Canada)",
     "https://www.canada.ca/en/environment-climate-change/services/great-lakes-protection/maps.html",
     "Published agency data",
     "Government of Canada; accessed December 7, 2026. The same retention times appear in the U.S. EPA’s Great Lakes Atlas; the U.S. EPA "
     "describes retention time as a measure based on the volume of water in a lake and the mean rate of outflow.",
     [("Volume, Michigan / Huron", "4,920 / 3,540 km³"), ("Retention time, Superior / Michigan / Huron / Erie / Ontario", "191 / 99 / 22 / 2.6 / 6 years")])

card("uom_turing", "Turing’s Sunflowers: Growing Alan Turing’s legacy (The University of Manchester, news, 18 May 2016)",
     "https://www.manchester.ac.uk/discover/news/turings-sunflowers-growing-alan-turings-legacy",
     "Published university news release",
     "Accessed December 7, 2026.",
     [("Turing at Manchester", "From 1948 until his death, Turing worked at The University of Manchester"),
      ("Fibonacci phyllotaxis", "Turing was one of a number of scientists who tried to explain ’Fibonacci phyllotaxis’"),
      ("Project", "led by the Museum of Science and Industry in Manchester and the Manchester Science Festival")])
card("glerl_gl", "Physical characteristics of the Great Lakes (NOAA Great Lakes Environmental Research Laboratory)",
     "https://apps.glerl.noaa.gov/coastwatch/webdata/statistic/physical.html",
     "Published agency data",
     "From The Great Lakes: An Environmental Atlas and Resource Book (Government of Canada and U.S. EPA, third edition, 1995); accessed December 7, 2026.",
     [("Outlet: Superior / Michigan / Huron", "St. Marys River / Straits of Mackinac / St. Clair River"),
      ("Retention time: Michigan / Huron", "99 / 22 years")])

# ---------------------------------------------------------------- Week 10
card("nasa_planets", "Planetary Fact Sheet, metric (NASA Space Science Data Coordinated Archive)",
     "https://nssdc.gsfc.nasa.gov/planetary/factsheet/",
     "Published agency data",
     "David R. Williams, NASA Goddard Space Flight Center; accessed December 7, 2026.",
     [("Mercury", "57.9 × 10⁶ km; 88.0 days"), ("Venus", "108.2 × 10⁶ km; 224.7 days"), ("Earth", "149.6 × 10⁶ km; 365.2 days"),
      ("Mars", "228.0 × 10⁶ km; 687.0 days"), ("Jupiter", "778.5 × 10⁶ km; 4331 days"), ("Saturn", "1432.0 × 10⁶ km; 10,747 days")],
     headers=("Planet", "Distance from Sun; orbital period"))
card("hko_normals", "Monthly meteorological normals for Hong Kong, 1991–2020 (Hong Kong Observatory)",
     "https://www.hko.gov.hk/en/cis/normal/1991_2020/normals.htm",
     "Published agency data",
     "Hong Kong Observatory headquarters station; accessed December 7, 2026. Mean daily air temperature, °C.",
     [("Jan–Jun", "16.5, 17.1, 19.5, 23.0, 26.3, 28.3"), ("Jul–Dec", "28.9, 28.7, 27.9, 25.7, 22.2, 18.2"), ("Year", "23.5")])
card("wiki_wc22c", "2022 FIFA World Cup Group C (Wikipedia)",
     "https://en.wikipedia.org/wiki/2022_FIFA_World_Cup_Group_C",
     "Encyclopedia (secondary)",
     "Accessed December 7, 2026; secondary source for the results, which are also on FIFA’s match pages.",
     [("22 November", "Argentina 1–2 Saudi Arabia; Mexico 0–0 Poland"), ("26 November", "Poland 2–0 Saudi Arabia; Argentina 2–0 Mexico"),
      ("30 November", "Poland 0–2 Argentina; Saudi Arabia 1–2 Mexico"),
      ("Final points", "Argentina 6, Poland 4, Mexico 4, Saudi Arabia 3")])

# ---------------------------------------------------------------- Weeks 5–6 extras
card("nobel_hounsfield", "Godfrey N. Hounsfield, facts (The Nobel Prize in Physiology or Medicine 1979)",
     "https://www.nobelprize.org/prizes/medicine/1979/hounsfield/facts/",
     "Published prize record",
     "Nobel Prize Outreach; accessed December 7, 2026. The prize was shared with Allan M. Cormack.",
     [("Prize motivation", "for the development of computer assisted tomography"),
      ("Affiliation at the time of the award", "Central Research Laboratories, EMI, London, United Kingdom")])
card("garcia_naica", "Formación de megacristales naturales de yeso en Naica, México (García-Ruiz et al., Boletín de la Sociedad Geológica Mexicana 59, 63–70, 2007)",
     "https://www.redalyc.org/pdf/943/94320861005.pdf",
     "Peer-reviewed paper (open access)",
     "Accessed December 7, 2026. English abstract quoted.",
     [("Caves in the mine of Naica (Chihuahua)", "giant, faceted and transparent single crystals of gypsum (CaSO4·2H2O) up to eleven meters in length"),
      ("Growth temperature", "around 54°C")])
card("wiki_coords", "Coordinates of Honolulu, Hanga Roa (Rapa Nui), and Auckland (Wikipedia infoboxes)",
     "https://en.wikipedia.org/wiki/Polynesian_Triangle",
     "Encyclopedia (secondary)",
     "Accessed December 7, 2026, from the infoboxes of the articles Honolulu, Hanga Roa, and Auckland.",
     [("Honolulu", "21.300°N 157.850°W"), ("Hanga Roa", "27.133°S 109.417°W"), ("Auckland", "36.8492°S 174.7653°E")])

card("nasa_earth", "NASA Earth Fact Sheet",
     "https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html",
     "Published planetary parameters",
     "NASA Space Science Data Coordinated Archive, page last updated November 15, 2024, accessed December 6, 2026. "
     "The surface density, scale height, and mass of the atmosphere are global representative values.",
     [("Equatorial radius", "6378.137 km"), ("Polar radius", "6356.752 km"), ("Volumetric mean radius", "6371.000 km"),
      ("Obliquity to orbit", "23.44°"), ("Surface gravity (mean)", "9.820 m/s²"),
      ("Total mass of atmosphere", "5.1 × 10¹⁸ kg"), ("Surface density", "1.217 kg/m³"), ("Scale height", "8.5 km"),
      ("Surface pressure", "1014 mb")])

# extra Week 2 card
card("mcf_102626", "Mangala 10:26:26 (Bharat NPK 10:26:26), Mangalore Chemicals and Fertilizers",
     "https://mangalorechemicals.com/what_we_do/products_mangala_102626",
     "Published manufacturer specification",
     "Accessed December 7, 2026. Several Indian manufacturers sell the same grade under the Fertiliser Control Order.",
     [("Composition", "Contains 10% Nitrogen, 26% P2O5 and 26% K2O")])

SOURCES = S
