"""Custom Israeli technologies (1947-2000+) for Israel1948.TTRX and localization."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

from schema_inspector import format_csv_row, load_vanilla_ttrx


@dataclass(frozen=True)
class CustomTech:
    tech_id: int
    category: int          # 1=Mil, 2=Air/Aero, 3=Intel/Elec, 4=Ind/Infra, 5=Social/Bio, 6=Gov/Civic
    tech_level: int        # Year - 1900 (e.g. 47 = 1947)
    prereq1: int | None
    prereq2: int | None
    effects: Tuple[Tuple[int, float], ...]
    days: int
    cost: int
    pop_support: float
    world_support: float
    ai_interest: float
    tradeable: int
    regavail: int          # 501 = Israel exclusive
    title: str
    description: str


# All IDs 2600..2684 (strictly above vanilla DEFAULT.TTRX max 2521 and < 32767)
ISRAELI_TECHS: List[CustomTech] = [
    CustomTech(
        2600, 1, 47, 1854, None,
        ((82, 0.08), (15, 0.06)),
        90, 80000000, 0.10, 0.0, 0.25, 0, 501,
        "TAAS Clandestine Munitions Workshops",
        "Underground Haganah workshops concealed beneath kibbutzim and Tel Aviv factories manufacture Sten submachine guns, mortar bombs, and armored truck plates despite the British Mandate arms embargo.",
    ),
    CustomTech(
        2601, 1, 47, 1854, None,
        ((8, 0.05), (157, 0.08)),
        75, 65000000, 0.15, 0.0, 0.25, 0, 501,
        "Plan Dalet Defense Doctrine",
        "Haganah operational doctrine organizing regional Hish, Him, and Palmach mobile columns to secure mixed towns, convoy corridors, and border settlements upon British withdrawal.",
    ),
    CustomTech(
        2602, 6, 48, 2601, None,
        ((8, 0.06), (164, 0.08)),
        80, 90000000, 0.12, 0.05, 0.25, 0, 501,
        "Mahal & Gahal Overseas Recruitment",
        "Integrating thousands of World War II Jewish veterans from North America, Britain, and Europe alongside Holocaust survivors to supply pilots, armor crews, and staff officers.",
    ),
    CustomTech(
        2603, 6, 48, 2600, 2601,
        ((8, 0.08), (160, 0.15)),
        90, 110000000, 0.20, 0.05, 0.30, 0, 501,
        "IDF Unified Command Ordinance",
        "Dissolution of separate underground militias into the unified Israel Defense Forces (Tzahal) with standardized conscription, general staff planning, and reserve mobilization.",
    ),
    CustomTech(
        2604, 6, 50, 2603, None,
        ((17, 0.12), (107, 0.08)),
        110, 180000000, 0.25, 0.05, 0.25, 0, 501,
        "Law of Return & Ma'abarot Absorption",
        "National legislation guaranteeing citizenship to every immigrant Jew worldwide, paired with rapid absorption camps and development towns to expand labor and manpower.",
    ),
    CustomTech(
        2605, 1, 52, 2600, 1194,
        ((140, 0.12), (148, 0.15)),
        120, 240000000, 0.05, 0.0, 0.22, 1, 501,
        "IMI Uzi Small Arms Production",
        "Uziel Gal's compact open-bolt submachine gun enters mass production at Israel Military Industries, giving paratroopers and mechanized infantry superior close-combat firepower.",
    ),
    CustomTech(
        2606, 6, 53, 2601, 2604,
        ((72, 0.08), (127, 0.12)),
        120, 220000000, 0.12, 0.0, 0.20, 0, 501,
        "Nahal Frontier Settlements",
        "Combined military-agricultural Nahal brigades establish fortified border kibbutzim along the Negev, Arava, and Galilee lines.",
    ),
    CustomTech(
        2607, 4, 56, 2604, 1013,
        ((72, 0.18), (84, 0.15)),
        160, 450000000, 0.22, 0.05, 0.25, 1, 501,
        "National Water Carrier Engineering",
        "Large-scale aqueducts, pumping stations, and pipelines channeling Sea of Galilee water southward to turn the northern Negev desert into productive farmland.",
    ),
    CustomTech(
        2608, 4, 58, 42, 43,
        ((5, 0.08), (40, 0.12)),
        260, 1400000000, 0.05, -0.05, 0.28, 0, 501,
        "Negev Nuclear Research Center",
        "Franco-Israeli scientific cooperation constructs the Dimona heavy-water reactor complex, building strategic energy and advanced nuclear physics capabilities.",
    ),
    CustomTech(
        2609, 1, 61, 1531, 1748,
        ((141, 0.18), (154, 0.10)),
        150, 520000000, 0.05, 0.0, 0.26, 1, 501,
        "IMI High-Velocity Tank Up-Gunning",
        "Israeli ordnance engineers retrofit aging Shermans and Centurions with French 105mm CN-105 and L7 rifled guns, extending armored combat life by decades.",
    ),
    CustomTech(
        2610, 4, 62, 2607, None,
        ((72, 0.22), (84, 0.20)),
        150, 480000000, 0.25, 0.10, 0.24, 1, 501,
        "Netafim Drip Irrigation Systems",
        "Precision micro-irrigation invented by Simcha Blass cuts agricultural water use while multiplying crop yields across arid Mediterranean and desert soils.",
    ),
    CustomTech(
        2611, 2, 65, 1626, 1111,
        ((143, 0.18), (146, 0.20)),
        180, 750000000, 0.05, 0.0, 0.26, 1, 501,
        "Rafael Shafrir & Gabriel Guidance",
        "Indigenous air-to-air infrared seekers and sea-skimming anti-ship missile guidance developed by Rafael for Mirage fighters and Sa'ar missile boats.",
    ),
    CustomTech(
        2612, 1, 67, 2608, 179,
        ((202, 1.0), (123, 0.10)),
        240, 1800000000, 0.0, -0.08, 0.22, 0, 501,
        "Ambiguous Strategic Deterrence",
        "Israel establishes an undeclared strategic nuclear deterrent paired with mobile Jericho ballistic delivery capability.",
    ),
    CustomTech(
        2613, 2, 70, 1699, 2609,
        ((15, 0.10), (143, 0.12)),
        200, 950000000, 0.10, 0.0, 0.25, 1, 501,
        "IAI Domestic Fighter Manufacturing",
        "Israel Aircraft Industries builds complete supersonic fighter airframes domestically, circumventing foreign arms embargoes via the Nesher and Kfir programs.",
    ),
    CustomTech(
        2614, 1, 74, 1750, 2609,
        ((154, 0.22), (157, 0.15)),
        220, 1200000000, 0.10, 0.0, 0.30, 1, 501,
        "Merkava Crew-First Armor Architecture",
        "Front-mounted powerpack, spaced modular armor, and rear troop/ammo compartment designed around maximum crew survivability on the Golan and Sinai fronts.",
    ),
    CustomTech(
        2615, 3, 76, 1687, 1902,
        ((167, 0.20), (169, 0.25)),
        175, 820000000, 0.05, 0.05, 0.26, 1, 501,
        "Tactical Reconnaissance UAVs",
        "Tadiran Mastiff and IAI Scout pioneer real-time battlefield video reconnaissance drones, revolutionizing SEAD and artillery targeting.",
    ),
    CustomTech(
        2616, 1, 78, 1533, 2614,
        ((154, 0.20), (155, 0.10)),
        180, 900000000, 0.05, 0.0, 0.28, 1, 501,
        "Blazer Explosive Reactive Armor",
        "Bolt-on reactive armor tiles developed by Rafael neutralize shaped-charge HEAT warheads on Magach and Sho't Kal battle tanks.",
    ),
    CustomTech(
        2617, 3, 79, 20, 1058,
        ((5, 0.15), (7, 0.12)),
        200, 1100000000, 0.15, 0.05, 0.30, 0, 501,
        "Talpiot Defense R&D Program",
        "Elite military-academic recruitment pipeline training top physics, mathematics, and computer science minds for IDF electronic warfare and systems engineering.",
    ),
    CustomTech(
        2618, 2, 84, 2613, 2617,
        ((143, 0.20), (160, 0.15)),
        240, 1600000000, 0.08, 0.0, 0.24, 1, 501,
        "IAI Lavi Digital Fly-by-Wire Avionics",
        "Quad-redundant digital flight control, canard delta aerodynamics, and Elbit glass cockpits that later power Israel's F-16I and export avionics upgrades.",
    ),
    CustomTech(
        2619, 4, 86, 2617, 1058,
        ((5, 0.18), (81, 0.15)),
        240, 1750000000, 0.25, 0.10, 0.32, 1, 501,
        "Silicon Wadi High-Tech Ecosystem",
        "Defense electronics, cryptography, and semiconductor R&D spin off into a globally competitive civilian software and microchip export economy.",
    ),
    CustomTech(
        2620, 1, 88, 2611, 2617,
        ((145, 0.25), (151, 0.20)),
        260, 2100000000, 0.12, 0.05, 0.28, 1, 501,
        "Arrow Anti-Tactical Ballistic Missile",
        "High-altitude exo-atmospheric interceptor architecture paired with Green Pine phased-array radar to counter regional Scud and MRBM threats.",
    ),
    CustomTech(
        2621, 1, 105, 2620, 2619,
        ((143, 0.25), (156, 0.20)),
        300, 2600000000, 0.20, 0.05, 0.30, 1, 501,
        "Iron Dome Interceptor Concept",
        "Real-time trajectory calculation and low-cost Tamir interceptors engineered to protect civilian population centers from short-range rocket barrages.",
    ),
    CustomTech(
        2622, 1, 48, 2601, None,
        ((8, 0.10), (157, 0.10)),
        75, 95000000, 0.05, -0.08, 0.25, 0, 501,
        "Revisionist Irgun-Lehi Mobilization Doctrine",
        "Integration of Irgun and Lehi shock formations into an assertive nationalist IDF command emphasizing offensive breakthroughs and urban raiding.",
    ),
    CustomTech(
        2623, 6, 50, 2603, None,
        ((17, 0.10), (82, 0.10)),
        100, 140000000, 0.08, -0.05, 0.22, 0, 501,
        "Mapam-Moscow Strategic Pact",
        "Alternate Cold War alignment anchoring Israel's socialist economy and arms procurement to Soviet and Czechoslovak technical cooperation.",
    ),
    CustomTech(
        2624, 1, 58, 2623, 1531,
        ((141, 0.15), (143, 0.15)),
        150, 480000000, 0.05, 0.0, 0.25, 1, 501,
        "IMI Eastern-Bloc Armored & Avionics Modernization",
        "Israeli ordnance and avionics workshops upgrade Soviet-supplied T-55/T-72 hulls, MiG interceptors, and mobile SAM batteries with indigenous fire-control and electronic warfare suites.",
    ),
    CustomTech(
        2625, 2, 89, 2618, 2619,
        ((143, 0.25), (160, 0.20)),
        260, 2200000000, 0.15, 0.05, 0.28, 1, 501,
        "IAI Lavi Block II Indigenous Aerospace Program",
        "Full-scale domestic aerospace industrialization delivering next-generation Israeli canard-delta fighters with Elta AESA radars and indigenous engines.",
    ),
    # --- v4 Israeli Category 1: Ground, Armor, Combat Engineering, Air Defense & Naval (2626..2635) ---
    CustomTech(
        2626, 1, 56, 2603, 1531,
        ((16, 0.10), (154, 0.12)),
        130, 320000000, 0.05, 0.0, 0.24, 1, 501,
        "IDF Armored Combat Engineering & Breaching",
        "Armored bulldozers, mine-rollers, and assault bridging engineered to breach fortified lines in Sinai, the Golan Heights, and urban sectors.",
    ),
    CustomTech(
        2627, 1, 65, 2611, 1626,
        ((151, 0.18), (125, 0.12)),
        170, 680000000, 0.08, 0.0, 0.26, 1, 501,
        "Layered Medium-Range Air Defense (Hawk & Chaparral)",
        "Integration of MIM-23 Hawk Yahalom, Chaparral Drakon, and later Machbet hybrid gun-missile batteries into a cohesive national air defense grid.",
    ),
    CustomTech(
        2628, 1, 82, 2616, 2617,
        ((141, 0.22), (142, 0.15)),
        210, 1250000000, 0.08, 0.02, 0.28, 1, 501,
        "Rafael Spike NLOS Precision Anti-Armor",
        "Electro-optical non-line-of-sight missiles deployed on disguised Pereh carriers and Maglan commando teams for over-the-horizon armor destruction.",
    ),
    CustomTech(
        2629, 1, 92, 2626, 2617,
        ((127, 0.15), (148, 0.18)),
        220, 1350000000, 0.10, 0.02, 0.26, 0, 501,
        "Yahalom Anti-Tunnel Seismic & Subterranean Warfare",
        "Specialized combat engineering sensors, heavy Puma/Namer CEVs, and underground robotics built by Yahalom to detect and neutralize deep tunnel networks.",
    ),
    CustomTech(
        2630, 1, 107, 2614, 2619,
        ((154, 0.25), (155, 0.20)),
        260, 1950000000, 0.12, 0.05, 0.30, 1, 501,
        "Rafael Trophy Active Protection System (Meil Ruach)",
        "Radar-guided hard-kill active protection system intercepting incoming RPGs and modern tandem ATGMs mid-flight before reaching Merkava or Namer armor.",
    ),
    CustomTech(
        2631, 1, 114, 2620, 2621,
        ((151, 0.25), (146, 0.18)),
        280, 2400000000, 0.18, 0.05, 0.30, 1, 501,
        "David's Sling & Barak-8 Multi-Tier Missile Shield",
        "Hit-to-kill Stunner and Barak-MX interceptors bridging Iron Dome and Arrow to defeat heavy long-range rockets, cruise missiles, and maritime threats.",
    ),
    CustomTech(
        2632, 1, 122, 2630, 2619,
        ((154, 0.22), (160, 0.20)),
        300, 2750000000, 0.12, 0.05, 0.28, 1, 501,
        "Carmel Next-Gen Autonomous AFV & Merkava Barak AI",
        "AI-assisted 360-degree helmet vision, closed-hatch situational awareness, and autonomous armored fighting concepts for future urban and maneuver warfare.",
    ),
    CustomTech(
        2633, 1, 125, 2621, 2631,
        ((116, 0.30), (151, 0.20)),
        320, 3100000000, 0.22, 0.08, 0.32, 1, 501,
        "Iron Beam (Magen Or) High-Energy Laser Defense",
        "100kW-class solid-state directed-energy air defense destroying incoming rockets, mortars, and Shahed-style drone swarms at speed of light for minimal cost.",
    ),
    CustomTech(
        2634, 1, 128, 2620, 2631,
        ((151, 0.30), (145, 0.22)),
        340, 3400000000, 0.16, 0.06, 0.28, 1, 501,
        "Arrow 4 Hypersonic Glide Interceptor",
        "Next-generation endo-atmospheric and near-space interceptor designed to track and defeat maneuvering hypersonic glide vehicles and advanced MRBMs.",
    ),
    CustomTech(
        2635, 1, 54, 2603, 2605,
        ((146, 0.15), (147, 0.15)),
        140, 340000000, 0.08, 0.0, 0.24, 0, 501,
        "Shayetet 13 Maritime Special Warfare & Submarine Doctrine",
        "Israeli Navy commando raids, coastal missile-boat flotillas, and submarine stealth patrols projecting power across the Eastern Mediterranean and Red Sea.",
    ),
    # --- v4 Israeli Category 2: Aerospace, Tankers, Drones, Standoff & Space (2636..2645) ---
    CustomTech(
        2636, 2, 55, 2602, 2603,
        ((166, 0.15), (161, 0.12)),
        140, 360000000, 0.10, 0.02, 0.24, 1, 501,
        "IAF Strategic Airlift & Long-Range Raid Logistics",
        "Evolution from Dakota and Noratlas paratroop transports to C-130H Karnaf low-level airlift enabling continent-spanning rescue and commando missions.",
    ),
    CustomTech(
        2637, 2, 76, 2636, 2613,
        ((152, 0.20), (162, 0.15)),
        190, 920000000, 0.08, 0.02, 0.26, 1, 501,
        "IAF Aerial Refueling & Long-Range Strike Projection",
        "Conversion of Boeing 707 'Re'em' tankers and later KC-46A aircraft allowing F-15 and F-16 strike packages to conduct 2,000+ km strategic raids.",
    ),
    CustomTech(
        2638, 2, 82, 2615, 2617,
        ((143, 0.20), (169, 0.22)),
        200, 1150000000, 0.10, 0.04, 0.28, 1, 501,
        "Operation Mole Cricket 19 SEAD & Electronic Suppression",
        "Coordinated use of E-2C AWACS, Samson decoys, reconnaissance UAVs, and anti-radiation strike fighters to dismantle integrated Soviet SAM networks.",
    ),
    CustomTech(
        2639, 2, 88, 2617, 1778,
        ((206, 1.0), (169, 0.20)),
        250, 1850000000, 0.14, 0.05, 0.28, 0, 501,
        "Shavit Launcher & Ofek Reconnaissance Satellites",
        "Indigenous space launch over the Mediterranean placing high-resolution electro-optical and SAR Ofek spy satellites into retrograde orbit.",
    ),
    CustomTech(
        2640, 2, 91, 2615, 2638,
        ((168, 0.25), (142, 0.20)),
        220, 1450000000, 0.10, 0.02, 0.28, 1, 501,
        "IAI Harpy & Harop Loitering Munitions",
        "Autonomous hunter-killer drones capable of loitering for hours over hostile air defense zones before diving onto active radar emitters or mobile launchers.",
    ),
    CustomTech(
        2641, 2, 106, 2640, 2619,
        ((168, 0.28), (152, 0.18)),
        260, 2000000000, 0.12, 0.04, 0.30, 1, 501,
        "MALE/HALE Strategic Armed UAVs (Heron TP & Hermes 900)",
        "Satellite-linked medium- and high-altitude long-endurance unmanned aircraft delivering persistent strategic intelligence and precision munitions.",
    ),
    CustomTech(
        2642, 2, 118, 2637, 2618,
        ((142, 0.28), (152, 0.22)),
        280, 2350000000, 0.10, 0.02, 0.28, 1, 501,
        "Air-Launched Supersonic Standoff Missiles (Rampage & Air LORA)",
        "Mach-3+ air-launched quasi-ballistic and GPS/INS-hardened cruise munitions allowing IAF fighters to strike hardened bunkers outside dense SAM envelopes.",
    ),
    CustomTech(
        2643, 2, 123, 2641, 2619,
        ((168, 0.30), (160, 0.22)),
        290, 2500000000, 0.14, 0.05, 0.30, 1, 501,
        "Autonomous Micro-Drone Swarms & Counter-UAS AI",
        "Mesh-networked Skylark and Hero tactical drone swarms paired with AI target recognition to clear urban blocks and intercept hostile one-way UAVs.",
    ),
    CustomTech(
        2644, 2, 128, 2641, 2642,
        ((143, 0.28), (168, 0.25)),
        330, 3200000000, 0.12, 0.04, 0.28, 1, 501,
        "Sixth-Gen Loyal Wingman & Stealth Combat UCAV",
        "Autonomous low-observable unmanned combat aircraft teaming with F-35I Adir and F-15IA formations in contested airspace.",
    ),
    CustomTech(
        2645, 2, 111, 2612, 2639,
        ((150, 0.25), (152, 0.25)),
        300, 2900000000, 0.04, -0.05, 0.24, 0, 501,
        "Jericho III Intercontinental Deterrence System",
        "Three-stage solid-fuel intercontinental ballistic missile architecture and AIP submarine second-strike integration guaranteeing strategic survivability.",
    ),
    # --- v4 Israeli Category 3: Intel, Unit 8200 Cyber, EW & Radar (2646..2651) ---
    CustomTech(
        2646, 3, 51, 2603, None,
        ((7, 0.25), (6, 0.12), (124, 0.15), (169, 0.12)),
        110, 220000000, 0.10, 0.0, 0.26, 0, 501,
        "Mossad Foreign Intelligence & Covert Operations",
        "Clandestine human intelligence, long-range sabotage, and counter-proliferation networks safeguarding Israel's existential security abroad.",
    ),
    CustomTech(
        2647, 3, 68, 2646, 1687,
        ((7, 0.25), (6, 0.15), (169, 0.22)),
        175, 780000000, 0.08, 0.02, 0.28, 0, 501,
        "Unit 8200 SIGINT, ELINT & Signals Decryption",
        "IDF Military Intelligence Directorate signal collection, strategic electronic eavesdropping, and G550 airborne ELINT platforms.",
    ),
    CustomTech(
        2648, 3, 84, 2617, 2647,
        ((125, 0.25), (145, 0.20)),
        215, 1400000000, 0.10, 0.04, 0.28, 1, 501,
        "Elta Phased-Array & Conformal AEW Radar Systems",
        "World-leading conformal airborne early warning (CAEW), Green Pine long-range tracking, and MMR AESA radars powering the Gulfstream Eitam fleet.",
    ),
    CustomTech(
        2649, 3, 105, 2619, 2648,
        ((160, 0.25), (164, 0.20)),
        250, 1900000000, 0.12, 0.05, 0.30, 1, 501,
        "Digital Army Program (Tzayad) Network-Centric C4I",
        "Elbit digital battle-management grid linking every Merkava tank, infantry squad, artillery piece, Apache helicopter, and UAV into one sensor-to-shooter cloud.",
    ),
    CustomTech(
        2650, 3, 110, 2647, 2619,
        ((209, 1.0), (7, 0.25), (6, 0.20), (57, 0.15)),
        270, 2200000000, 0.10, -0.02, 0.30, 0, 501,
        "Unit 8200 Offensive Cyber Warfare & Zero-Day Ops",
        "Unlocks native Cyber Attack operations, advanced industrial SCADA manipulation, signals exploitation, and defensive national cyber-shield doctrines.",
    ),
    CustomTech(
        2651, 3, 124, 2649, 2650,
        ((125, 0.25), (144, 0.25)),
        310, 2800000000, 0.12, 0.04, 0.28, 1, 501,
        "Scorpius AESA Electronic Warfare & AI Targeting",
        "Multi-beam AESA electronic attack pods and AI-driven multi-sensor fusion saturating hostile radars and hypersonic seekers simultaneously.",
    ),
    # --- v4 Israeli Category 4: Industry, Desalination, Offshore Gas & Quantum (2652..2655) ---
    CustomTech(
        2652, 4, 75, 2613, 2609,
        ((80, 0.15), (82, 0.18)),
        180, 880000000, 0.12, 0.02, 0.26, 1, 501,
        "Israeli Defense Export & Dual-Use Industrial Complex",
        "Synergy between IAI, Rafael, Elbit, and IMI transforming combat-proven systems into major high-value aerospace and defense exports.",
    ),
    CustomTech(
        2653, 4, 105, 2607, 2610,
        ((100, 0.25), (103, 0.15)),
        220, 1450000000, 0.25, 0.12, 0.28, 1, 501,
        "Sorek Reverse-Osmosis Seawater Desalination",
        "Mega-scale Mediterranean reverse-osmosis desalination plants turning chronic freshwater scarcity into a strategic agricultural and water surplus.",
    ),
    CustomTech(
        2654, 4, 110, 2653, 2619,
        ((41, 0.28), (79, 0.18)),
        240, 1800000000, 0.22, 0.08, 0.28, 1, 501,
        "Eastern Mediterranean Offshore Natural Gas (Tamar & Leviathan)",
        "Deep-water drilling and subsea pipelines off Haifa turning Israel into an energy-independent Eastern Mediterranean natural gas exporter.",
    ),
    CustomTech(
        2655, 4, 124, 2619, 2650,
        ((57, 0.25), (80, 0.20)),
        300, 2700000000, 0.24, 0.12, 0.30, 1, 501,
        "Israeli Semiconductors, AI Accelerators & Quantum Hubs",
        "R&D fab ecosystems in Haifa, Kiryat Gat, and Tel Aviv driving next-generation photonic chips, quantum cryptography, and autonomous defense compute.",
    ),
    # --- v4 Israeli Category 5: Bio, Agritech, Academia & Trauma Medicine (2656..2659) ---
    CustomTech(
        2656, 5, 52, 2604, 2606,
        ((72, 0.18), (103, 0.12)),
        115, 210000000, 0.18, 0.06, 0.22, 1, 501,
        "Kibbutz Cooperative Agritech & Desert Afforestation",
        "Kibbutz agronomy, KKL-JNF afforestation, and arid-zone crop breeding maximizing food self-sufficiency across semi-arid terrain.",
    ),
    CustomTech(
        2657, 5, 60, 2604, 20,
        ((5, 0.18), (101, 0.15)),
        150, 420000000, 0.20, 0.10, 0.26, 1, 501,
        "Weizmann Institute & Technion Scientific Network",
        "World-class research universities in Rehovot, Haifa, and Jerusalem cultivating Nobel-caliber physics, chemistry, and engineering talent.",
    ),
    CustomTech(
        2658, 5, 74, 2657, 2603,
        ((108, 0.20), (111, 0.15)),
        170, 680000000, 0.22, 0.10, 0.24, 1, 501,
        "Magen David Adom & IDF Battlefield Trauma Medicine",
        "Rapid Unit 669 airborne evacuation, freeze-dried plasma, and hospital surge protocols drastically lowering combat and civilian casualties.",
    ),
    CustomTech(
        2659, 5, 112, 2610, 2619,
        ((72, 0.22), (108, 0.18)),
        240, 1650000000, 0.22, 0.12, 0.26, 1, 501,
        "Israeli Biotech, Medical Imaging & Genomic Ag-Tech",
        "PillCam diagnostics, MRI/CT breakthroughs, and drought-tolerant bioengineered seeds exported globally.",
    ),
    # --- v4 Israeli Category 6: Civic, Reserve Mobilization & Regional Defense Coalition (2660..2661) ---
    CustomTech(
        2660, 6, 55, 2603, 2604,
        ((8, 0.12), (127, 0.15)),
        125, 280000000, 0.18, 0.0, 0.25, 0, 501,
        "Tzav 8 Rapid Reserve Mobilization & Home Front Civil Defense",
        "48-hour nationwide call-up of reserve armored brigades paired with mandatory civilian Mamad fortified rooms and civil siren networks.",
    ),
    CustomTech(
        2661, 6, 121, 2631, 2649,
        ((125, 0.20), (164, 0.18)),
        260, 2100000000, 0.18, 0.15, 0.28, 1, 501,
        "MEAD Regional Integrated Air & Missile Defense Coalition",
        "Shared radar warning and coordinated air-defense protocols linking Israel with Abraham Accords and moderate regional partners against Iran-aligned barrages.",
    ),
    # --- v4 Middle East Adversary & Asymmetric Technologies (2662..2675) ---
    CustomTech(
        2662, 1, 47, 1854, None,
        ((8, 0.10), (157, 0.10)),
        85, 85000000, 0.10, 0.0, 0.25, 0, 503,
        "Transjordan Arab Legion Mechanized Doctrine",
        "British-trained officers, mechanized infantry regiments, and Marmon-Herrington armored cars giving Jordan disciplined maneuver capability.",
    ),
    CustomTech(
        2663, 2, 62, 1699, None,
        ((143, 0.15), (15, 0.10)),
        160, 520000000, 0.10, 0.0, 0.24, 0, 101,
        "Egyptian Helwan Domestic Aerospace Program",
        "Egypt's ambitious Cold War jet development and aircraft factory infrastructure at Helwan aiming for indigenous Mach-2 interception.",
    ),
    CustomTech(
        2664, 1, 71, 1531, 1626,
        ((151, 0.20), (16, 0.15)),
        180, 680000000, 0.12, 0.0, 0.26, 0, 101,
        "Operation Badr Canal Breaching & Integrated SAM Wall",
        "High-pressure water-cannon sand-rampart breaching, PMP pontoon bridges, Sagger ATGM teams, and overlapping SA-2/SA-3/SA-6 air defense batteries.",
    ),
    CustomTech(
        2665, 1, 76, 1750, None,
        ((154, 0.18), (141, 0.18)),
        175, 620000000, 0.08, 0.0, 0.25, 0, 694,
        "Syrian Golan Deep-Defense & ATGM Ambush Doctrine",
        "Multi-tiered basalt trench networks, Republican Guard T-72M1 spearheads, Kornet anti-tank teams, and tactical ballistic missile deterrence.",
    ),
    CustomTech(
        2666, 2, 86, 1778, 1111,
        ((150, 0.22), (152, 0.18)),
        200, 880000000, 0.06, -0.05, 0.25, 0, 602,
        "Iraqi Extended-Range Scud & Domestic Armor Program",
        "Wartime conversion of Soviet Scud-Bs into long-range Al-Hussein missiles paired with locally assembled Asad Babil T-72 tanks.",
    ),
    CustomTech(
        2667, 1, 101, 1854, None,
        ((150, 0.15), (82, 0.12)),
        110, 120000000, 0.08, -0.05, 0.26, 0, 599,
        "Improvised Qassam & Grad Rocket Artillery Workshops",
        "Decentralized metal workshops producing low-cost short-range rockets and clandestine Fedayeen cross-border raiding cells under blockade.",
    ),
    CustomTech(
        2668, 1, 108, 2667, None,
        ((127, 0.22), (148, 0.18)),
        150, 260000000, 0.06, -0.08, 0.26, 0, 599,
        "Subterranean Gaza Tunnel Network & Urban Ambush",
        "Hundreds of kilometers of reinforced multi-level concrete tunnels shielding rocket stockpiles, command centers, and hit-and-run commando cells.",
    ),
    CustomTech(
        2669, 1, 96, 1854, None,
        ((141, 0.20), (127, 0.18)),
        130, 180000000, 0.10, -0.04, 0.26, 0, 608,
        "Southern Lebanon Katyusha & Kornet-EM Bunker Defense",
        "Dispersed subterranean nature-reserve bunkers in Southern Lebanon shielding heavy Katyusha racks and long-range Kornet-EM anti-armor teams.",
    ),
    CustomTech(
        2670, 2, 114, 2669, None,
        ((150, 0.22), (168, 0.18)),
        180, 420000000, 0.08, -0.06, 0.28, 0, 608,
        "Precision Heavy Rockets (Fajr-5/Burkan) & Attack Drones",
        "Deep-strike guided artillery rockets, heavy-warhead Burkan siege munitions, Radwan elite infiltrators, and Ababil/Mirsad one-way drones.",
    ),
    CustomTech(
        2671, 1, 82, 1854, None,
        ((8, 0.12), (6, 0.15)),
        140, 280000000, 0.10, -0.05, 0.28, 0, 601,
        "IRGC Quds Asymmetric Proxy & Regional Warfare Doctrine",
        "Expeditionary Quds Force logistics, maritime fast-attack swarms, and cross-theater proxy coordination across the Levant and Gulf.",
    ),
    CustomTech(
        2672, 2, 98, 2671, 1778,
        ((150, 0.22), (152, 0.20)),
        220, 1100000000, 0.10, -0.06, 0.28, 0, 601,
        "Iranian Shahab & Emad Ballistic Missile Corps",
        "Mobile solid- and liquid-fuel medium-range ballistic missile brigades engineered for precision regional standoff strikes.",
    ),
    CustomTech(
        2673, 2, 114, 2671, 1687,
        ((168, 0.25), (142, 0.18)),
        210, 950000000, 0.12, -0.05, 0.30, 0, 601,
        "Iranian Armed UCAVs & Shahed One-Way Drone Swarms",
        "Mass-producible delta-wing Shahed-136 loitering munitions alongside Mohajer-6 and Karrar armed drones built to saturate modern air defenses.",
    ),
    CustomTech(
        2674, 2, 123, 2672, 2673,
        ((152, 0.25), (142, 0.25)),
        270, 1650000000, 0.10, -0.08, 0.30, 0, 601,
        "Shahed-238 Jet Drones & Fattah Hypersonic Vehicles",
        "High-speed jet-powered low-observable loitering drones and maneuverable Fattah hypersonic glide vehicles built to penetrate layered shields.",
    ),
    CustomTech(
        2675, 2, 118, 1111, 1687,
        ((146, 0.22), (168, 0.20)),
        175, 480000000, 0.08, -0.08, 0.28, 0, 696,
        "Red Sea Anti-Ship Drone & Coastal Ballistic Blockade",
        "Mobile coastal launchers combining anti-ship ballistic missiles and unmanned aerial/surface drones to interdict Bab el-Mandeb shipping.",
    ),
    # --- v5 Mossad, Shabak & Unit 8200 Espionage + Rival Intelligence Agencies (2676..2684) ---
    CustomTech(
        2676, 3, 49, 2603, None,
        ((6, 0.28), (105, 0.15)),
        100, 190000000, 0.12, 0.0, 0.28, 0, 501,
        "Shabak (Shin Bet) Internal Security & Counter-Espionage",
        "Establishes Israel's General Security Service for domestic counter-espionage, informant networks, VIP protection, and counter-terrorism.",
    ),
    CustomTech(
        2677, 3, 62, 2646, None,
        ((7, 0.28), (159, 0.20), (124, 0.15)),
        160, 620000000, 0.08, -0.02, 0.28, 0, 501,
        "Mossad Caesarea & Kidon Clandestine Operations",
        "Specialized deep-cover human intelligence and executive action directorates capable of operating invisibly inside hostile capitals.",
    ),
    CustomTech(
        2678, 3, 86, 2676, 2647,
        ((6, 0.25), (105, 0.18), (159, 0.20)),
        200, 1150000000, 0.12, 0.0, 0.28, 0, 501,
        "Duvdevan Mistaravim & Human-Source Counter-Terror",
        "Undercover counter-terrorism and precision arrest teams integrated with real-time Shabak informant fusion and Yamam tactical support.",
    ),
    CustomTech(
        2679, 3, 72, 2676, 2646,
        ((6, 0.22), (105, 0.20), (127, 0.12)),
        165, 680000000, 0.14, 0.05, 0.26, 1, 501,
        "El Al Aviation Security & Sky Marshal Doctrine",
        "Gold-standard baggage screening, cockpit hardening, and armed undercover sky marshals defeating international aircraft hijackings.",
    ),
    CustomTech(
        2680, 3, 108, 2650, 2677,
        ((209, 1.0), (7, 0.30), (6, 0.22)),
        260, 2100000000, 0.10, -0.04, 0.30, 0, 501,
        "Operation Olympic Games: Industrial SCADA Cyber Sabotage",
        "Bespoke worm payloads fusing Unit 8200 signals intelligence with Mossad physical-access implants to silently wreck nuclear centrifuges.",
    ),
    CustomTech(
        2681, 3, 122, 2680, 2677,
        ((7, 0.32), (6, 0.25), (124, 0.25)),
        290, 2600000000, 0.12, -0.04, 0.30, 0, 501,
        "Supply-Chain Interdiction & Deep-Cover Penetration",
        "Long-horizon shell companies and hardware-compromise operations neutralizing enemy strategic networks simultaneously from within.",
    ),
    CustomTech(
        2682, 3, 55, 1854, None,
        ((6, 0.20), (7, 0.20), (105, 0.10)),
        135, 320000000, 0.10, 0.0, 0.26, 0, 101,
        "Egyptian General Intelligence (Mukhabarat)",
        "Cairo's centralized intelligence and counter-espionage service managing regional agent networks and domestic regime security.",
    ),
    CustomTech(
        2683, 3, 63, 1854, None,
        ((6, 0.22), (7, 0.18), (105, 0.12)),
        145, 360000000, 0.08, -0.02, 0.26, 0, 694,
        "Syrian Air Force & Military Intelligence Directorate",
        "Aggressive Syrian counter-intelligence and external covert operations network opposing Israeli penetration across the Levant.",
    ),
    CustomTech(
        2684, 3, 84, 2671, None,
        ((6, 0.22), (7, 0.25), (209, 1.0)),
        200, 880000000, 0.08, -0.06, 0.28, 0, 601,
        "Iranian MOIS & IRGC Cyber Warfare Command",
        "Tehran's Ministry of Intelligence combined with IRGC cyber-espionage units executing infrastructure intrusions and foreign counter-intelligence.",
    ),
]


def build_ttrx_files() -> Tuple[str, str]:
    """Return (Israel1948.TTRX text, TTRTEXT localization rows)."""
    vanilla = load_vanilla_ttrx()
    all_valid_ids = set(vanilla.keys()) | {t.tech_id for t in ISRAELI_TECHS}

    ttrx_lines = [
        "// Tech data - Israel 1948 Custom Tech Tree",
        "// ID, Category, SR6 Tech Level, Pic, Prereq 1, Prereq 2, Effect 1, Effect 2, Effect 3, Effect 4, Effect Value 1, Effect Value 2, Effect Value 3, Effect Value 4, Time to Res, Cost, Pop Support, World Support, AI Interest, Tradeable?, Set by Default, Unit Requirement, Tech Requirement, Facility Requirement, EraTech, Cabinet AI Interest, StartExclude, PlanetaryDefenseTech, leadsto1, leadsto2, regavail, WM Offer Interest, // Short Title",
        "&&TTR",
    ]
    loc_lines: List[str] = []

    for t in ISRAELI_TECHS:
        if t.tech_id in vanilla:
            raise ValueError(f"Tech ID {t.tech_id} collides with DEFAULT.TTRX")
        if t.prereq1 and t.prereq1 not in all_valid_ids:
            raise ValueError(f"Missing prereq1 {t.prereq1} for tech {t.tech_id}")
        if t.prereq2 and t.prereq2 not in all_valid_ids:
            raise ValueError(f"Missing prereq2 {t.prereq2} for tech {t.tech_id}")

        row = [""] * 33
        row[0] = str(t.tech_id)
        row[1] = str(t.category)
        row[2] = str(t.tech_level)
        row[3] = ""
        row[4] = str(t.prereq1) if t.prereq1 else ""
        row[5] = str(t.prereq2) if t.prereq2 else ""
        for idx, (eff_id, eff_val) in enumerate(t.effects[:4]):
            row[6 + idx] = str(eff_id)
            row[10 + idx] = f"{eff_val:g}"
        row[14] = str(t.days)
        row[15] = str(t.cost)
        row[16] = f"{t.pop_support:g}"
        row[17] = f"{t.world_support:g}"
        row[18] = f"{t.ai_interest:g}"
        row[19] = str(t.tradeable)
        row[20] = "0"   # Set by Default
        row[21] = "0"   # Unit Requirement
        row[22] = "1"   # Tech Requirement
        row[23] = "0"   # Facility Requirement
        row[24] = "0"   # EraTech
        row[25] = ""
        row[26] = "1"   # StartExclude so random/future nations don't auto-unlock Israel techs
        row[27] = "0"
        row[28] = ""
        row[29] = ""
        row[30] = str(t.regavail)
        row[31] = ""
        row[32] = ""

        # Keep exact 32 commas before comment like DEFAULT.TTRX
        ttrx_lines.append(", ".join(row[:32]) + f", // {t.title}")
        loc_lines.append(format_csv_row([t.tech_id, t.title, t.description]))

    ttrx_lines.append("&&END")
    return "\n".join(ttrx_lines), "\n".join(loc_lines)
