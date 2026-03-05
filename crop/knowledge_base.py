"""
Agricultural Knowledge Base
Rich corpus of farming process documentation for RAG retrieval.
"""

AGRICULTURAL_DOCUMENTS = [
    {
        "id": "crop_lifecycle_overview",
        "title": "Crop Lifecycle Overview",
        "content": """
The crop lifecycle refers to the complete cycle a crop goes through from planting to harvest. 
Understanding this cycle is essential for farmers to plan their activities effectively.
The main stages of a crop lifecycle are:
1. Seed Selection and Preparation
2. Land Preparation
3. Sowing / Planting
4. Germination
5. Vegetative Growth
6. Flowering and Pollination
7. Fruiting / Grain Filling
8. Maturation / Ripening
9. Harvesting
10. Post-Harvest Handling and Storage

Each stage requires specific conditions and care. The duration of each stage varies by crop species, 
climate conditions, and farming practices. For example, wheat completes its lifecycle in about 
110-150 days, while sugarcane takes 10-18 months. Rice typically takes 3-6 months depending on variety.
Understanding these timelines helps farmers align activities with seasonal weather patterns.
        """
    },
    {
        "id": "seed_selection",
        "title": "Seed Selection and Preparation",
        "content": """
Seed selection is the foundation of successful farming. Good seeds determine the quality and 
quantity of the eventual harvest. Key aspects of seed selection include:

Seed Quality Indicators:
- High germination rate (ideally above 85%)
- Uniform size and shape for consistent germination
- Free from disease, pests, and physical damage
- Appropriate variety for local climate and soil type

Types of Seeds:
- Open-pollinated seeds: Can be saved from one season for the next
- Hybrid seeds (F1): Produce uniform, high-yielding crops but cannot be reliably saved
- Certified seeds: Verified for purity and germination rate by agricultural bodies

Seed Treatment:
- Seeds are often treated with fungicides or pesticides to protect against soil-borne diseases
- Seed priming (soaking seeds in water) can improve germination speed and uniformity
- Bio-priming uses beneficial microorganisms to enhance seedling establishment
- Pelleting coats seeds for easier mechanical planting

Seed Storage Before Planting:
- Store in cool, dry conditions (temperature below 15°C, humidity below 50%)
- Use airtight containers to prevent moisture absorption
- Check viability by germinating a sample batch before mass planting
        """
    },
    {
        "id": "land_preparation",
        "title": "Land Preparation Process",
        "content": """
Land preparation creates the ideal environment for seed germination and root development. 
It is one of the most labor-intensive stages of farming.

Primary Tillage:
- Deep plowing (20-30 cm) breaks up compacted subsoil layers
- Turns over crop residues and weeds, burying them so they decompose
- Improves water infiltration and root penetration
- Done with moldboard plows, disc plows, or subsoilers

Secondary Tillage:
- Harrowing breaks up large soil clods into finer particles
- Creates a smooth, level seedbed for uniform seeding
- Incorporates surface-applied amendments into the topsoil
- Disc harrows, rotary tillers, and chain harrows are commonly used

Soil Structure and Tilth:
- Good tilth means the soil is friable (crumbly), well-aerated, and has good water-holding capacity
- Avoid over-tilling which can destroy soil structure and lead to compaction
- Conservation tillage (minimum tillage, no-till) reduces soil disturbance and maintains organic matter

Land Leveling:
- Ensures uniform water distribution, especially in paddy/rice fields
- Laser leveling achieves high precision and reduces water waste by 20-25%
- Prevents waterlogging in low spots and drought stress in high spots

Bed and Furrow Formation:
- Raised beds improve drainage and allow earlier planting in wet conditions
- Furrows channel irrigation water directly to root zones
- Mulch beds conserve moisture and suppress weeds
        """
    },
    {
        "id": "sowing_planting",
        "title": "Sowing and Planting Methods",
        "content": """
Sowing is the process of placing seeds into prepared soil at the correct depth, spacing, and time.
The method chosen depends on crop type, farm size, and available equipment.

Sowing Methods:
1. Broadcasting: Seeds are scattered uniformly over the field surface.
   - Quick and suited for small seeds like grass or clover
   - Less precise — some seeds may not be covered properly
   
2. Drilling (Row Planting): Seeds are placed in furrows at uniform depth and spacing.
   - More efficient use of seeds
   - Easier weed control and mechanized harvesting
   - Used for wheat, maize, soybean, cotton
   
3. Transplanting: Seedlings are grown in nurseries and then moved to the main field.
   - Saves main field space during nursery phase
   - Gives seedlings a head start, especially for rice, tomatoes, and onions
   - More labor-intensive than direct seeding

4. Dibbling: Individual holes are made and seeds placed one by one.
   - Very precise, minimal seed waste
   - Used for large seeds like maize, sunflower, or pumpkin

5. Hill Planting: Groups of 2-3 seeds placed at intervals.
   - Common for cucurbits (cucumbers, melons, squash)
   
Sowing Depth and Spacing:
- Depth depends on seed size — generally 2-3 times the seed diameter
- Too shallow: Seeds dry out or are eaten by birds
- Too deep: Seedling uses energy reserves before emerging
- Row spacing affects light capture, air circulation, and yield

Optimal Sowing Time:
- Depends on crop type (cool-season vs warm-season crops)
- Must align with monsoon onset for rainfed crops
- Consider frost dates for temperate crops
- Soil temperature is often more critical than calendar date
        """
    },
    {
        "id": "germination_process",
        "title": "Germination Process and Seedling Establishment",
        "content": """
Germination is the process by which a dormant seed transforms into a growing seedling. 
It is a critical phase that determines crop stand uniformity.

Stages of Germination:
1. Imbibition: The seed absorbs water, swelling and activating dormant enzymes
2. Enzyme Activation: Stored food reserves (starch, protein, fat) are broken down into usable sugars
3. Radicle Emergence: The embryonic root (radicle) emerges first, anchoring the seedling
4. Shoot Emergence: The plumule pushes upward through the soil toward light
5. Seedling Establishment: First true leaves appear and the plant begins photosynthesis

Conditions Required for Germination:
- Water: Seeds need adequate moisture (imbibition phase) — but not waterlogging
- Temperature: Each crop has an optimal germination temperature range
  * Cool-season crops (wheat, barley): 5-25°C
  * Warm-season crops (maize, soybean): 15-35°C
  * Tropical crops (rice, cotton): 20-40°C
- Oxygen: Seeds respire actively during germination — compacted or waterlogged soils reduce oxygen
- Light: Most field crops germinate regardless of light; some vegetables are light-sensitive

Factors Affecting Germination Rate:
- Seed age and viability
- Soil moisture content and distribution
- Soil temperature and consistency
- Seed bed quality (fine vs cloddy)
- Seed treatment applied

Seedling Establishment Challenges:
- Damping off disease: Fungal attack at soil level causing seedling collapse
- Soil crusting: Hard surface layer prevents shoot emergence
- Pest damage: Cutworms, birds, rodents eat emerging seedlings
- Frost damage in late planting scenarios
        """
    },
    {
        "id": "vegetative_growth",
        "title": "Vegetative Growth Stage",
        "content": """
The vegetative growth stage is the period of rapid plant development between seedling 
establishment and reproductive development. This is when the plant builds its structural framework.

Key Processes During Vegetative Growth:
- Leaf area expansion — more leaves capture more sunlight for photosynthesis
- Root system development — deeper, wider roots improve water and nutrient uptake
- Stem elongation — the main stem and branches develop and thicken
- Tiller formation — in cereals (wheat, rice), side shoots (tillers) develop from the base

Photosynthesis and Growth:
- Plants use sunlight, water, and CO₂ to produce sugars through photosynthesis
- Sugars are used for growth (biomass accumulation) and stored as starch
- Leaf Area Index (LAI) — a measure of leaf surface relative to ground area — peaks during this phase
- Optimum LAI allows maximum light interception without too much shading

Environmental Requirements:
- Adequate sunlight (8-12 hours per day for most crops)
- Consistent soil moisture — neither drought nor waterlogging
- Warm temperatures promote faster vegetative growth in most crops
- Nitrogen is the most critical nutrient during this phase for leaf and shoot development

Growth Monitoring:
- Farmers track growth stages using standardized scales (e.g., Zadoks scale for cereals)
- Scouting fields regularly helps identify early pest and disease problems
- Crop canopy closure indicates maximum ground coverage achieved

Vegetative Growth in Different Crops:
- Rice: Tillering stage lasts 25-40 days; panicle initiation follows
- Maize: V stages (V1, V2... V12) track leaf collar development
- Cotton: Square (flower bud) formation begins at 5-7 true leaves
- Potato: Stolons (underground stems) develop and begin tuber formation
        """
    },
    {
        "id": "irrigation_processes",
        "title": "Irrigation Processes and Water Management",
        "content": """
Irrigation is the controlled application of water to crops to supplement rainfall and meet 
crop water requirements. Proper irrigation is critical to achieving good yields.

Types of Irrigation Systems:
1. Surface/Flood Irrigation:
   - Water flows across the field by gravity
   - Furrow irrigation channels water between crop rows
   - Basin irrigation floods flat fields (common for rice paddy)
   - Inexpensive but can be water-wasteful and lead to waterlogging

2. Sprinkler Irrigation:
   - Water is pumped through pipes and sprinkled from overhead nozzles
   - Mimics rainfall — good for uneven terrain
   - Suitable for a wide range of crops including vegetables and field crops
   - Center-pivot systems rotate in a circle to cover large fields

3. Drip/Micro Irrigation:
   - Water delivered directly to the root zone through emitters/drippers
   - Highly water-efficient (up to 90% efficiency)
   - Reduces weed growth and foliar disease
   - Ideal for vegetables, fruits, and row crops in water-scarce regions

4. Sub-surface Irrigation:
   - Pipes or tubes buried below soil surface deliver water to root zone
   - Minimizes evaporation losses
   - Used in high-value crops

Irrigation Scheduling:
- Based on crop water requirement (ETc = Reference ET × Crop coefficient Kc)
- Soil moisture monitoring using tensiometers or capacitance probes
- Weather-based scheduling using evapotranspiration data
- Visual crop stress indicators: leaf rolling, wilting in early morning

Critical Irrigation Periods by Crop:
- Rice: Continuous flooding from transplanting to grain filling
- Wheat: Crown root initiation, booting, and grain filling stages
- Maize: Silking and grain filling stages
- Cotton: Boll development stage

Water Quality Considerations:
- Salinity — high salt concentration damages roots and reduces water uptake
- Sodicity — sodium causes soil to lose structure and become hard
- pH — very acidic or alkaline water affects nutrient availability
        """
    },
    {
        "id": "flowering_pollination",
        "title": "Flowering and Pollination Stage",
        "content": """
The flowering (reproductive) stage is when the plant transitions from vegetative growth to 
producing flowers, which will eventually become fruits or seeds.

Flower Development:
- Floral initiation is triggered by changes in day length (photoperiod) and/or temperature
- Short-day plants (rice, sorghum) flower when nights are longer than a critical threshold
- Long-day plants (wheat, oats) flower when days are long
- Day-neutral plants (maize, cotton) flower based on age, not photoperiod

Types of Pollination:
1. Self-Pollination:
   - Pollen from the same plant fertilizes its own flowers
   - Common in wheat, barley, rice, soybean, tomato
   - Produces uniform offspring

2. Cross-Pollination:
   - Pollen transferred between different plants
   - Essential for maize (wind-pollinated), sunflowers (insect-pollinated), and many fruits/vegetables
   - Requires overlap in flowering times of pollinators

Pollination Agents:
- Wind: Cereal crops, grasses — produces large amounts of lightweight pollen
- Insects: Bees, butterflies, moths, flies — attracted by flower color, scent, nectar
- Water: Some aquatic plants
- Birds and Bats: Some tropical and subtropical fruit crops

Factors Affecting Pollination Success:
- Temperature extremes during anthesis (pollen shed) reduce pollen viability
- High humidity promotes disease and pollen clumping
- Drought stress during flowering is a major cause of yield loss
- Pesticide applications during bloom can harm pollinators

Significance for Yield:
- Poor pollination leads to empty grains, missing kernels, and reduced fruit set
- For maize, good pollen shed and silk synchrony are critical for full cob development
- For vegetables and fruits, adequate pollinator visitation determines marketable yield
        """
    },
    {
        "id": "grain_filling_maturation",
        "title": "Grain Filling and Maturation Process",
        "content": """
After successful fertilization, the crop enters the grain filling and maturation phase — 
one of the most critical periods for final yield determination.

Grain Filling Process:
- After fertilization, the ovule develops into a seed/grain
- Carbohydrates produced by photosynthesis are transported from leaves, stem, and roots to the developing grain
- Proteins are also mobilized and stored in the grain
- This process is highly sensitive to environmental stress

Stages of Grain Development (using wheat as example):
1. Watery ripe: Grain is soft, mostly water, no starch yet
2. Milky stage: White milky fluid inside — starch accumulation begins
3. Dough stage: Grain is soft dough consistency — most starch deposited
4. Hard dough: Grain hardens, moisture content drops to 35-40%
5. Physiological maturity: Maximum dry matter in grain; black layer forms at base (in maize)
6. Harvest maturity: Grain dried to safe storage moisture (12-14%)

Factors Affecting Grain Filling:
- Temperature: High temperatures speed maturation but reduce grain filling duration (smaller, lighter grains)
- Drought stress: Reduces carbohydrate supply and accelerates leaf senescence
- Late-season diseases (e.g., stem rust, Fusarium head blight) reduce grain filling efficiency
- Lodging (stem collapse) cuts off nutrient supply to grain

Leaf Senescence During Maturation:
- Leaves gradually yellow as nitrogen and other nutrients are remobilized to the grain
- Green leaf area is maintained as long as possible for maximum photosynthate supply
- Stay-green trait in some varieties extends the functional grain filling period

Importance of Timely Harvest:
- Delayed harvest after physiological maturity leads to shattering, weathering, and quality loss
- Early harvest may result in immature grain with poor storability
        """
    },
    {
        "id": "harvesting_process",
        "title": "Harvesting Process and Techniques",
        "content": """
Harvesting is the process of gathering mature crops from the field. Proper harvesting 
techniques minimize losses and preserve crop quality.

Determining Harvest Readiness:
- Grain moisture content measurement (using moisture meters)
- Visual indicators: Yellowing of leaves, hardening of grain, brown/dry husks
- Physical tests: Thumbnail impression test, cracking test
- Calendar/growing degree days from planting date

Harvesting Methods:
1. Manual Harvesting:
   - Using sickles, scythes, or hand-pulling
   - Still common in small-scale farming and for specialty crops
   - Labor-intensive but gentle on the crop
   - Allows selective harvesting at optimal maturity

2. Mechanical Harvesting:
   - Combine harvesters cut, thresh, and separate grain in one operation
   - Reduces labor and time significantly
   - Requires flat fields and uniform crop maturity
   - Used extensively for wheat, rice, maize, soybean

3. Manual-Assisted Harvesting:
   - Reapers cut crop but threshing done separately
   - Common where full mechanization is too expensive

Threshing:
- Separation of grain from the rest of the plant (straw, husks)
- Manual threshing: Beating bundles against a hard surface
- Mechanical threshers: Drum threshers, peg threshers
- Combined threshing in combine harvesters

Harvest Losses:
- Pre-harvest losses: Shattering in the field due to delayed harvest
- Harvest losses: Cut losses (grain left uncut), threshing losses, separation losses
- Post-harvest losses begin at this stage if grain is not handled carefully
- Total harvest losses can reach 10-25% of potential yield if not managed

Crop-Specific Harvesting Notes:
- Rice: Harvested at 20-25% grain moisture; dried before storage
- Wheat: Harvested at 14-20% moisture; may need field drying
- Maize: Can be harvested as fresh corn or dry grain (at 14-18% moisture)
- Cotton: Multiple pickings as bolls mature at different times
- Potato: Harvested mechanically; skins need to cure before storage
        """
    },
    {
        "id": "post_harvest_handling",
        "title": "Post-Harvest Handling and Processing",
        "content": """
Post-harvest handling encompasses all the operations that occur between harvesting and 
consumption or sale of the crop. Proper handling dramatically reduces losses.

Cleaning and Sorting:
- Removal of foreign material: Dirt, stones, weed seeds, straw fragments
- Done using sieves, air screens, and gravity separators
- Reduces risk of contamination and improves market quality
- Sorting by size and quality improves market value

Drying:
- Most grains must be dried to safe moisture levels before storage
  * Cereal grains: 12-14% moisture content
  * Legumes/pulses: 9-12% moisture content
  * Oil seeds: 8-10% moisture content
- Drying methods:
  * Sun drying: Low cost, but dependent on weather and slow
  * Mechanical dryers: Faster and more reliable; use hot air at controlled temperatures
  * Grain should not be heated above 40-45°C to avoid quality damage

Cleaning Equipment:
- Pre-cleaners: Remove large debris quickly before drying
- Fine cleaners: Remove small impurities after drying
- Destoners: Remove stones of similar size to grain

Milling and Processing:
- Rice: Paddy husking, whitening, polishing
- Wheat: Roller milling into flour of different grades
- Maize: Wet milling (starch, oil extraction) or dry milling (grits, flour)
- Cotton: Ginning separates lint from seed

Grading and Standardization:
- Crops are graded based on quality parameters (moisture, foreign matter, pest damage, color)
- Standardized grading allows transparent marketing and fair pricing
- Graded produce commands higher prices in domestic and export markets

Cold Chain for Perishables:
- Fruits and vegetables require temperature-controlled handling post-harvest
- Pre-cooling removes field heat immediately after harvest
- Refrigerated transport maintains quality during transit
        """
    },
    {
        "id": "storage_practices",
        "title": "Storage Practices for Crops",
        "content": """
Proper storage is essential to preserve crop quality and quantity from harvest until 
sale or consumption. Poor storage can destroy an entire season's work.

Importance of Proper Storage:
- Prevents insect and rodent damage
- Controls fungal and microbial growth
- Maintains nutritional quality and market value
- Enables farmers to sell at better prices after peak harvest season

Key Principles of Grain Storage:
1. Dry grain to safe moisture content before storage
2. Clean grain thoroughly to remove debris and dust
3. Store in clean, pest-proof structures
4. Monitor regularly for temperature, moisture, and pest activity

Types of Storage Structures:
1. Traditional/Informal Storage:
   - Clay pots, metal bins, woven baskets, underground pits
   - Low cost but often not pest-proof or airtight
   - Suitable for small quantities and short-term storage

2. Improved Metal Silos:
   - Galvanized steel bins are airtight and pest-proof
   - Capacity: 100 kg to several tons
   - Cost-effective for smallholder farmers
   - Very effective against storage insects through hermetic sealing

3. Hermetic Storage (Sealed Storage):
   - Triple-layer plastic bags (e.g., PICS bags), SuperGrain bags
   - Insects deplete oxygen inside and die — no chemical pesticides needed
   - Excellent for grain legumes and cereals
   - Low cost and increasingly accessible to small farmers

4. Warehouse / Flat Storage:
   - Large quantities stored in bags on pallets in covered warehouses
   - Pallets keep bags off the floor (prevents moisture absorption)
   - Fumigation with phosphine tablets controls insects
   - Proper stacking allows air circulation

5. Silo Bags:
   - Large tubular plastic bags filled with grain using pneumatic machines
   - Hermetic principle — effective for large volumes
   - Used extensively in South America for maize and soybean

6. Cold Storage (for perishables):
   - Fruits and vegetables stored at 0-15°C depending on crop sensitivity
   - Controlled atmosphere storage adjusts O₂ and CO₂ levels to slow ripening
   - Very effective for apples, pears, and other fruits for extended seasons

Pest Management in Storage:
- Insect pests: Weevils, grain borers, moths are major grain storage pests
- Prevention: Clean structures, use insect-resistant varieties, airtight storage
- Chemical control: Fumigants (phosphine, methyl bromide) for bulk grain
- Non-chemical: Hermetic storage, diatomaceous earth, chilling

Monitoring Stored Grain:
- Check temperature and moisture regularly (every 2 weeks)
- Look for signs of insect activity, caking, or hot spots
- Use grain probes to sample and check grain condition from different depths
- Act quickly at first signs of problems — grain quality can deteriorate rapidly

Storage Duration Guidelines:
- Maize: 6-12 months at 13.5% moisture
- Wheat: 1-3 years at 13% moisture in good conditions
- Rice (paddy): 6-12 months at 13-14% moisture
- Legumes: 6-12 months at 11% moisture
- Cassava: Very short shelf life as fresh; must be processed within 24-48 hours
        """
    },
    {
        "id": "rice_crop_process",
        "title": "Rice Crop Lifecycle and Process",
        "content": """
Rice (Oryza sativa) is the world's most important food crop, feeding more than half the global population.

Rice Growth Stages:
1. Germination and Seedling (0-30 days):
   - Seeds germinated in nursery beds or direct-seeded
   - Seedlings transplanted at 25-30 days for transplanted rice systems
   - Requires standing water in flooded systems

2. Tillering Stage (15-45 days after transplanting):
   - Main stem produces multiple tillers (side shoots)
   - Maximum tiller number reached at end of this stage
   - Productive tillers will bear panicles

3. Stem Elongation and Panicle Initiation (45-60 days):
   - Internodes elongate, plant height increases rapidly
   - Panicle (flower head) develops inside the stem
   - Critical water requirement stage

4. Booting Stage:
   - Panicle swells inside the flag leaf sheath
   - Visible swelling of the leaf sheath

5. Heading / Flowering (60-80 days):
   - Panicle emerges from flag leaf sheath
   - Flowering occurs over 5-7 days per panicle
   - Cool temperatures and light breezes favor good pollination

6. Grain Filling and Ripening (80-110 days):
   - Grain fills over 25-35 days
   - Straw color changes from green to yellow as grain matures

7. Maturity and Harvest:
   - Grain harvested at 20-25% moisture
   - Dried to 14% moisture for storage

Rice Water Management:
- Continuous flooding: Maintains anaerobic soil conditions, controls weeds, regulates temperature
- Alternate Wetting and Drying (AWD): Intermittent flooding reduces water use by 30%
- Mid-season drainage: Promotes root depth and controls excessive tillering
        """
    },
    {
        "id": "wheat_crop_process",
        "title": "Wheat Crop Lifecycle and Process",
        "content": """
Wheat (Triticum aestivum) is a major staple crop grown worldwide in temperate climates.

Wheat Growth Stages (Zadoks Scale):
0. Germination: Seed absorbs water, radicle emerges in 3-5 days at optimal temperature
1. Seedling Stage: Coleoptile emerges, first leaf unfolds
2. Tillering (30-60 days): Main stem and side tillers develop; crown roots form
3. Stem Extension/Jointing (60-90 days): Internodes elongate; nodes become palpable
4. Booting (90-100 days): Flag leaf fully emerged; head swelling inside
5. Heading/Earing: Spike (ear) fully emerged from flag leaf sheath
6. Anthesis (Flowering): Pollination occurs; very sensitive to heat and drought
7. Grain Filling (milk to dough stage): Starch and protein accumulate in grains
8. Ripening: Grain hardens; plant senesces; harvested at golden-yellow color

Key Requirements for Wheat:
- Cool growing season (15-20°C ideal for vegetative growth)
- Vernalization: Many varieties require a cold period to trigger flowering
- Well-drained loam to clay-loam soils
- pH 6.0-7.5

Wheat Sowing and Harvest:
- Sown in autumn (winter wheat) or spring (spring wheat)
- Row spacing: 15-20 cm; seeding depth: 3-5 cm
- Harvested by combine harvester when grain reaches 18-25% moisture
- Post-harvest: Dried to 13.5% for safe storage
        """
    },
    {
        "id": "maize_corn_process",
        "title": "Maize (Corn) Crop Lifecycle and Process",
        "content": """
Maize (Zea mays) is one of the world's most versatile and widely grown crops, used for food, 
feed, and industrial purposes.

Maize Growth Stages:
Vegetative Stages (V stages):
- VE: Emergence — seedling visible above soil surface (5-10 days after planting)
- V1-V5: Early vegetative — rapid leaf development, root system expanding
- V6-V10: Rapid growth — plant height increases quickly, stalk diameter increases
- V10-V18: Pre-tasseling — plant approaches full height, ear shoot developing

Reproductive Stages (R stages):
- R1: Silking — silks emerge from ear; pollination window opens
- R2: Blister — kernels are white blisters, 85% water content
- R3: Milk — kernels are white/yellow, milky liquid (50% moisture)
- R4: Dough — starchy dough consistency (45% moisture)
- R5: Dent — top of kernel dents as starch hardens; physiological maturity imminent
- R6: Physiological Maturity — black layer forms at kernel base; maximum dry matter

Maize Pollination:
- Wind-pollinated; tassel sheds pollen over 5-8 days
- Silks are receptive for 3-5 days after emergence
- Pollination synchrony (pollen shed matches silk emergence) is critical for full ear development
- Heat stress (>35°C) or drought during silking drastically reduces kernel set

Maize Irrigation:
- Most critical from 2 weeks before silking to 2 weeks after
- Water stress during grain fill reduces final kernel weight significantly

Harvest:
- Dry grain harvested at 18-25% moisture; dried to 13.5% for storage
- Fresh/sweet corn harvested at R3 (milk stage) within 18-20 days of silk emergence
        """
    },
    {
        "id": "sustainable_farming_practices",
        "title": "Sustainable Farming and Crop Rotation",
        "content": """
Sustainable farming practices maintain productivity while conserving natural resources for 
future generations. These practices are increasingly important for long-term agricultural viability.

Crop Rotation:
- Growing different crops in the same field in successive seasons
- Breaks pest and disease cycles specific to one crop
- Improves soil structure — deep-rooted crops follow shallow-rooted ones
- Nitrogen fixation: Legumes (beans, peas, soybean) fix atmospheric nitrogen, benefiting the next crop
- Common rotations:
  * Rice-Wheat-Legume
  * Maize-Soybean
  * Cereal-Legume-Oilseed
  * Three-year rotation with fallow: Maize-Wheat-Fallow

Cover Crops:
- Crops grown primarily to protect and improve the soil between main crop seasons
- Suppress weeds, reduce erosion, add organic matter
- Examples: Clover, vetch, mustard, oats, sorghum-sudan
- Terminated before planting the main crop (chemically or mechanically)

Intercropping:
- Growing two or more crops simultaneously in the same field
- Resource use efficiency improves — light, water, and nutrients used more completely
- Reduces risk — if one crop fails, another may still produce
- Examples: Maize + beans, sorghum + cowpea, cassava + groundnut

Conservation Agriculture Principles:
1. Minimal soil disturbance (zero or minimum tillage)
2. Permanent soil cover (crop residues, cover crops)
3. Crop diversification through rotation and intercropping

Integrated Pest Management (IPM):
- Uses multiple strategies to control pests while minimizing environmental impact
- Biological control: Natural enemies (predators, parasitoids, pathogens)
- Cultural control: Crop rotation, resistant varieties, timing of planting
- Mechanical control: Traps, physical barriers
- Chemical control: Used only when other methods are insufficient

Soil Health Indicators:
- Earthworm populations (sign of healthy, active soil)
- Organic matter content (>3% is good)
- Soil aggregate stability
- Microbial biomass and activity
        """
    },
    {
        "id": "vegetable_crop_process",
        "title": "Vegetable Crop Production Processes",
        "content": """
Vegetable farming involves growing short-duration crops with high input requirements and 
high market value. The processes differ from field crops in several important ways.

Types of Vegetable Production:
1. Open Field Production: Large-scale, lower input cost, more exposure to weather
2. Protected Cultivation: Greenhouse, polytunnel, or shade net — controls environment
3. Kitchen/Home Gardens: Small-scale, mixed crops, primarily for household use

Nursery Management:
- Most vegetables (tomato, chili, brinjal, cabbage) are raised in nurseries first
- Nursery beds or trays with sterilized growing media
- Seedlings grown for 3-6 weeks before transplanting
- Hardening off: Gradual exposure to outdoor conditions before transplanting

Transplanting:
- Seedlings transplanted in evening or cloudy days to reduce transplanting shock
- Water immediately after transplanting
- Spacing depends on crop: tomato 60-90 cm, cabbage 45-60 cm, brinjal 60-75 cm

Staking and Training:
- Climbing/vining vegetables (tomato, cucumber, beans) need support structures
- Bamboo stakes, wire trellis, or overhead strings
- Pruning and training improves air circulation and fruit quality

Harvest Frequency:
- Unlike field crops, many vegetables are harvested multiple times per season
- Tomatoes, cucumbers, and beans produce continuous harvests over weeks to months
- Harvest at correct maturity stage for best quality and market acceptance
- Cool morning harvests preserve freshness

Post-Harvest Handling for Vegetables:
- Quick cooling after harvest is essential — field heat accelerates deterioration
- Cleaning and sorting removes damaged or diseased produce
- Packaging protects from physical damage during transport
- Cold chain management for extended shelf life
        """
    }
]

def get_all_documents():
    """Return all agricultural documents."""
    return AGRICULTURAL_DOCUMENTS

def get_document_texts():
    """Return list of (id, title, content) tuples."""
    return [(doc["id"], doc["title"], doc["content"]) for doc in AGRICULTURAL_DOCUMENTS]
