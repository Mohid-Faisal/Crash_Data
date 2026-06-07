# Chapter 8

# Environment, SDGs, and Business Plan

The present chapter was structured to satisfy the compliance requirements of the Mechatronics and Control Engineering Final Year Project programme at the University of Engineering and Technology, Lahore, addressing environmental stewardship obligations, United Nations Sustainable Development Goal alignment, project management documentation, and a comprehensive commercialization business plan for the BTAI Hybrid Bio-mimetic Dummy platform and its associated crash telemetry analytics ecosystem. The chapter was organized across four major sections—environmental impact assessment, SDG mapping, project planning, and business plan—with the business plan subsection allocated the dominant page weight consistent with the reference thesis architecture, reflecting the programme's emphasis on translating engineering innovation into commercially viable and socially accountable enterprise structures.

## 8.1 Environmental Impact

The environmental impact of the BTAI Hybrid Bio-mimetic Dummy platform was evaluated across material selection, energy consumption, and end-of-life disposal dimensions, recognizing that laboratory research hardware carries ecological footprints distinct from—but not negligible relative to—mass-produced consumer products, and that responsible engineering practice requires explicit lifecycle accounting even for low-volume research platforms.

### Material Selection

The material palette employed in the BTAI platform was analyzed against life-cycle environmental impact criteria including embodied energy, non-renewable resource depletion, volatile organic compound emissions during fabrication, and biodegradability at end-of-life.

- **Platinum-catalyzed silicone elastomers:** The Shore A 00-30 and Shore A 5 to 10 silicone formulations employed for the cardiac shell, muscle layer, and skin overwrap were evaluated as possessing high embodied energy relative to mass (approximately 45 to 55 MJ per kg of cured product) due to silicon extraction and platinum catalyst requirements; however, the multi-cycle reusability of silicone castings across ten to fifteen impact test campaigns before tear-initiated replacement was assessed as amortizing embodied energy over substantially more functional test cycles than single-use PMHS specimens or frequently recalibrated polyurethane ATD flesh pads, yielding favourable functional-unit environmental performance when normalized per impact test conducted.
- **Polyurethane foam lung blocks:** The 28 kg/m³ density polyurethane foam inserts were evaluated as derived from petrochemical feedstocks with moderate embodied carbon (approximately 3.5 kg CO2 equivalent per kg of foam); foam blocks were designed for replacement after five to eight test campaigns due to permanent compression set accumulation, generating approximately 0.4 kg of foam waste per replacement cycle—substantially lower mass than the composite flesh and rib assemblies replaced during equivalent Hybrid III maintenance intervals.
- **ABS mould tooling and aluminium structural components:** The MRI-derived cardiac negative mould assembly fabricated from acrylonitrile butadiene styrene (ABS) was evaluated as a durable tooling asset with a projected service life exceeding 200 casting cycles before dimensional drift, minimizing per-casting tooling waste; aluminium extrusion drop-tower framing and backing plate components were selected for infinite recyclability through standard municipal aluminium recycling streams without downcycling quality loss.
- **Water-filled latex balloon fluid analogues:** Distilled water fill media was evaluated as possessing negligible environmental impact at use and disposal; latex balloon membranes were evaluated as biodegradable under aerobic landfill conditions within 24 to 36 months, though latex protein allergen exposure during fabrication was managed through nitrile glove protocols in the laboratory workflow.
- **Electronic telemetry components:** The ADXL375 accelerometer module and ESP32-WROOM-32 microcontroller were evaluated against Restriction of Hazardous Substances (RoHS) compliance specifications, confirming absence of lead, mercury, cadmium, and hexavalent chromium above regulatory thresholds in the selected commercial breakout modules.

### Energy Efficiency

The energy consumption profile of the BTAI telemetry acquisition chain was evaluated relative to industrial-grade crash data acquisition systems deployed in homologation laboratories, quantifying the operational energy advantage of commodity embedded microcontroller logging architecture.

- **ESP32 acquisition power budget:** The ESP32-WROOM-32 module operating in dual-core active mode with SPI polling at 3,200 Hz, microSD write operations, and Wi-Fi radio disabled was measured at approximately 180 to 240 mA at 3.3 V (0.59 to 0.79 W continuous draw) during LOGGING state operation; a typical 2,000 mAh lithium-polymer battery pack was assessed as supporting approximately 8 to 10 hours of continuous logging without mains power connection, enabling field-impact testing at locations without sled facility electrical infrastructure.
- **Industrial DAQ comparison:** Commercial crash test data acquisition systems (e.g., DTS TARSUS, Kistler KiDAQ) were documented at 15 to 45 W continuous power draw excluding sensor excitation, requiring mains power and conditioned laboratory electrical environments; the BTAI ESP32 chain therefore consumed approximately 95 percent less operational power per instrumented channel than homologation-grade alternatives.
- **Dashboard compute energy:** The Next.js analytics dashboard executed on a standard laptop computer (45 to 65 W during active processing) consumed energy only during post-test analysis sessions rather than during acquisition, decoupling compute energy from test cell power requirements; Web Worker offloading was assessed as preventing redundant main-thread computation cycles that would increase effective energy per analysis session.
- **Drop-tower mechanical energy:** The guided drop-tower impact test configuration converted gravitational potential energy (m·g·h, maximum 558 J at 800 mm drop height with 14.2 kg carriage-anvil mass) into impact kinetic energy per test event; this energy was not recoverable and was dissipated through dummy viscoelastic deformation and test cell vibration, representing the dominant energy consumption mode of the overall test workflow and a fundamental physical constraint shared identically with all dynamic impact testing methodologies regardless of instrumentation cost.

### End-of-Life Disposal

Ecological disposal and recycling protocols were specified for polymer castings and electronic telemetry hardware at end-of-service-life, establishing responsible decommissioning procedures for university laboratories and commercial contract testing facilities adopting the BTAI platform.

- **Silicone organ analogue disposal:** End-of-life silicone heart shells, muscle layers, and skin overwraps were classified as non-hazardous solid waste under Pakistan Environmental Protection Agency solid waste management guidelines; cured platinum silicone was recommended for mechanical shredding and landfill disposal, or alternatively for energy recovery through municipal waste-to-energy incineration facilities where available, as silicone combustion produces amorphous silica ash without toxic gas emission at temperatures above 600 degrees Celsius.
- **Polyurethane foam disposal:** Spent foam lung blocks were classified as non-recyclable thermoset waste recommended for landfill disposal; foam volume was minimized through compacting prior to disposal, with estimated annual waste mass of 1.2 to 2.0 kg per laboratory conducting 20 to 30 impact tests per year.
- **ABS mould tooling disposal:** End-of-life ABS mould assemblies were recommended for mechanical granulation and incorporation as filler material in recycled plastic composite products, or for energy recovery incineration; aluminium alignment pins were recommended for separation and dedicated aluminium recycling prior to ABS disposal.
- **Electronic waste protocol:** ADXL375 and ESP32 modules at end-of-service-life were classified as electronic waste (e-waste) under the Pakistan Environmental Protection Act 1997 and recommended for disposal through HEC-affiliated university e-waste collection programmes or certified e-waste recyclers in Lahore, with microSD storage media sanitized through cryptographic wipe prior to physical destruction to protect test data confidentiality.
- **Design for disassembly:** The modular cardiac analogue, foam lung block, and superficial overwrap architecture documented in Section 7.5 was evaluated as facilitating component-level disposal sorting at end-of-life, avoiding the mixed-material landfill burden associated with monolithic ATD assemblies whose steel rib, vinyl skin, and polyurethane flesh components cannot be economically separated for material-specific recycling.

## 8.2 UN SDG Mapping

The alignment of the BTAI Hybrid Bio-mimetic Dummy project with the United Nations Sustainable Development Goals was analyzed through a structured mapping exercise connecting project activities to specific SDG targets and indicators, consolidated in Table 6. The mapping was intended to demonstrate that indigenous biomechanical instrumentation research contributes measurably to internationally recognized sustainable development objectives beyond its immediate academic deliverables.

**Table 6: United Nations Sustainable Development Goals (SDG) Matrix**

| UN SDG | Target Indicator | Project Alignment and Compliance Mechanism |
|--------|------------------|-------------------------------------------|
| SDG 3: Good Health and Well-being | Target 3.6: By 2020, halve the number of global deaths and injuries from road traffic accidents (extended under SDG 3.6.1: death rate per 100,000 population by road user type) | The BTAI platform enables low-cost, localized research into aortic rupture and thoracic soft-tissue trauma prevention through cardiac-compartment accelerometry and Kroell viscous criterion validation (VC_max less than or equal to 1.0 m/s), providing regional vehicle manufacturers with pre-deployment design screening tools that intercept injury pathways before fleet deployment; primary-impact-window chest deflection validation within the 35.0 mm to 45.0 mm biofidelity band ensures restraint system evaluations produce thoracic compression magnitudes correlated with reduced AIS 3+ injury probability in PMHS calibration literature. |
| SDG 9: Industry, Innovation, and Infrastructure | Target 9.5: Enhance scientific research, upgrade technological capabilities of industrial sectors; Indicator 9.5.1: Research and development expenditure as proportion of GDP | The project fosters domestic safety engineering innovation by establishing indigenous fabrication, 3,200 Hz ESP32-ADXL375 telemetry, and open-architecture Next.js/Python analytics capabilities within UET Lahore BTAI Research Laboratory, reducing import dependency on Hybrid III ATD hardware (estimated Rs. 18,000,000 to Rs. 35,000,000 per unit) and creating transferable high-rate embedded instrumentation expertise applicable across regional industrial automation and defence sectors; the open-source analytics pipeline contributes to reproducible research infrastructure aligned with HEC knowledge economy objectives. |
| SDG 12: Responsible Consumption and Production | Target 12.5: Substantially reduce waste generation through prevention, reduction, recycling, and reuse; Target 12.2: Sustainable management and efficient use of natural resources | The modular polymer component architecture—replaceable silicone heart modules, drop-in foam lung blocks, and circumferential overwrap parting line design—enables component-level repair and replacement rather than whole-platform disposal after localized damage, reducing laboratory hardware waste relative to monolithic ATD assemblies; silicone organ analogues were validated for ten to fifteen test campaign reuse cycles, and water-filled balloon fill media was specified as distilled water with biodegradable latex membranes, minimizing persistent synthetic waste generation per functional impact test conducted. |
| SDG 4: Quality Education | Target 4.3: Equal access to affordable technical and vocational education; Target 4.4: Substantially increase the number of youth with relevant skills for employment | The project provides hands-on training in embedded systems, biomechanical instrumentation, digital signal processing, and full-stack analytics deployment within an affordable university laboratory budget (estimated Rs. 450,000 to Rs. 750,000 total platform cost), democratizing access to crash telemetry education previously restricted to institutions capable of importing certification-grade ATD fleets; curriculum integration across six MCT courses (Table 5) ensures structured skill transfer to undergraduate engineers. |
| SDG 8: Decent Work and Economic Growth | Target 8.2: Achieve higher levels of economic productivity through diversification, technological upgrading, and innovation | Commercialization of the BTAI platform through the business entity proposed in Section 8.4 was projected to create specialized employment positions—including impact telemetry technicians, signal processing specialists, and biomaterial casting engineers—while enabling regional automotive component manufacturers to accelerate research and development cycles without foreign laboratory dependency, contributing to productivity growth in the domestic automotive value chain. |
| SDG 17: Partnerships for the Goals | Target 17.16: Enhance the global partnership for sustainable development, complemented by multi-stakeholder partnerships | The analytics pipeline's alignment with FMVSS 208, FMVSS 214, and SAE J211 data processing intents ensures that research outputs remain legible to the international safety engineering community, enabling future partnerships with ASEAN NCAP-affiliated research institutions, GHMC computational human body model validation programmes, and South Asian road safety research consortia without requiring proprietary data format conversion. |

The SDG mapping analysis confirmed that the BTAI platform's primary contribution to sustainable development was concentrated at the intersection of SDG 3 road traffic injury reduction and SDG 9 indigenous innovation capability, with secondary contributions to SDG 12 responsible laboratory consumption through modular repairability design. The compliance mechanisms documented in Table 6 were assessed as auditable through quantifiable project outputs—VC_max threshold satisfaction, D_max biofidelity band conformance, capital expenditure reduction percentages, and curriculum integration coverage—rather than through aspirational policy statements alone.

## 8.3 Project Planning and Gantt Chart

### Project Plan

The phased engineering workflow governing the BTAI Hybrid Bio-mimetic Dummy Final Year Project was structured to enforce sequential dependency between material identification, morphological fabrication, instrumentation commissioning, and final impact validation phases, ensuring that structural validation parameters were locked prior to execution of definitive impact tests whose results would constitute the primary experimental evidence of Chapter 4.

- **Phase 1 — Requirements and literature baseline (Weeks 1 to 4):** Injury metric threshold identification (HIC-15 less than or equal to 700, VC_max less than or equal to 1.0 m/s, D_max band 35.0 mm to 45.0 mm), ATD architectural gap analysis, and telemetry hardware specification finalization (ADXL375, ESP32, 3,200 Hz) were completed before any physical fabrication commenced, establishing immutable validation criteria against which all subsequent experimental results would be judged.
- **Phase 2 — CAD and mould tooling (Weeks 5 to 10):** MRI DICOM segmentation, STL mesh export, SolidWorks mould assembly design, and ABS mould 3D printing were completed and validated through test casting of a prototype heart shell before sensor pocket integration, locking the cardiac geometry that would define accelerometer mount location and internal fluid volume for all subsequent castings.
- **Phase 3 — Material identification and bio-mimetic assembly (Weeks 11 to 16):** Silicone durometer selection, foam density characterization, water-filled balloon fill mass calibration, and superficial overwrap layer bonding were executed as controlled material identification experiments with quasi-static compression trials, locking foam density (28 kg/m³), silicone formulation (Shore A 00-30), and balloon fill mass (40 to 60 g per balloon) before integration into the complete thoracic assembly.
- **Phase 4 — Instrumentation and firmware (Weeks 14 to 18, parallel with Phase 3):** ESP32 SPI firmware development, 3,200 Hz logging validation against oscilloscope timing reference, CSV export format standardization, and axis orientation matrix verification (Z-axis approximately 1 g at rest) were completed and locked before any impact test data was accepted as valid experimental evidence.
- **Phase 5 — Signal processing pipeline (Weeks 17 to 20):** processData.ts and CrashVisuals.py implementation, 32 Hz Butterworth filter coefficient validation, double-integration deflection reconstruction audit against known displacement inputs, and cross-pipeline metric parity verification were completed before primary impact test analysis commenced.
- **Phase 6 — Structural validation impact tests (Weeks 21 to 24):** Guided drop-tower impact tests at incrementally increasing drop heights (200 mm, 400 mm, 600 mm, 800 mm) were executed only after Phases 1 through 5 were complete, ensuring that observed D_max and VC_max values were interpreted against a fully validated analytics pipeline rather than provisional processing scripts subject to post-hoc modification.
- **Phase 7 — Dashboard deployment and documentation (Weeks 23 to 28):** Next.js dashboard development, Compare Tests mode implementation, auto-synchronization polling at 4.5-second intervals, and thesis documentation were executed concurrently with final impact test analysis, with dashboard metric outputs required to match Python pipeline values as a final system integration acceptance criterion.

The rationale for locking material and structural validation parameters before final impact tests was that post-hoc adjustment of foam density, silicone durometer, or filter cutoff frequencies in response to unfavourable D_max or VC_max results would have constituted data-driven overfitting rather than hypothesis-driven engineering validation, undermining the scientific credibility of the biomechanical conclusions reported in Chapter 4.

### Gantt Chart

The temporal milestones of the project and the division of tasks among the three team members—Muhammad Mohid Faisal, Hassan Maqsood, and Muizz—were mapped across a 28-week Final Year Project calendar as described below and summarized in the milestone table following this paragraph.

- **Muhammad Mohid Faisal** was assigned primary responsibility for embedded systems firmware development (MCT-238), ESP32-ADXL375 hardware integration (MCT-335), drop-tower test bench fabrication, and guided impact test execution during Weeks 14 through 24, with parallel involvement in dashboard SensorInfo and StatsGrid component specification during Weeks 23 to 26.
- **Hassan Maqsood** was assigned primary responsibility for MRI DICOM segmentation, SolidWorks mould design and ABS tooling fabrication (MCT-311), silicone casting and water-filled balloon packing (MCT-313), and thoracic cavity retrofitting with foam lung blocks and superficial overwrap during Weeks 5 through 18, with parallel involvement in material identification quasi-static compression trials during Weeks 11 to 14.
- **Muizz** was assigned primary responsibility for digital signal processing pipeline implementation in processData.ts and CrashVisuals.py (MCT-342, MCT-331), injury metric validation against FMVSS thresholds, Next.js dashboard development and Compare Tests mode implementation, and thesis results analysis and documentation during Weeks 17 through 28.

**Project Milestone Schedule**

| Milestone | Target Week | Lead Team Member | Deliverable |
|-----------|-------------|------------------|-------------|
| M1: Validation criteria locked | Week 4 | All | Injury metric threshold specification document |
| M2: MRI mesh and mould tooling complete | Week 10 | Hassan Maqsood | ABS mould assembly and prototype silicone cast |
| M3: Material parameters locked | Week 16 | Hassan Maqsood | Foam density, silicone durometer, balloon fill mass report |
| M4: 3,200 Hz logger validated | Week 18 | Muhammad Mohid Faisal | Verified CrashData.csv export with timing audit |
| M5: Analytics pipeline parity confirmed | Week 20 | Muizz | processData.ts / CrashVisuals.py metric identity report |
| M6: Primary impact test campaign | Week 24 | Muhammad Mohid Faisal | Primary CrashData.csv with D_max and VC_max results |
| M7: Dashboard deployment complete | Week 26 | Muizz | Functional Next.js dashboard at localhost:3000 |
| M8: Thesis documentation complete | Week 28 | All | Complete FYP report submission |

## 8.4 Business Plan

### Executive Summary

BTAI Safety Technologies (proposed trading name) was conceived as a university spin-off enterprise originating from the BTAI Research Laboratory at the University of Engineering and Technology, Lahore, targeting the underserved regional market for affordable, organ-aware crash testing platforms and high-rate biomechanical telemetry analytics services. The market opportunity was defined by the structural exclusion of Pakistani automotive manufacturers, tier-one component suppliers, and academic research institutions from certification-grade Anthropomorphic Test Device infrastructure due to capital expenditure barriers estimated at Rs. 18,000,000 to Rs. 35,000,000 per imported Hybrid III unit, combined with the absence of indigenous sled test facilities and accredited ATD calibration laboratories within the national jurisdiction. BTAI Safety Technologies proposed to commercialize three integrated product lines—the bio-mimetic hybrid dummy surrogate, MRI-derived silicone organ replacement modules, and the licensed Next.js/Python crash telemetry analytics software platform—supported by contract testing, sensor calibration, and specialized training service revenue streams, targeting cumulative three-year revenue of Rs. 24,600,000 against an initial startup investment of Rs. 5,000,000 and projected break-even attainment at seven dummy unit sales within 18 months of commercial launch.

### Business Description and Product Portfolio

BTAI Safety Technologies was proposed to be registered as a private limited company under the Companies Act 2017, with its registered office at the UET Lahore Research and Innovation Centre and its primary manufacturing facility at the BTAI Research Laboratory high-bay fabrication area during the initial startup phase, transitioning to a dedicated 200 square metre light manufacturing unit in the Lahore industrial estate within 24 months of revenue-positive operation.

**Core product offerings:**

- **BTAI Hybrid Bio-mimetic Dummy (Model BTAI-HBD-01):** Complete thoracic impact test platform comprising medical-grade form factor retrofitted with MRI-derived silicone cardiac analogue, water-filled balloon fluid packing, polyurethane foam lung blocks, two-layer silicone superficial overwrap, integrated ADXL375-ESP32 telemetry chain (3,200 Hz, ±200 g), and guided drop-tower test bench hardware; target selling price Rs. 1,250,000 per unit; estimated manufacturing cost Rs. 520,000 per unit at ten-unit annual production volume.
- **BTAI Organ Replacement Module (Model BTAI-ORM-01):** Standalone replaceable silicone heart shell with pre-installed ADXL375 sensor pocket, water-filled balloon packing kit, and calibration documentation; target selling price Rs. 85,000 per module; estimated manufacturing cost Rs. 32,000 per module; projected replacement demand of two modules per dummy per annum.
- **BTAI Crash Telemetry Analytics Platform (Software License):** Annual subscription license for the Next.js dashboard and Python CrashVisuals.py analytics suite, including injury metric computation (HIC-15, HIC-36, CSI, D_max, VC_max), Compare Tests multi-run overlay, PDF/CSV export, and auto-synchronization polling; target annual license fee Rs. 180,000 per seat; estimated marginal delivery cost Rs. 12,000 per seat (cloud hosting and support).

### Services Portfolio

Secondary revenue streams were structured to generate recurring income independent of hardware unit sales cycles and to build long-term client relationships with regional automotive research and development divisions.

- **Custom mechatronic contract testing:** Impact telemetry testing services conducted on client-supplied or BTAI-owned dummy assemblies using the guided drop-tower facility, delivering analyzed CrashData.csv exports, injury metric summary reports, and dashboard PDF exports; target price Rs. 45,000 per test session (including two repeat impacts and full analytics report).
- **Sensor calibration and telemetry audit:** ADXL375 axis alignment verification, ESP32 sampling rate timing audit against reference oscillator, and ±200 g range linearity check using calibrated dead-weight shock table; target price Rs. 25,000 per calibration session; recommended annual recurrence for active laboratory clients.
- **Specialized training programmes:** Three-day certificate courses covering embedded crash telemetry acquisition, SAE J211-aligned signal processing, and injury metric interpretation; target price Rs. 35,000 per participant; projected four courses per annum commencing Year 2.
- **Custom organ analogue fabrication:** Bespoke silicone organ modules derived from client-supplied medical imaging datasets for specialized biomechanical research applications; target price Rs. 120,000 to Rs. 250,000 per custom module depending on geometry complexity.

### Market Analysis

#### Testing Surrogate and Biomechanical Instrumentation Market Trends

**Drivers (H6 level):**

- Escalating domestic automotive production volumes and increasing consumer awareness of vehicle safety performance in Pakistan's growing middle-class market segment.
- Higher Education Commission and Pakistan Science Foundation funding programmes prioritizing indigenous research and development infrastructure and university-industry knowledge transfer.
- Parent company safety homologation requirements imposed on Pakistani automotive assembly joint ventures by international original equipment manufacturer partners seeking ASEAN NCAP alignment.
- Expansion of domestic motorcycle and light commercial vehicle segments lacking accessible biomechanical validation infrastructure for chest impact scenarios.

**Restraints (H6 level):**

- Absence of mandatory domestic crash test homologation regulation creating commercial disincentive for safety investment in price-sensitive market segments.
- Limited awareness among regional manufacturers of organ-local biomechanical testing value relative to established external-deflection-only ATD methodologies.
- Foreign exchange volatility affecting imported component costs for ADXL375 and ESP32 modules, introducing manufacturing cost uncertainty.
- University intellectual property ownership negotiations potentially delaying commercial spin-off registration and technology transfer licensing.

**Opportunities (H6 level):**

- First-mover advantage in the Pakistani market for organ-aware bio-mimetic crash testing platforms with no identified domestic competitor offering equivalent cardiac-compartment accelerometry capability.
- Export potential to Bangladesh, Sri Lanka, and Nepal automotive research institutions facing identical imported ATD capital expenditure barriers.
- Integration of artificial intelligence analysis (Google Gemini API already implemented in dashboard AIAnalysis component) as a premium analytics tier commanding higher software license fees.
- Government innovation loan programmes (SMEDA, Pakistan Engineering Council startup grants) providing non-dilutive funding for university spin-off commercialization.

**Challenges (H6 level):**

- Establishing credibility with automotive original equipment manufacturer research and development divisions accustomed to certification-grade ATD data as the sole acceptable biomechanical evidence format.
- Scaling silicone casting production from artisanal laboratory batch processes to repeatable manufacturing quality control at ten-plus units per annum.
- Retaining specialized engineering talent (biomaterial casting engineers, signal processing specialists) within a startup salary structure competitive with telecommunications and defence sector employers in Lahore.
- Managing product liability exposure for contract testing services without professional indemnity insurance infrastructure established at startup phase.

#### Market Segmentation

| Segment | Description | Estimated Addressable Units (Pakistan) | BTAI Value Proposition |
|---------|-------------|----------------------------------------|--------------------------|
| Academic research market | University engineering departments, HEC-funded research laboratories, NCRA and HCRL-affiliated groups | 35 to 50 institutions | Rs. 1,250,000 dummy versus Rs. 18,000,000+ imported ATD; curriculum-integrated training package |
| Regional automotive parts manufacturers | Seatbelt, airbag, child restraint, and interior trim suppliers | 80 to 120 firms | Contract testing at Rs. 45,000 per session versus Rs. 800,000+ foreign sled rental; organ-local injury data |
| Local regulatory and standards bodies | Pakistan Standards and Quality Control Authority, Ministry of Communications vehicle safety division, insurance industry research groups | 5 to 10 organizations | Open-architecture analytics aligned with FMVSS 208/214; indigenous capability building for future NCAP aspiration |

### Marketing and Operational Plan

**Target audience:** Research and development managers at domestic automotive assembly firms, heads of mechanical engineering departments at HEC-recognized universities within Punjab and Sindh provinces, and quality assurance directors at tier-one seatbelt and restraint system manufacturers.

**Sales tactics:**

- Direct technical demonstration events at UET Lahore BTAI Research Laboratory showcasing live drop-tower impact test, real-time dashboard analytics, and Compare Tests overlay capability.
- Publication of open-access biomechanical validation data (D_max 35.11 mm, VC_max 0.1906 m/s) in Pakistan Journal of Engineering and Applied Sciences and SAE International student paper competitions.
- Participation in Pakistan Automotive Manufacturers Association technical symposiums and Higher Education Commission Industry-Academia Bridge programme matchmaking events.
- Digital marketing through LinkedIn technical content series documenting cardiac-compartment accelerometry findings and LinkedIn InMail outreach to regional automotive research and development directors.

**Administrative structure:**

| Role | Appointee | Responsibility |
|------|-----------|----------------|
| Chief Executive Officer and Technical Director | Muhammad Mohid Faisal | Hardware manufacturing, contract testing operations, client technical liaison |
| Chief Operations Officer and Manufacturing Director | Hassan Maqsood | Silicone casting production, organ module quality control, supply chain management |
| Chief Technology Officer and Software Director | Muizz | Analytics platform development, software licensing, signal processing consultancy |
| Faculty Advisor and Board Member | BTAI Research Laboratory Supervisor, UET Lahore | Technical governance, intellectual property oversight, academic credibility endorsement |

**Operations plan:** Year 1 operations were planned from the BTAI Research Laboratory fabrication bay (zero rental cost under university spin-off agreement); Year 2 transition to dedicated 200 square metre Lahore industrial estate unit at Rs. 120,000 monthly rental; manufacturing throughput target of ten BTAI-HBD-01 units and forty ORM-01 modules per annum by Year 3; inventory policy of four-week raw material stock (silicone, foam, ADXL375 modules) and just-in-time assembly against confirmed purchase orders.

### Financial Data and Investment Projections

#### Projected Financial Statements

**Table 7: Projected Income Statement (Rs. '000)**

| Line Item | Year 1 | Year 2 | Year 3 |
|-----------|--------|--------|--------|
| **Revenue** | | | |
| BTAI-HBD-01 dummy sales (units × price) | 3,750 (3 × 1,250) | 10,000 (8 × 1,250) | 18,750 (15 × 1,250) |
| ORM-01 organ module sales | 170 (2 × 85) | 680 (8 × 85) | 1,700 (20 × 85) |
| Software license subscriptions | 360 (2 × 180) | 900 (5 × 180) | 1,800 (10 × 180) |
| Contract testing services | 450 (10 × 45) | 1,350 (30 × 45) | 2,700 (60 × 45) |
| Training and calibration services | 175 | 525 | 1,050 |
| **Total Revenue** | **4,905** | **13,455** | **26,000** |
| **Cost of Goods Sold** | | | |
| Dummy manufacturing (units × cost) | 1,560 (3 × 520) | 4,160 (8 × 520) | 7,800 (15 × 520) |
| Organ module manufacturing | 64 (2 × 32) | 256 (8 × 32) | 640 (20 × 32) |
| Software delivery cost | 24 (2 × 12) | 60 (5 × 12) | 120 (10 × 12) |
| Contract testing direct costs | 150 | 450 | 900 |
| **Total COGS** | **1,798** | **4,926** | **9,460** |
| **Gross Profit** | **3,107** | **8,529** | **16,540** |
| **Operating Expenses** | | | |
| Salaries (3 founders + 1 technician) | 2,400 | 3,600 | 4,800 |
| Facility rental | 0 | 1,440 | 1,440 |
| Marketing and travel | 300 | 450 | 600 |
| Insurance and legal | 150 | 200 | 250 |
| General and administrative | 200 | 300 | 400 |
| **Total Operating Expenses** | **3,050** | **5,990** | **7,490** |
| **EBITDA** | **57** | **2,539** | **9,050** |
| Depreciation and amortization | 400 | 400 | 400 |
| **Net Profit Before Tax** | **-343** | **2,139** | **8,650** |

**Table 8: Projected Balance Sheet (Rs. '000) — Year End**

| Line Item | Year 1 | Year 2 | Year 3 |
|-----------|--------|--------|--------|
| **Assets** | | | |
| Cash and equivalents | 3,657 | 5,546 | 13,096 |
| Accounts receivable | 490 | 1,346 | 2,600 |
| Inventory (raw materials) | 380 | 520 | 680 |
| Property, plant and equipment (net) | 1,600 | 1,440 | 1,280 |
| **Total Assets** | **6,127** | **8,852** | **17,656** |
| **Liabilities** | | | |
| Accounts payable | 180 | 320 | 480 |
| Short-term loan repayment due | 500 | 500 | 0 |
| **Total Liabilities** | **680** | **820** | **480** |
| **Equity** | | | |
| Share capital (founder investment) | 5,000 | 5,000 | 5,000 |
| Retained earnings | 447 | 3,032 | 12,176 |
| **Total Equity** | **5,447** | **8,032** | **17,176** |
| **Total Liabilities and Equity** | **6,127** | **8,852** | **17,656** |

**Table 9: Projected Cash Flow Statement (Rs. '000)**

| Line Item | Year 1 | Year 2 | Year 3 |
|-----------|--------|--------|--------|
| **Operating Activities** | | | |
| Net profit before tax | -343 | 2,139 | 8,650 |
| Depreciation add-back | 400 | 400 | 400 |
| Working capital change | -670 | -486 | -1,014 |
| **Net Cash from Operations** | **-613** | **2,053** | **8,036** |
| **Investing Activities** | | | |
| Manufacturing equipment purchase | -800 | -240 | -240 |
| Mould tooling capital expenditure | -600 | 0 | -200 |
| **Net Cash from Investing** | **-1,400** | **-240** | **-440** |
| **Financing Activities** | | | |
| Founder equity injection | 5,000 | 0 | 0 |
| SMEDA innovation loan drawdown | 1,000 | 0 | 0 |
| Loan repayment | 0 | -500 | -500 |
| **Net Cash from Financing** | **6,000** | **-500** | **-500** |
| **Net Change in Cash** | **3,987** | **1,313** | **7,096** |
| **Opening Cash Balance** | 0 | 3,987 | 5,300 |
| **Closing Cash Balance** | **3,987** | **5,300** | **12,396** |

#### Break-Even Analysis

The break-even unit volume was calculated by equating total revenue per dummy unit sold to the sum of variable manufacturing cost per unit and the annual fixed overhead allocation per unit at projected Year 2 production volumes.

- **Selling price per BTAI-HBD-01 dummy:** Rs. 1,250,000
- **Variable manufacturing cost per unit (materials, labour, assembly):** Rs. 520,000
- **Contribution margin per unit:** Rs. 730,000 (58.4 percent contribution margin ratio)
- **Annual fixed overhead (Year 2):** Salaries Rs. 3,600,000 + facility rental Rs. 1,440,000 + marketing Rs. 450,000 + insurance and legal Rs. 200,000 + general administrative Rs. 300,000 + depreciation Rs. 400,000 = Rs. 6,390,000
- **Break-even dummy unit volume:** Rs. 6,390,000 divided by Rs. 730,000 equals **8.75 units**, rounded to **9 dummy units per annum**
- **Projected Year 2 dummy sales:** 8 units (approaching break-even); **Projected Year 3 dummy sales:** 15 units (EBITDA Rs. 9,050,000, confirming profitability above break-even threshold)
- **Break-even timeline:** At projected Year 1 sales of 3 dummy units plus ancillary software and service revenue contributing Rs. 1,155,000 gross profit against Rs. 3,050,000 operating expenses, cumulative break-even was projected at **Month 18** (mid-Year 2) when combined dummy, module, and service revenue streams exceed total fixed and variable cost structure.

#### Sources and Uses of Funds

The initial startup capital requirement of Rs. 5,000,000 was structured as a combination of founder equity investment and government innovation loan funding, with precise deployment across manufacturing, operational, and commercialization categories as specified below.

**Sources of Funds:**

| Source | Amount (Rs.) | Terms |
|--------|-------------|-------|
| Founder equity investment (3 equal shares) | 4,000,000 | Ordinary shares, 33.3 percent each founder |
| SMEDA Small Business Finance Company innovation loan | 1,000,000 | 8 percent per annum, 3-year term, Rs. 500,000 annual repayment Years 2–3 |
| **Total Sources** | **5,000,000** | |

**Uses of Funds:**

| Category | Amount (Rs.) | Specific Deployment |
|----------|-------------|---------------------|
| Manufacturing equipment and mould tooling | 1,400,000 | ABS 3D printer upgrade, silicone degassing vacuum chamber, drop-tower rail system certification, initial mould tooling set for three heart sizes |
| Raw material inventory (6-month stock) | 600,000 | Silicone base and catalyst, polyurethane foam blocks, ADXL375 modules (20 units), ESP32 modules (20 units), latex balloon packing kits |
| Software platform commercialization | 350,000 | Cloud hosting infrastructure (12 months), software license legal documentation, Gemini API integration premium tier |
| Marketing and client acquisition | 450,000 | Demonstration event programme (6 events), technical publication fees, LinkedIn campaign, PAMA symposium booth |
| Operating capital (12-month runway) | 1,800,000 | Founder stipends (Rs. 50,000 per month × 3 × 12 months), technician salary (Rs. 35,000 × 12), utilities and laboratory consumables |
| Legal, registration, and insurance | 250,000 | Private limited company registration, intellectual property assignment from UET Lahore, professional indemnity insurance premium (Year 1) |
| Contingency reserve (10 percent) | 150,000 | Foreign exchange buffer for imported ADXL375 and ESP32 component price volatility |
| **Total Uses** | **5,000,000** | |

The financial projections summarized in Tables 7 through 9 were assessed as conservative relative to the addressable market size estimated at 35 to 50 academic institutions and 80 to 120 automotive component manufacturers within Pakistan, representing a combined dummy unit addressable market of 115 to 170 units over a five-year penetration horizon at one percent to three percent market share. The break-even threshold of nine dummy units per annum was assessed as achievable within 18 months of commercial launch given the documented capital expenditure advantage of 95 to 98 percent relative to imported Hybrid III ATD ownership and the absence of identified domestic competitors offering organ-aware cardiac-compartment accelerometry capability at any price point within the regional market.
