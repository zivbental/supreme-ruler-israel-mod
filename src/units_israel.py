"""Custom Israeli & Regional Middle East units (1947-2035+) for Israel1948.UNIT and localization."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple

from schema_inspector import (
    format_csv_row,
    load_valid_mesh_picnums,
    load_vanilla_ttrx,
    load_vanilla_unit_templates,
)
from techs_israel import ISRAELI_TECHS
from mod_config import SHIELD_MODE_MULTS, load_mod_config


@dataclass(frozen=True)
class CustomUnit:
    unit_id: int
    template_id: int
    name: str
    year_avail: int                 # e.g. 47 = 1947
    out_of_prod: int | None         # e.g. 60 = 1960, or None
    regions: str = "I"
    tech1: int | None = None
    tech2: int | None = None
    ug_to: int | None = None
    replace_by: int | None = None
    pic_num: int | None = None      # Override 3D mesh PicNum if needed
    market_avail: int | None = 2
    # Multipliers or explicit overrides applied cleanly on top of the cloned template
    speed_mult: float = 1.0
    cost_mult: float = 1.0
    days_mult: float = 1.0
    soft_mult: float = 1.0
    hard_mult: float = 1.0
    fort_mult: float = 1.0
    air_mult: float = 1.0
    nav_mult: float = 1.0
    def_mult: float = 1.0
    range_add: int = 0
    air_range_add: int = 0
    move_range_mult: float = 1.0
    initiative_add: int = 0
    stealth_add: int = 0
    stealth_override: int | None = None
    spot1_override: int | None = None
    build_cap_override: int | None = None
    target_type_override: int | None = None
    combat_time_override: int | None = None
    supply_cap_override: float | None = None
    low_air_override: float | None = None
    mid_air_override: float | None = None
    high_air_override: float | None = None
    air_range_override: int | None = None
    # Real SR2030 155-column engine capability flags (None keeps template value)
    ecm: int | None = None
    river_xing: int | None = None
    airdrop: int | None = None
    air_tanker: int | None = None
    air_refuel: int | None = None
    amphibious: int | None = None
    bridge_build: int | None = None
    ug_demol: int | None = None
    engineering: int | None = None
    standoff: int | None = None
    strat_nuke: int | None = None
    guided_mis: int | None = None
    description: str = ""


# Free IDs verified against SR2030 DEFAULT.UNIT
# Infantry: 870..879 | Recon: 1860..1869 | Tank: 2860..2879 | AT: 3860..3869
# Artillery: 4871,4873,4875,4877,4878,4879 | AA: 5860..5869 | Missile: 8864
# Fighter: 9500..9514 | TacAir: 10873..10879 | Bomber: 12860..12865
# RecceAir: 13911..13915 | Sub: 15910..15915 | SurfaceNavy: 18861..18869 | Patrol: 19863..19869
ISRAELI_UNITS: List[CustomUnit] = [
    # --- Infantry & Mechanized (Class 0) ---
    CustomUnit(
        870, 1, "Him Settlement Guard", 45, 56, "I",
        tech1=1854, ug_to=871,
        def_mult=1.15, soft_mult=1.05, cost_mult=0.90,
        description="Haganah Guard Force (Heil HaMishmar) defending kibbutzim, moshavim, and urban neighborhoods.",
    ),
    CustomUnit(
        871, 2, "Hish Field Infantry", 47, 54, "I",
        tech1=2601, ug_to=874,
        soft_mult=1.10, def_mult=1.10, initiative_add=1,
        description="Haganah Field Corps (Heil HaSadeh) forming the backbone of the 1948 territorial brigades.",
    ),
    CustomUnit(
        872, 9, "Palmach Shock Battalion", 47, 52, "I",
        tech1=2601, ug_to=875,
        soft_mult=1.25, hard_mult=1.15, def_mult=1.15, speed_mult=1.10, initiative_add=2, stealth_add=5,
        description="Elite mobile strike companies of the Yishuv (Harel, Yiftach, and Negev brigades) trained for night raids and mountain warfare.",
    ),
    CustomUnit(
        873, 2, "Mahal Volunteer Battalion", 48, 52, "I",
        tech1=2602, ug_to=874,
        soft_mult=1.20, hard_mult=1.15, def_mult=1.15, initiative_add=2,
        description="Battle-hardened WWII Jewish volunteers from abroad serving as infantry, artillery, and armored specialists.",
    ),
    CustomUnit(
        874, 2, "IDF Uzi Mechanized Infantry", 52, 68, "I",
        tech1=2605, tech2=2603, ug_to=877,
        soft_mult=1.30, def_mult=1.20, initiative_add=2,
        description="Post-independence IDF regular infantry armed with Israeli-made IMI Uzi submachine guns and FN FAL rifles.",
    ),
    CustomUnit(
        875, 8, "IDF Paratroopers (Brigade 35)", 53, 76, "I",
        tech1=2605, tech2=2603, ug_to=690,
        soft_mult=1.35, hard_mult=1.25, def_mult=1.25, initiative_add=3, airdrop=1,
        description="Unit 101 and the 35th Paratroopers Brigade, renowned for airborne drops at Mitla Pass and Jerusalem.",
    ),
    CustomUnit(
        876, 358, "Sayeret Matkal Special Forces", 57, 92, "I",
        tech1=2603, tech2=2605, ug_to=500,
        soft_mult=1.30, hard_mult=1.20, def_mult=1.25, stealth_add=15, initiative_add=3,
        description="General Staff deep-reconnaissance and counter-terrorism unit behind Operation Entebbe and long-range strategic raids.",
    ),
    CustomUnit(
        877, 422, "IDF Galil Mechanized Infantry", 73, 95, "I",
        tech1=1537, tech2=2605, ug_to=627,
        soft_mult=1.15, def_mult=1.15, initiative_add=1,
        description="IDF motorized/mechanized infantry mounted in M113 Zelda APCs and armed with the Galil 5.56mm assault rifle.",
    ),
    CustomUnit(
        878, 25, "'Sandwich' Armored Truck", 47, 52, "I",
        tech1=2600, ug_to=879,
        soft_mult=0.90, hard_mult=0.70, def_mult=0.90, cost_mult=0.80, days_mult=0.75,
        description="Improvised steel-and-wood-plate armored trucks built in Tel Aviv workshops to break the siege of Jerusalem along Bab el-Wad.",
    ),
    CustomUnit(
        879, 180, "M3 Zachlam Half-Track", 48, 78, "I",
        tech1=2603, tech2=1599, ug_to=877,
        soft_mult=1.10, def_mult=1.05,
        description="Workhorse Israeli armored half-track serving in Sinai, Six-Day, and Yom Kippur armored infantry battalions.",
    ),

    # --- Recon (Class 1) ---
    CustomUnit(
        1860, 1022, "T17 Staghound / White Scout Car (IDF)", 48, 60, "I",
        tech1=2600, tech2=1530, ug_to=1316,
        soft_mult=1.05, def_mult=1.05,
        description="Early IDF 8th Armored Brigade reconnaissance armored cars salvaged and acquired in 1948.",
    ),

    # --- Armor / Tanks (Class 2) ---
    CustomUnit(
        2860, 2088, "Hotchkiss H-39 (IDF)", 48, 56, "I",
        tech1=2603, tech2=1697, ug_to=2863,
        soft_mult=1.05, hard_mult=1.05,
        description="Ten surplus French Hotchkiss H-39 light tanks forming Israel's first 82nd Tank Battalion in 1948.",
    ),
    CustomUnit(
        2861, 2138, "Cromwell Mk IV (IDF)", 48, 58, "I",
        tech1=2602, tech2=1547, ug_to=2864,
        soft_mult=1.05, hard_mult=1.05,
        description="British Cromwell cruiser tanks driven out of Haifa depots by defectors in 1948 to bolster the 7th & 8th Brigades.",
    ),
    CustomUnit(
        2862, 2106, "M4A1 'Meir' Sherman (IDF)", 48, 60, "I",
        tech1=2602, tech2=1546, ug_to=2587,
        soft_mult=1.05, hard_mult=1.05,
        description="Salvaged and surplus M4 Shermans rebuilt in Tel Aviv workshops, upgrading directly to the M50 and M51 Super Sherman.",
    ),
    CustomUnit(
        2863, 2201, "AMX-13/75 (IDF)", 55, 70, "I",
        tech1=1529, ug_to=2864,
        soft_mult=1.05, hard_mult=1.10, initiative_add=1,
        description="Fast French autoloading light tanks spearheading the 7th Armored Brigade across Sinai in 1956 and 1967.",
    ),
    CustomUnit(
        2864, 2209, "Sho't Meteor Centurion", 59, 73, "I",
        tech1=1531, ug_to=2865,
        hard_mult=1.15, def_mult=1.15,
        description="Early IDF British Centurion tanks upgraded for desert reliability ahead of the 1967 Six-Day War.",
    ),
    CustomUnit(
        2865, 2209, "Sho't Kal Gimel (105mm ERA)", 70, 95, "I",
        tech1=2609, tech2=2616, ug_to=2229,
        soft_mult=1.20, hard_mult=1.45, def_mult=1.40, speed_mult=1.20, range_add=0, initiative_add=2,
        description="Israeli diesel-repowered Centurion with L7 105mm gun and Blazer ERA that shattered Syrian armor on the Golan Heights.",
    ),
    CustomUnit(
        2866, 2592, "Magach 3 (105mm Patton)", 67, 82, "I",
        tech1=2609, tech2=1531, ug_to=2867,
        hard_mult=1.25, def_mult=1.15, speed_mult=1.10,
        description="M48 Patton upgraded by IMI with the 105mm L7 gun, diesel engine, and Urdan cupola.",
    ),
    CustomUnit(
        2867, 2234, "Magach 6B Gal (Blazer ERA)", 78, 98, "I",
        tech1=2616, tech2=1750, ug_to=2229,
        hard_mult=1.15, def_mult=1.25, initiative_add=1,
        description="M60A1/A3 Patton equipped with Blazer explosive reactive armor and Israeli Gal fire-control computer.",
    ),
    CustomUnit(
        2868, 2210, "Tiran-5 (IDF 105mm)", 68, 86, "I",
        tech1=2609, ug_to=2229,
        hard_mult=1.25, def_mult=1.15, cost_mult=0.85,
        description="Captured Egyptian T-55 tanks rebuilt by IDF Ordnance with NATO 105mm rifled guns and Western radios.",
    ),

    # --- Anti-Tank & Artillery (Class 3 & 4) ---
    CustomUnit(
        3860, 3085, "QF 6-pdr 57mm AT Gun (IDF)", 48, 60, "I",
        tech1=2603, tech2=1610, ug_to=3437,
        description="Anti-tank gun rushed into service in summer 1948 to stop Egyptian and Syrian armor columns.",
    ),
    CustomUnit(
        4871, 4046, "65mm 'Napoleonchik' Mountain Gun", 48, 55, "I",
        tech1=2600, ug_to=4873,
        soft_mult=0.95, fort_mult=1.05, cost_mult=0.85,
        description="1906 French 65mm mountain guns secretly shipped via Operation Balak that turned the tide at Degania and Mishmar HaEmek.",
    ),
    CustomUnit(
        4873, 4046, "Davidka 3-inch Heavy Mortar", 47, 52, "I",
        tech1=2600, ug_to=4875,
        soft_mult=1.15, fort_mult=1.35, cost_mult=0.75, days_mult=0.70,
        description="TAAS-built improvised heavy mortar firing a 40kg bomb whose thunderous roar broke enemy morale in Safed and Haifa.",
    ),
    CustomUnit(
        4875, 4947, "Makmat 160mm SP Mortar", 64, 86, "I",
        tech1=1531, tech2=2609, ug_to=4286,
        soft_mult=1.25, fort_mult=1.35,
        description="Soltam 160mm heavy mortar mounted on a Sherman chassis for rapid counter-battery and bunker-busting fire.",
    ),
    CustomUnit(
        4877, 4163, "Ro'em L-33 155mm SPG", 73, 92, "I",
        tech1=2609, tech2=1537, ug_to=4302,
        soft_mult=1.15, fort_mult=1.15,
        description="Indigenous Soltam M-68 155mm howitzer integrated on a Sherman hull for mobile armored artillery support.",
    ),

    # --- Air Force: Fighters & Attackers (Class 9, 10, 11) ---
    CustomUnit(
        9500, 9801, "Avia S-199 'Sakeen' (IAF)", 48, 54, "I",
        tech1=2602, tech2=1698, ug_to=9501,
        air_mult=1.05, initiative_add=1,
        description="Czechoslovak-built Bf 109 derivative airlifted in Operation Balak; flew the IAF's first combat strike at Ad Halom.",
    ),
    CustomUnit(
        9501, 9977, "Spitfire LF Mk IXe (IAF)", 48, 58, "I",
        tech1=2602, tech2=1684, ug_to=9502,
        air_mult=1.05, initiative_add=1,
        description="Fifty Czech Spitfires ferried in Operation Velveta (and salvaged RAF frames) establishing Israeli air superiority in late 1948.",
    ),
    CustomUnit(
        9502, 10115, "MD-450 Ouragan (IAF)", 55, 72, "I",
        tech1=1699, tech2=1549, ug_to=9503,
        air_mult=1.05, soft_mult=1.10,
        description="Israel's first jet fighter-bomber, seeing heavy action over the Sinai during the 1956 Suez Crisis.",
    ),
    CustomUnit(
        9503, 9862, "Super Mystere B2 'Sambad' (IAF)", 58, 76, "I",
        tech1=1558, ug_to=9504,
        air_mult=1.05, initiative_add=1,
        description="Supersonic French interceptor guarding Israeli skies prior to the Mirage IIICJ.",
    ),
    CustomUnit(
        9504, 9164, "Mirage IIICJ 'Shahak' (IAF)", 62, 82, "I",
        tech1=2611, tech2=1125, ug_to=9507,
        air_mult=1.15, def_mult=1.10, initiative_add=2,
        description="Legendary IAF delta interceptor armed with DEFA 30mm cannons and Shafrir missiles that won the skies in June 1967.",
    ),
    CustomUnit(
        9505, 10145, "A-4H Skyhawk 'Ayit' (IAF)", 68, 98, "I",
        tech1=1676, tech2=2611, ug_to=9506,
        soft_mult=1.20, hard_mult=1.20, fort_mult=1.15,
        description="Nimble US attack jet serving as the IAF's frontline close-air-support bomber in the War of Attrition and Yom Kippur War.",
    ),
    CustomUnit(
        9506, 9130, "F-4E Phantom II 'Kurnass' (IAF)", 69, 98, "I",
        tech1=1676, tech2=2611, ug_to=9204,
        air_mult=1.15, soft_mult=1.15, hard_mult=1.15,
        description="Twin-engine heavy strike fighter conducting deep interdiction, SEAD, and Operation Opera escort missions.",
    ),
    CustomUnit(
        9507, 9164, "IAI Nesher (IAF)", 71, 86, "I",
        tech1=2613, tech2=2611, ug_to=9204,
        air_mult=1.20, soft_mult=1.10, cost_mult=0.95,
        description="Israel's first domestically built supersonic fighter, scoring over 100 air victories in 1973 before evolving into the Kfir.",
    ),
    CustomUnit(
        9508, 9204, "IAI Lavi Multi-Role Fighter", 86, 108, "I",
        tech1=2618, tech2=2613, ug_to=11177,
        air_mult=1.35, soft_mult=1.35, hard_mult=1.35, def_mult=1.25, speed_mult=1.05, initiative_add=3, stealth_add=10,
        description="Advanced indigenous canard-delta fighter featuring digital fly-by-wire and Elta multi-mode radar, continued to operational service.",
    ),

    # --- Heavy Bombers & Recon / UAVs (Class 12, 13) ---
    CustomUnit(
        12860, 12119, "B-17G Flying Fortress (69 Sqn IAF)", 48, 58, "I",
        tech1=2602, tech2=1684,
        soft_mult=1.05, fort_mult=1.10,
        description="Three heavy bombers smuggled from the US in 1948, striking Cairo, El Arish, and Damascus on their delivery flight.",
    ),
    CustomUnit(
        13911, 13021, "Sherut Avir Auster 'Primus'", 47, 56, "I",
        tech1=2601, ug_to=13283,
        cost_mult=0.45, days_mult=0.50, soft_mult=0.50,
        description="Light liaison aircraft of Tel Aviv's 1st Squadron dropping supplies to besieged kibbutzim and Jerusalem.",
    ),
    CustomUnit(
        13912, 13547, "Tadiran Mastiff UAV", 78, 96, "I",
        tech1=2615, ug_to=13913,
        cost_mult=0.65, days_mult=0.70, stealth_add=10,
        description="Pioneering Israeli tactical reconnaissance drone deployed with great success during Operation Mole Cricket 19 in 1982.",
    ),

    # --- Missiles (Class 8) ---
    CustomUnit(
        8864, 8555, "Jericho II MRBM", 86, 120, "I",
        tech1=2612, tech2=1778,
        range_add=12, hard_mult=1.40, fort_mult=1.40, cost_mult=1.45,
        strat_nuke=1, guided_mis=1,
        description="Two-stage solid-fuel medium-range ballistic missile forming the backbone of Israel's strategic deterrence.",
    ),

    # --- Navy (Class 15 & 19) ---
    CustomUnit(
        15910, 15192, "Gal-class Submarine (INS Gal)", 76, 102, "I",
        tech1=1686, ug_to=15413,
        nav_mult=1.20, def_mult=1.15, stealth_add=10,
        description="Vickers Type 540 coastal diesel-electric submarines built to Israeli Navy specifications for Mediterranean patrols.",
    ),
    CustomUnit(
        19863, 18001, "INS Eilat (A-16 Gunboat)", 47, 58, "I",
        tech1=2601, ug_to=19864,
        cost_mult=0.70, days_mult=0.70,
        description="Former Jewish immigrant blockade-runner converted into the fledgling Israeli Navy's first armed patrol gunboat in 1948.",
    ),
    CustomUnit(
        19864, 18060, "INS Haganah (Flower Corvette)", 48, 62, "I",
        tech1=2602, tech2=944, ug_to=19865,
        nav_mult=1.10, def_mult=1.10,
        description="Ex-Royal Canadian Navy Flower-class corvette smuggled from Aliyah Bet reserve fleets to defend Israel's coast.",
    ),
    CustomUnit(
        19865, 19497, "Sa'ar 3 (Cherbourg) Missile Boat", 69, 92, "I",
        tech1=2611, tech2=141, ug_to=19497,
        nav_mult=0.95, cost_mult=0.80, days_mult=0.85,
        description="Fast attack craft spirited out of Cherbourg on Christmas 1969, armed with Gabriel sea-skimming missiles.",
    ),

    # --- v2 Expansion: 19 Additional Iconic IDF Units (1948 - 2020s) ---
    CustomUnit(
        9509, 9756, "P-51D Mustang (IAF)", 48, 58, "I",
        tech1=2602, ug_to=9502,
        air_mult=1.05, soft_mult=1.10, initiative_add=1,
        description="Smuggled surplus US P-51D Mustangs forming the backbone of IAF fighter-bomber squadrons through the 1956 Mitla Pass drop.",
    ),
    CustomUnit(
        10873, 10082, "DH.98 Mosquito FB.6 (IAF)", 51, 58, "I",
        tech1=2603, ug_to=9502,
        soft_mult=1.10, fort_mult=1.10,
        description="Twin-engine British Mosquito strike and photo-reconnaissance bombers operated by 109 and 110 Squadrons.",
    ),
    CustomUnit(
        10874, 10042, "Beaufighter TF Mk.X (103 Sqn IAF)", 48, 53, "I",
        tech1=2602, ug_to=10873,
        nav_mult=1.10, soft_mult=1.05,
        description="Long-range twin-engine strike aircraft spirited out of Britain in summer 1948 for anti-shipping and Sinai strikes.",
    ),
    CustomUnit(
        10875, 10115, "Fouga Magister 'Tzukit' (IAF)", 60, 85, "I",
        tech1=2603, ug_to=9505,
        cost_mult=0.55, soft_mult=0.85, days_mult=0.70,
        description="IAI-assembled jet trainer converted by 147 Squadron into nimble close-air-support jets during the Six-Day War.",
    ),
    CustomUnit(
        7860, 7108, "AH-1S Cobra 'Tzefa' (IAF)", 75, 105, "I",
        tech1=2611, ug_to=7861,
        hard_mult=1.15, initiative_add=1,
        description="TOW-armed Israeli gunship helicopter pioneering tank-hunting tactics during the 1982 Lebanon War.",
    ),
    CustomUnit(
        7861, 7162, "AH-64A Apache 'Peten' (IAF)", 90, 110, "I",
        tech1=2617, ug_to=7862,
        hard_mult=1.15, fort_mult=1.10, initiative_add=1,
        description="All-weather Israeli attack helicopter equipped with precision Hellfire anti-armor missiles and night optics.",
    ),
    CustomUnit(
        7862, 7201, "AH-64D Apache 'Saraf' (IAF)", 105, 130, "I",
        tech1=2619,
        hard_mult=1.20, fort_mult=1.15, air_mult=1.10, initiative_add=2,
        description="Modified Longbow Apache integrated with Elbit communications, Rafael Spike-NLOS, and Israeli self-protection suites.",
    ),
    CustomUnit(
        14860, 14742, "CH-53D 'Yas'ur' Heavy Transport (IAF)", 69, 125, "I",
        tech1=2603,
        def_mult=1.10, range_add=2,
        description="Heavy-lift assault helicopter famous for extracting Egypt's P-12 radar in Operation Rooster 53 and deep commando raids.",
    ),
    CustomUnit(
        14862, 7170, "UH-60L 'Yanshuf' Utility Heli (IAF)", 94, 130, "I",
        tech1=2617,
        def_mult=1.10, speed_mult=1.05,
        description="Reliable medium utility helicopter supporting rapid heliborne infantry, medevac, and special operations missions.",
    ),
    CustomUnit(
        9510, 9208, "F-15A/C Eagle 'Baz' (IAF)", 76, 125, "I",
        tech1=2613, ug_to=9266,
        air_mult=1.15, initiative_add=2,
        description="Twin-engine air superiority champion achieving unmatched aerial kill ratios over Lebanon and long-range escort power.",
    ),
    CustomUnit(
        9511, 9212, "F-16A/B Falcon 'Netz' (IAF)", 80, 116, "I",
        tech1=2613, ug_to=9512,
        soft_mult=1.15, hard_mult=1.15, initiative_add=1,
        description="Nimble multirole fighter that executed the historic 1981 long-range strike on the Osirak nuclear reactor.",
    ),
    CustomUnit(
        9512, 11155, "F-16I 'Sufa' Strike Fighter (IAF)", 104, 135, "I",
        tech1=2618, tech2=2619, ug_to=9513,
        soft_mult=1.15, hard_mult=1.15, fort_mult=1.15, ecm=1, air_refuel=1,
        description="Two-seat Israeli long-range strike Falcon fitted with conformal fuel tanks, Israeli avionics, and Spice standoff munitions.",
    ),
    CustomUnit(
        9513, 11226, "F-35I 'Adir' Stealth Fighter (IAF)", 116, 145, "I",
        tech1=2618, tech2=2619,
        stealth_add=5, air_mult=1.10, soft_mult=1.10, hard_mult=1.10, initiative_add=2,
        ecm=1, air_refuel=1,
        description="Fifth-generation stealth fighter customized with Israeli C4I architecture, electronic warfare, and external conformal stores.",
    ),
    CustomUnit(
        4878, 4163, "M109A2 'Doher' 155mm SPG (IDF)", 75, 125, "I",
        tech1=2609,
        soft_mult=1.10, fort_mult=1.10,
        description="Workhorse self-propelled 155mm howitzer of the IDF Artillery Corps upgraded with digital fire control and rapid-laying systems.",
    ),
    CustomUnit(
        880, 641, "Achzarit Mk I Heavy APC (IDF)", 88, 120, "I",
        tech1=2614, tech2=2616, ug_to=641,
        cost_mult=0.85,
        description="Heavily armored infantry carrier converted by IDF Ordnance from captured T-54/T-55 tank hulls for high-intensity urban combat.",
    ),
    CustomUnit(
        881, 641, "Nagmachon Heavy APC (IDF)", 85, 118, "I",
        tech1=2614, tech2=2616, ug_to=654,
        def_mult=1.10, speed_mult=0.90,
        description="Centurion-chassis heavy engineering and security APC outfitted with belly armor and raised observation superstructure.",
    ),
    CustomUnit(
        3861, 3439, "Pereh 'Tamuz' NLOS Missile Carrier (IDF)", 85, 117, "I",
        tech1=2616, tech2=2617,
        hard_mult=1.30, range_add=2, stealth_add=10,
        description="Once-secret Magach tank hull disguised with a dummy barrel housing a 12-round Spike-NLOS precision anti-armor launcher.",
    ),
    CustomUnit(
        5860, 5458, "Iron Dome C-RAM Battery (IDF)", 111, 145, "I",
        tech1=2621,
        cost_mult=0.85, initiative_add=4, spot1_override=100,
        low_air_override=16.5, mid_air_override=9.5, high_air_override=2.0,
        air_range_override=55, combat_time_override=8, supply_cap_override=40,
        ecm=1, guided_mis=1,
        description="Rafael & IAI mobile all-weather air defense battery intercepting rockets, artillery shells, cruise missiles, and UAVs over Israeli cities.",
    ),
    CustomUnit(
        5861, 5697, "Arrow 3 Exo-Atmospheric ATBM (IDF)", 117, 145, "I",
        tech1=2620, tech2=2619,
        initiative_add=4, spot1_override=160,
        low_air_override=0, mid_air_override=15.0, high_air_override=21.0,
        air_range_override=190, combat_time_override=6, supply_cap_override=30,
        ecm=1, guided_mis=1,
        description="Upper-tier kinetic hit-to-kill anti-ballistic interceptor destroying long-range missiles outside Earth's atmosphere.",
    ),

    # --- v3 Alt-History Branch Units (Revisionist, Soviet Alignment & Lavi Block II) ---
    CustomUnit(
        882, 9, "Irgun (Etzel) Assault Battalion", 48, 58, "I",
        tech1=2622, ug_to=875,
        soft_mult=1.25, fort_mult=1.20, initiative_add=2,
        description="Revisionist assault battalions equipped with Altalena arms shipments, specializing in aggressive urban and fortress breakthroughs.",
    ),
    CustomUnit(
        883, 358, "Lehi Urban Commando Unit", 48, 62, "I",
        tech1=2622, ug_to=876,
        soft_mult=1.20, stealth_add=15, initiative_add=3,
        description="Clandestine direct-action strike teams integrated into a Revisionist IDF special operations branch.",
    ),
    CustomUnit(
        2869, 2210, "Tiran-S (Israeli Upgraded T-55)", 58, 84, "I",
        tech1=2624, ug_to=2870,
        hard_mult=1.25, def_mult=1.15, initiative_add=1,
        description="Soviet-supplied T-55 main battle tanks rebuilt by IMI with stabilized high-velocity guns and Israeli desert cooling.",
    ),
    CustomUnit(
        2870, 2230, "Merkava-S (Israeli Upgraded T-72M)", 78, 112, "I",
        tech1=2624, tech2=2616, ug_to=2280,
        hard_mult=1.25, def_mult=1.25, initiative_add=2,
        description="Heavy Eastern-aligned Israeli MBT mating T-72 chassis and 125mm firepower with Blazer ERA and Israeli fire-control computers.",
    ),
    CustomUnit(
        884, 446, "BMP-2 'Zelda-S' Mechanized Infantry", 82, 115, "I",
        tech1=2624, tech2=2616, ug_to=641,
        soft_mult=1.15, hard_mult=1.15, def_mult=1.10,
        description="Mechanized Golani and Givati infantry mounted in Israeli-modified BMP-2 fighting vehicles with upgraded ATGMs.",
    ),
    CustomUnit(
        5862, 5613, "SA-6 'Kinneret' Mobile SAM Battery", 68, 105, "I",
        tech1=2624, ug_to=5443,
        air_mult=1.20, def_mult=1.10,
        description="Tracked medium-range surface-to-air missile battery integrated with Israeli Elta radar ECCM upgrades.",
    ),
    CustomUnit(
        9514, 9331, "MiG-17F 'Sakeen-2' (IAF)", 53, 68, "I",
        tech1=2623, ug_to=9515,
        air_mult=1.10, soft_mult=1.10, initiative_add=1,
        description="Czechoslovak- and Soviet-delivered swept-wing jet fighters equipping the IAF in an Eastern-aligned Cold War.",
    ),
    CustomUnit(
        9515, 9189, "MiG-21SM 'Shahak-S' (IAF)", 62, 88, "I",
        tech1=2624, ug_to=9516,
        air_mult=1.20, def_mult=1.10, initiative_add=2,
        description="Mach-2 delta interceptors upgraded by IAI with Rafael infrared missiles and Israeli cockpit avionics.",
    ),
    CustomUnit(
        9516, 11112, "MiG-29S 'Barak-S' (IAF)", 85, 120, "I",
        tech1=2624, tech2=2617, ug_to=9517,
        air_mult=1.20, soft_mult=1.15, hard_mult=1.15, initiative_add=2,
        description="Twin-engine air superiority Fulcrums customized with Elbit helmet-mounted sights and Rafael Python missiles.",
    ),
    CustomUnit(
        9517, 9204, "IAI Lavi Block II 'Kfir-2000' (IAF)", 92, 135, "I",
        tech1=2625, ug_to=9513,
        air_mult=1.45, soft_mult=1.45, hard_mult=1.45, def_mult=1.30, stealth_add=15, initiative_add=3,
        description="Production super-cruise evolution of the funded IAI Lavi featuring Elta AESA radar, stealth shaping, and standoff precision weapons.",
    ),

    # === v4 EXPANSION: 47 ISRAELI DRONES, AIRCRAFT, MISSILES, AD, ENGINEERS & NAVY ===
    # --- Israeli Drones, Armed UCAVs & Loitering Munitions (11 units) ---
    CustomUnit(
        13913, 13535, "IAI Searcher II Recon UAV", 92, 120, "I",
        tech1=2615, ug_to=13915,
        stealth_add=10, ecm=1,
        description="Second-generation IAI tactical reconnaissance drone providing extended-endurance day/night battlefield surveillance.",
    ),
    CustomUnit(
        13914, 13547, "Elbit Hermes 450 'Zik' Armed UAV", 98, 135, "I",
        tech1=2640, tech2=2619, ug_to=13915,
        soft_mult=1.20, hard_mult=1.25, stealth_add=10, ecm=1,
        description="Backbone of IAF tactical drone squadrons, performing persistent ISTAR and precision Mikholit strike missions.",
    ),
    CustomUnit(
        13915, 13552, "Elbit Hermes 900 'Kochav' MALE UCAV", 112, 145, "I",
        tech1=2641, ug_to=10876,
        soft_mult=1.25, hard_mult=1.25, move_range_mult=1.20, stealth_add=12, ecm=1,
        description="Medium-altitude long-endurance unmanned aircraft carrying synthetic-aperture radar, SIGINT pods, and precision weapons.",
    ),
    CustomUnit(
        10876, 10851, "IAI Eitan (Heron TP) Strategic Armed UCAV", 110, 145, "I",
        tech1=2641, tech2=2639,
        soft_mult=1.25, hard_mult=1.30, fort_mult=1.25, move_range_mult=1.35,
        stealth_add=10, ecm=1, standoff=1,
        description="Satellite-guided heavy strategic drone operated by 210 Squadron for ultra-long-range reconnaissance and deep strike.",
    ),
    CustomUnit(
        13916, 13537, "IAI Heron TP Strategic HALE Recon", 110, 145, "I",
        tech1=2641, tech2=2648,
        move_range_mult=1.25, stealth_add=12, ecm=1,
        description="High-altitude Heron TP strategic ISR configuration fitted with conformal long-range optical and radar payloads.",
    ),
    CustomUnit(
        12861, 12911, "IAI 'Loyal Wingman' Stealth Combat UCAV", 128, 150, "I",
        tech1=2644, tech2=2651,
        air_mult=1.20, soft_mult=1.25, hard_mult=1.30,
        stealth_add=15, ecm=1, standoff=1, air_refuel=1,
        description="Next-generation low-observable autonomous wingman operating alongside F-35I Adir formations in denied airspace.",
    ),
    CustomUnit(
        13917, 13998, "IAI Harpy Anti-Radiation Loitering Drone", 91, 130, "I",
        tech1=2640, tech2=2638, ug_to=8994,
        hard_mult=1.25, fort_mult=1.25, cost_mult=0.80, stealth_add=15,
        ecm=1, guided_mis=1,
        description="Fire-and-forget SEAD loitering weapon homing autonomously on hostile surface-to-air radar emissions.",
    ),
    CustomUnit(
        8994, 8696, "IAI Harop Long-Range Loitering Munition", 109, 145, "I",
        tech1=2640, tech2=2649,
        hard_mult=1.30, fort_mult=1.30, range_add=6, stealth_add=15,
        standoff=1, guided_mis=1,
        description="Electro-optically guided man-in-the-loop loitering munition hunting mobile SAM batteries and time-sensitive targets.",
    ),
    CustomUnit(
        8995, 8696, "Mini-Harpy / Hero-400 Loitering Swarm", 120, 145, "I",
        tech1=2643,
        soft_mult=1.15, hard_mult=1.20, cost_mult=0.65, days_mult=0.70, stealth_add=18,
        guided_mis=1,
        description="Recoverable dual-seeker electric loitering munition capable of precision vertical dives in dense urban terrain.",
    ),
    CustomUnit(
        8996, 8696, "UVision Hero-120 Tactical Anti-Armor Drone", 118, 145, "I",
        tech1=2640, tech2=2628,
        hard_mult=1.25, cost_mult=0.55, days_mult=0.65, stealth_add=15,
        guided_mis=1,
        description="Canister-launched mid-range tactical loitering munition empowering infantry and special forces with organic anti-tank strike.",
    ),
    CustomUnit(
        13918, 13534, "Elbit Skylark Micro-Drone Swarm (IDF)", 123, 145, "I",
        tech1=2643, tech2=2649,
        cost_mult=0.50, days_mult=0.60, stealth_add=20, ecm=1,
        description="Networked battalion micro-UAV swarm streaming real-time AI-tagged coordinates and Counter-UAS cueing.",
    ),

    # --- Israeli Advanced Air Force, Tankers, AWACS, ELINT & Standoff Missiles (14 units) ---
    CustomUnit(
        14863, 14051, "C-47 Dakota 'Dakota' Transport (IAF)", 48, 85, "I",
        tech1=2602, ug_to=14864, airdrop=1,
        description="Resilient twin-engine transport flying Negev supply bridges in 1948 and the 1956 Mitla Pass paratroop drop.",
    ),
    CustomUnit(
        14864, 14198, "Nord 2501 Noratlas 'Anak' (IAF)", 55, 78, "I",
        tech1=2636, ug_to=14865, cost_mult=0.80, airdrop=1,
        description="French twin-boom military cargo transport forming the IAF's heavy paratroop drop fleet through 1967.",
    ),
    CustomUnit(
        14865, 14199, "C-130H/J 'Karnaf / Shimshon' Airlifter (IAF)", 71, 145, "I",
        tech1=2636,
        def_mult=1.15, move_range_mult=1.15, ecm=1, airdrop=1, air_refuel=1,
        description="Legendary four-engine tactical airlifter of Operation Entebbe and Operation Solomon special airlift missions.",
    ),
    CustomUnit(
        14866, 14928, "IAI B707 'Re'em' Aerial Tanker (IAF)", 76, 130, "I",
        tech1=2637, ug_to=14867, move_range_mult=1.15, ecm=1, air_tanker=1,
        description="Boeing 707 converted by IAI with flying booms to refuel F-15 and F-16 strike packages across the Middle East.",
    ),
    CustomUnit(
        14867, 14925, "KC-46A Pegasus Strategic Tanker (IAF)", 125, 150, "I",
        tech1=2637, tech2=2651,
        def_mult=1.20, move_range_mult=1.20, ecm=1, air_tanker=1, air_refuel=1,
        description="Next-generation widebody boom-and-drogue tanker extending IAF long-range projection against distant hardened targets.",
    ),
    CustomUnit(
        13919, 13235, "E-2C Hawkeye 'Daya' AWACS (IAF)", 78, 105, "I",
        tech1=2638, tech2=2647, ug_to=13920,
        def_mult=1.10, ecm=1,
        description="IAF airborne early warning command post that orchestrated the 82-0 air combat sweep in 1982.",
    ),
    CustomUnit(
        13920, 13245, "G550 'Eitam' CAEW Airborne Radar (IAF)", 108, 145, "I",
        tech1=2648, tech2=2649,
        def_mult=1.20, move_range_mult=1.20, stealth_add=8, ecm=1,
        description="Gulfstream G550 integrated with Elta conformal AESA phased-array panels for 360-degree battle management.",
    ),
    CustomUnit(
        13921, 13218, "G550 'Shavit / Oron' SIGINT-ELINT (IAF)", 105, 145, "I",
        tech1=2647, tech2=2648,
        def_mult=1.15, move_range_mult=1.25, stealth_add=10, ecm=1,
        description="Nachshon strategic signals-intelligence and multi-sensor AI reconnaissance aircraft of 122 Squadron.",
    ),
    CustomUnit(
        11860, 11119, "F-15I 'Ra'am' Deep-Strike Fighter (IAF)", 98, 140, "I",
        tech1=2637, tech2=2618, ug_to=11861,
        air_mult=1.15, soft_mult=1.20, hard_mult=1.20, fort_mult=1.25,
        move_range_mult=1.15, initiative_add=2, ecm=1, air_refuel=1, standoff=1,
        description="Israeli twin-seat Thunder strike Eagle carrying heavy conformal fuel tanks and indigenous standoff bombs.",
    ),
    CustomUnit(
        11861, 11119, "F-15IA 'Ra'am EX' Heavy Strike (IAF)", 126, 150, "I",
        tech1=2642, tech2=2651,
        air_mult=1.25, soft_mult=1.30, hard_mult=1.30, fort_mult=1.35, def_mult=1.20,
        move_range_mult=1.20, stealth_add=10, initiative_add=3,
        ecm=1, air_refuel=1, standoff=1,
        description="AESA-equipped Israeli Eagle II deep-strike variant optimized for heavy supersonic standoff payloads.",
    ),
    CustomUnit(
        8997, 8696, "IMI Delilah Standoff Cruise Missile", 95, 135, "I",
        tech1=2638, tech2=2619, ug_to=8998,
        hard_mult=1.25, fort_mult=1.30, range_add=8, stealth_add=12,
        standoff=1, guided_mis=1,
        description="Air-launched loitering cruise missile capable of re-attacking mobile high-value air defense targets.",
    ),
    CustomUnit(
        8998, 8674, "Rampage / Air LORA Supersonic Standoff", 119, 145, "I",
        tech1=2642,
        hard_mult=1.35, fort_mult=1.40, range_add=10, stealth_add=15,
        standoff=1, guided_mis=1,
        description="Air-launched supersonic standoff ballistic munition penetrating deep-buried bunkers from outside SAM range.",
    ),
    CustomUnit(
        8999, 8674, "IAI LORA Precision Tactical Ballistic", 118, 145, "I",
        tech1=2642, tech2=2649,
        hard_mult=1.30, fort_mult=1.35, range_add=8, standoff=1, guided_mis=1,
        description="Containerized road-mobile and shipborne quasi-ballistic missile striking strategic targets within 400 km.",
    ),
    CustomUnit(
        9000, 8026, "Jericho III Strategic ICBM (IDF)", 111, 150, "I",
        tech1=2645,
        hard_mult=1.35, fort_mult=1.40, range_add=20, strat_nuke=1, guided_mis=1,
        description="Solid-fuel three-stage intercontinental strategic deterrent guaranteeing second-strike reach.",
    ),

    # --- Israeli Air Defense, Lasers, Combat Engineers & Next-Gen Ground (14 units) ---
    CustomUnit(
        5863, 5205, "Bofors 40mm / Hispano AA Battery (IDF)", 48, 72, "I",
        tech1=2603, ug_to=5866, cost_mult=0.80,
        description="Early Israeli anti-aircraft artillery protecting Tel Aviv, Haifa refineries, and field airbases.",
    ),
    CustomUnit(
        5864, 5606, "MIM-23 Hawk 'Yahalom' SAM (IDF)", 65, 114, "I",
        tech1=2627, ug_to=5867, air_mult=1.15, air_range_add=2, ecm=1,
        description="Upgraded Israeli medium-range surface-to-air missile battery with optical tracking and ECCM hardening.",
    ),
    CustomUnit(
        5865, 5401, "M730 Chaparral 'Drakon' SAM (IDF)", 74, 103, "I",
        tech1=2627, ug_to=5867, air_mult=1.10,
        description="Self-propelled tracked infrared SAM carrier defending advancing IDF armored divisions.",
    ),
    CustomUnit(
        5866, 5322, "Machbet Vulcan-Stinger SPAA (IDF)", 98, 125, "I",
        tech1=2627, tech2=2619, ug_to=5868, air_mult=1.20, soft_mult=1.10,
        description="Israeli-upgraded Hovet pairing 20mm Gatling firepower with 4-round Stinger pods and radar C2 link.",
    ),
    CustomUnit(
        5867, 5443, "David's Sling & Barak-MX SAM (IDF)", 116, 145, "I",
        tech1=2631,
        def_mult=1.20, initiative_add=1, spot1_override=100,
        low_air_override=13.5, mid_air_override=17.5, high_air_override=9.5,
        air_range_override=110, combat_time_override=8, supply_cap_override=35,
        ecm=1, guided_mis=1,
        description="Medium-to-long-range Stunner and Barak interceptors engaging cruise missiles, heavy rockets, and tactical ballistic threats.",
    ),
    CustomUnit(
        5868, 5380, "Iron Beam 'Magen Or' High-Energy Laser", 125, 150, "I",
        tech1=2633,
        def_mult=1.25, cost_mult=0.70, initiative_add=3, spot1_override=100,
        low_air_override=22.0, mid_air_override=12.5, high_air_override=0,
        air_range_override=25, combat_time_override=60, supply_cap_override=200,
        ecm=1,
        description="100kW-class Rafael directed-energy laser system vaporizing short-range rockets, mortars, and UAV swarms at minimal cost per shot.",
    ),
    CustomUnit(
        5869, 5697, "Arrow 4 Hypersonic Interceptor (IDF)", 128, 150, "I",
        tech1=2634,
        def_mult=1.25, initiative_add=5, spot1_override=160,
        low_air_override=4.0, mid_air_override=19.5, high_air_override=25.0,
        air_range_override=250, combat_time_override=8, supply_cap_override=36,
        ecm=1, guided_mis=1,
        description="Advanced endo-exo atmospheric interceptor engineered to track maneuvering hypersonic glide threats.",
    ),
    CustomUnit(
        6860, 6070, "Armored Caterpillar D9R 'Doobi' Bulldozer", 75, 145, "I",
        tech1=2626, ug_to=6862,
        fort_mult=1.50, def_mult=1.40, cost_mult=0.75,
        engineering=1, ug_demol=1,
        description="Iconic slat-armored IDF combat bulldozer clearing IEDs, breaching ramparts, and demolishing fortified strongpoints.",
    ),
    CustomUnit(
        6861, 6012, "Puma Heavy Combat Engineering APC", 91, 135, "I",
        tech1=2626, tech2=2629, ug_to=6862,
        fort_mult=1.30, def_mult=1.35,
        engineering=1, ug_demol=1, bridge_build=1,
        description="Centurion-chassis combat engineering carrier equipping IDF sappers for mine-breaching and Carpet fuel-air clearing.",
    ),
    CustomUnit(
        6862, 6013, "Namer CEV Heavy Engineering & Bridging", 116, 145, "I",
        tech1=2629, tech2=2630,
        fort_mult=1.40, def_mult=1.45,
        engineering=1, ug_demol=1, bridge_build=1, river_xing=1,
        description="Merkava-derived Namer combat engineering vehicle fitted with Trophy APS, dozer blades, and modular assault bridges.",
    ),
    CustomUnit(
        1861, 1360, "Sayeret Recon / Maglan ATGM Team", 86, 140, "I",
        tech1=2628, tech2=2646, ug_to=1862,
        hard_mult=1.35, stealth_add=18, initiative_add=2, standoff=1,
        description="Commando reconnaissance and Spike-guided anti-tank hunter teams operating behind enemy armored spearheads.",
    ),
    CustomUnit(
        2871, 2580, "Merkava Mk IVm 'Windbreaker' Trophy", 111, 140, "I",
        tech1=2630, tech2=2649, ug_to=2872,
        hard_mult=1.15, def_mult=1.30, initiative_add=2, ecm=1,
        description="Combat-proven Merkava Mk IV fitted with Rafael Trophy Active Protection System defeating RPGs and Kornet ATGMs.",
    ),
    CustomUnit(
        2872, 2580, "Merkava Mk V 'Barak' AI Battle Tank", 124, 150, "I",
        tech1=2632, tech2=2651,
        soft_mult=1.20, hard_mult=1.25, def_mult=1.40, initiative_add=3, ecm=1,
        description="Fifth-generation Israeli MBT integrating Iron Vision 360-degree AR helmets, Trophy APS, and AI target acquisition.",
    ),
    CustomUnit(
        1862, 681, "Carmel Autonomous Robotic Combat AFV", 127, 150, "I",
        tech1=2632, tech2=2643,
        soft_mult=1.25, hard_mult=1.30, def_mult=1.25, stealth_add=12, initiative_add=3, ecm=1,
        description="Lightweight networked combat demonstrator pairing two-crew AI automation with unmanned wingman UGVs and loitering drones.",
    ),

    # --- Israeli Navy & Maritime Special Operations (8 units) ---
    CustomUnit(
        18861, 17126, "INS Eilat (K-40 Z-Class Destroyer)", 56, 72, "I",
        tech1=2635, ug_to=18862, nav_mult=1.10, def_mult=1.05,
        description="Ex-Royal Navy Z-class destroyer serving as Israel's Cold War flagship before inspiring indigenous missile boats.",
    ),
    CustomUnit(
        15911, 15192, "INS Tanin / Dakar S/T-Class Submarine", 59, 78, "I",
        tech1=2635, ug_to=15910, nav_mult=1.10, stealth_add=8,
        description="First generation of Israeli Navy submarines conducting covert coastal reconnaissance and Shayetet 13 insertions.",
    ),
    CustomUnit(
        15912, 15421, "Dakar-Class AIP Strategic Submarine", 128, 150, "I",
        tech1=2635, tech2=2645,
        nav_mult=1.30, fort_mult=1.30, def_mult=1.25, stealth_add=15, ecm=1, standoff=1,
        description="Air-independent propulsion next-generation submarine carrying deep-strike cruise missiles and special ops lock-out trunks.",
    ),
    CustomUnit(
        19866, 19497, "Sa'ar 2 Gabriel Missile Boat", 68, 94, "I",
        tech1=2611, tech2=2635, ug_to=19865, nav_mult=1.05, cost_mult=0.80,
        description="Refitted French-built fast attack craft armed with sea-skimming Gabriel missiles and Elta electronic countermeasures.",
    ),
    CustomUnit(
        19867, 19655, "Shaldag / Super Dvora Fast Patrol", 89, 140, "I",
        tech1=2635, tech2=2652, speed_mult=1.15, nav_mult=1.15, cost_mult=0.85,
        description="High-speed coastal interceptor craft guarding Israeli ports, gas platforms, and Red Sea approaches.",
    ),
    CustomUnit(
        18862, 18390, "Sa'ar 5 Eilat-Class Stealth Corvette", 94, 135, "I",
        tech1=2635, tech2=2648, ug_to=18863,
        nav_mult=1.20, air_mult=1.20, stealth_add=12, ecm=1,
        description="Flagship stealth corvettes with helicopter decks, Harpoon/Gabriel missiles, and Barak point-defense systems.",
    ),
    CustomUnit(
        18863, 18480, "Sa'ar 6 'Magen' C-Dome Corvette", 121, 150, "I",
        tech1=2631, tech2=2635,
        nav_mult=1.25, def_mult=1.25, stealth_add=15, spot1_override=100,
        low_air_override=18.5, mid_air_override=13.0, high_air_override=4.0,
        air_range_override=65, ecm=1, guided_mis=1,
        description="Heavy AESA-equipped air-defense corvette fielding Naval Iron Dome (C-Dome) and Barak-8 to guard Tamar & Leviathan gas rigs.",
    ),
    CustomUnit(
        885, 358, "Shayetet 13 Naval Commandos (IDF)", 50, 145, "I",
        tech1=2635,
        soft_mult=1.25, fort_mult=1.25, nav_mult=1.20,
        stealth_add=18, initiative_add=3, amphibious=1, ug_demol=1,
        description="Elite maritime special forces famed for Green Island, Alexandria harbor, Karine A, and covert coastal operations.",
    ),

    # === v4 REGIONAL ADVERSARY CONVENTIONAL & ASYMMETRIC UNITS (30 units) ===
    # --- Transjordan / Jordan (3 units, tech1=2662) ---
    CustomUnit(
        886, 9, "Arab Legion Mechanized Regiment", 47, 68, "Z",
        tech1=2662, soft_mult=1.15, def_mult=1.20, initiative_add=1,
        description="British-officered elite motorized regiments of Transjordan defending Latrun and East Jerusalem in 1948.",
    ),
    CustomUnit(
        1863, 1022, "Arab Legion Marmon-Herrington Armored Car", 47, 62, "Z",
        tech1=2662, soft_mult=1.10, def_mult=1.10,
        description="Fast wheeled reconnaissance and fire-support cars spearheading Jordan's 1948 Arab Legion columns.",
    ),
    CustomUnit(
        2873, 2209, "Jordanian Tariq / Khalid Centurion MBT", 78, 115, "Z",
        tech1=2662, tech2=1750, hard_mult=1.20, def_mult=1.20,
        description="Desert-upgraded Royal Jordanian Armoured Corps Centurion variants with laser rangefinders and improved packs.",
    ),

    # --- Egypt (5 units, tech1=2663 / 2664) ---
    CustomUnit(
        887, 358, "Egyptian El-Sa'ka Special Forces", 55, 140, "Z",
        tech1=2664, soft_mult=1.15, stealth_add=10, initiative_add=1,
        amphibious=1, airdrop=1,
        description="Thunderbolt commando battalions conducting helicopter-borne ambushes along Sinai mountain passes.",
    ),
    CustomUnit(
        6863, 6010, "Egyptian Suez Crossing Bridge Engineers", 71, 125, "Z",
        tech1=2664, def_mult=1.15, cost_mult=0.90,
        engineering=1, bridge_build=1, river_xing=1, amphibious=1,
        description="PMP pontoon bridge and high-pressure water-pump engineers built to breach the Bar Lev sand wall.",
    ),
    CustomUnit(
        2874, 2210, "Egyptian Ramses II Upgraded MBT", 87, 125, "Z",
        tech1=2664, tech2=1750, hard_mult=1.20, def_mult=1.15,
        description="T-54 hull rebuilt with Western 105mm M68 gun, diesel engine, and stabilized fire-control electronics.",
    ),
    CustomUnit(
        9518, 9156, "Helwan HA-300 Mach-2 Fighter (Egypt)", 64, 82, "Z",
        tech1=2663, air_mult=1.15, speed_mult=1.05,
        description="Egypt's indigenous supersonic delta-wing lightweight interceptor designed by Willy Messerschmitt at Helwan.",
    ),
    CustomUnit(
        19868, 19473, "Egyptian Komar / Osa Styx Missile Boat", 62, 95, "Z",
        tech1=2664, nav_mult=1.25, cost_mult=0.80, guided_mis=1,
        description="Fast Soviet missile boats that sank INS Eilat off Port Said in 1967, ushering in the anti-ship missile era.",
    ),

    # --- Syria (4 units, tech1=2665) ---
    CustomUnit(
        888, 2, "Syrian Golan Fortified Infantry", 58, 125, "Z",
        tech1=2665, def_mult=1.20, cost_mult=0.85,
        description="Entrenched Syrian frontier brigades guarding reinforced Golan pillboxes and Purple Line approaches.",
    ),
    CustomUnit(
        2875, 2230, "Syrian Republican Guard T-72M1", 80, 130, "Z",
        tech1=2665, hard_mult=1.15, def_mult=1.15,
        description="Heavy Damascus-based armored divisions fielded in the 1982 Bekaa Valley clashes with composite glacis armor.",
    ),
    CustomUnit(
        3862, 3449, "Syrian Kornet-E Anti-Tank Team", 98, 135, "Z",
        tech1=2665, hard_mult=1.25, stealth_add=10, guided_mis=1,
        description="Laser-beam-riding tandem-HEAT anti-armor squads capable of threatening heavy armored thrusts.",
    ),
    CustomUnit(
        4879, 4602, "Syrian Scud-C / Fateh-110 Battery", 92, 135, "Z",
        tech1=2665, tech2=1778, fort_mult=1.25, range_add=6, standoff=1,
        description="Long-range mobile solid- and liquid-fuel tactical ballistic missiles covering northern airbases and ports.",
    ),

    # --- Iraq (2 units, regions="q", tech1=2666) ---
    CustomUnit(
        2876, 2230, "Iraqi T-72 'Lion of Babylon' (Asad Babil)", 88, 115, "q",
        tech1=2666, cost_mult=0.85, days_mult=0.85,
        description="Iraqi domestically assembled T-72M1 main battle tank fielded by Republican Guard divisions.",
    ),
    CustomUnit(
        9001, 8555, "Iraqi Al-Hussein Extended-Range Scud", 88, 110, "q",
        tech1=2666, fort_mult=1.25, range_add=10, standoff=1,
        description="Extended-fuselage Class 8 Mid-Air ballistic Scud fired from western Iraq toward Tel Aviv and Haifa during 1991.",
    ),

    # --- Palestine & Lebanon Asymmetric Threats (8 units, regions="Z") ---
    CustomUnit(
        894, 135, "Fedayeen Cross-Border Raiding Unit", 54, 95, "Z",
        tech1=2667, cost_mult=0.65, days_mult=0.65, stealth_add=12,
        description="Irregular cross-border infiltration squads staging night raids and mining border supply roads.",
    ),
    CustomUnit(
        895, 135, "Subterranean Tunnel Commando Cell", 108, 145, "Z",
        tech1=2668, soft_mult=1.15, def_mult=1.35, cost_mult=0.65, stealth_add=22,
        ug_demol=1,
        description="Deep-bunker and metro-tunnel ambush teams armed with tandem RPGs and concealed IEDs in dense urban rubble.",
    ),
    CustomUnit(
        896, 358, "Radwan Special Assault Unit (Lebanon)", 112, 145, "Z",
        tech1=2670, soft_mult=1.20, hard_mult=1.15, def_mult=1.20,
        stealth_add=18, initiative_add=2,
        description="Hardened northern cross-border assault detachments trained for anti-tank ambushes and ATGM saturation.",
    ),
    CustomUnit(
        4881, 4478, "Qassam / Grad Rocket Launch Cell", 101, 145, "Z",
        tech1=2667, soft_mult=0.80, fort_mult=0.85, cost_mult=0.40, days_mult=0.45,
        stealth_add=15,
        description="Concealed burrowed rocket pits and mobile pickups firing salvoes toward southern Israeli towns.",
    ),
    CustomUnit(
        4883, 4478, "Fajr-5 / Katyusha Heavy Rocket Battery", 96, 145, "Z",
        tech1=2669, soft_mult=1.05, fort_mult=1.10, range_add=3,
        cost_mult=0.55, days_mult=0.60, stealth_add=12,
        description="Long-range 122mm-333mm artillery rockets fired from concealed Southern Lebanon valley bunkers.",
    ),
    CustomUnit(
        4885, 4478, "Burkan Short-Range Heavy Siege Rocket", 116, 145, "Z",
        tech1=2670, soft_mult=1.25, fort_mult=1.45, cost_mult=0.55, days_mult=0.60,
        stealth_add=10,
        description="Close-range improvised heavy-warhead rocket carrying hundreds of kilograms of high explosives against border outposts.",
    ),
    CustomUnit(
        3863, 3449, "Kornet-EM Anti-Armor Ambush Team", 106, 145, "Z",
        tech1=2669, hard_mult=1.30, cost_mult=0.65, stealth_add=20, guided_mis=1,
        description="Long-range tandem ATGM ambushers pairing dual-missile fire with optical concealment to defeat armored columns.",
    ),
    CustomUnit(
        9002, 8696, "Ababil / Mirsad One-Way Attack Drone", 106, 145, "Z",
        tech1=2670, soft_mult=0.90, hard_mult=0.95, cost_mult=0.45, days_mult=0.50,
        stealth_add=15, guided_mis=1,
        description="Low-flying propeller loitering drone hugging northern mountain ridges to evade conventional radar.",
    ),

    # --- Iran ("i") & Yemen ("Z") Asymmetric Drone & Ballistic Power Projection (8 units) ---
    CustomUnit(
        897, 358, "IRGC Quds Force Expeditionary Commandos", 84, 145, "i",
        tech1=2671, soft_mult=1.15, def_mult=1.15, stealth_add=15, initiative_add=1,
        amphibious=1,
        description="Overseas special operations branch training, advising, and leading proxy militias across Syria, Lebanon, Iraq, and Yemen.",
    ),
    CustomUnit(
        13922, 13535, "Iranian Mohajer-6 Armed Tactical UAV", 118, 145, "i",
        tech1=2673, soft_mult=1.10, hard_mult=1.15, cost_mult=0.65, days_mult=0.70,
        stealth_add=10,
        description="Tactical ISTAR and Qaem precision-guided bomb drone deployed by IRGC aerospace and regional allies.",
    ),
    CustomUnit(
        10877, 10851, "Iranian Karrar / Shahed-129 Strike UCAV", 114, 145, "i",
        tech1=2673, soft_mult=1.10, hard_mult=1.15, cost_mult=0.65, days_mult=0.70,
        move_range_mult=1.15,
        description="Long-endurance unmanned combat aircraft carrying Sadid smart munitions across contested borders.",
    ),
    CustomUnit(
        9050, 8696, "Shahed-136 One-Way Loitering Swarm", 121, 145, "i",
        tech1=2673, soft_mult=0.95, fort_mult=1.10, cost_mult=0.35, days_mult=0.40,
        range_add=10, stealth_add=15, standoff=1, guided_mis=1,
        description="Mass-produced delta-wing kamikaze drone launched in salvoes of dozens to exhaust enemy SAM interceptors.",
    ),
    CustomUnit(
        9058, 8696, "Shahed-238 Jet-Powered Attack Drone", 124, 145, "i",
        tech1=2674, hard_mult=1.15, fort_mult=1.20, speed_mult=1.40,
        cost_mult=0.55, days_mult=0.55, range_add=10, stealth_add=18,
        standoff=1, guided_mis=1,
        description="Turbojet-powered evolution of the Shahed family cutting defender reaction time with high subsonic dive speed.",
    ),
    CustomUnit(
        9059, 8674, "Shahab-3 / Emad Medium-Range Ballistic", 103, 145, "i",
        tech1=2672, hard_mult=1.20, fort_mult=1.30, range_add=12,
        target_type_override=4, standoff=1, guided_mis=1,
        description="Mobile Mid-Air medium-range ballistic missile forming Iran's long-range strategic strike umbrella across the Levant.",
    ),
    CustomUnit(
        9060, 8674, "Fattah-1 Hypersonic Ballistic Missile", 124, 150, "i",
        tech1=2674, hard_mult=1.35, fort_mult=1.40, speed_mult=1.35,
        range_add=14, stealth_add=15, target_type_override=5, standoff=1, guided_mis=1,
        description="High-Air maneuverable hypersonic MRBM designed to challenge upper-tier exo-atmospheric missile shields.",
    ),
    CustomUnit(
        9063, 8674, "Red Sea Anti-Ship Drone & Ballistic Battery", 118, 145, "Z",
        tech1=2675, nav_mult=1.45, fort_mult=1.10, cost_mult=0.55,
        range_add=8, stealth_add=12, standoff=1, guided_mis=1,
        description="Mobile coastal battery firing Asef anti-ship ballistic missiles and Samad drones to threaten Red Sea shipping.",
    ),

    # === v5 MOSSAD, SHABAK & UNIT 8200 ESPIONAGE FACILITIES & CLANDESTINE UNITS ===
    CustomUnit(
        21905, 21101, "Mossad HaMidrasha Headquarters (Glilot)", 49, None, "I",
        tech1=2646, cost_mult=0.90, days_mult=0.85, def_mult=1.25,
        spot1_override=46, build_cap_override=85,
        description="Israel's national intelligence academy and operations center at Glilot training and deploying foreign intelligence officers.",
    ),
    CustomUnit(
        21906, 21104, "Shabak (Shin Bet) Security Directorate", 49, None, "I",
        tech1=2676, cost_mult=0.80, days_mult=0.80, def_mult=1.35,
        spot1_override=31,
        description="Fortified General Security Service district bureau hardening Israeli cities, bases, and research labs against hostile infiltration.",
    ),
    CustomUnit(
        21907, 21101, "Unit 8200 SIGINT & Cyber Complex", 68, None, "I",
        tech1=2647, cost_mult=1.05, days_mult=0.90, def_mult=1.30,
        spot1_override=44, build_cap_override=70, ecm=1,
        description="High-security signals intelligence and offensive cyber center intercepting encrypted communications and recruiting cyber specialists.",
    ),
    CustomUnit(
        898, 500, "Mossad Kidon / Caesarea Direct-Action Cell", 62, 150, "I",
        tech1=2677, soft_mult=1.25, fort_mult=1.40, def_mult=1.20,
        initiative_add=3, stealth_override=215, spot1_override=31,
        amphibious=1, airdrop=1, ug_demol=1, ecm=1,
        description="Ultra-clandestine Mossad Caesarea and Kidon strike teams conducting deep-penetration sabotage and covert elimination abroad.",
    ),
    CustomUnit(
        924, 500, "Shabak / Yamam Counter-Terror Unit", 52, 150, "I",
        tech1=2676, soft_mult=1.35, def_mult=1.35, speed_mult=1.10,
        initiative_add=3, stealth_override=165, spot1_override=31,
        description="Elite domestic counter-terrorism, hostage rescue, and counter-espionage interception force.",
    ),
    CustomUnit(
        925, 764, "Duvdevan (Unit 217) Mistaravim Undercover", 86, 150, "I",
        tech1=2678, soft_mult=1.25, def_mult=1.25,
        initiative_add=3, stealth_override=205, spot1_override=36, ug_demol=1,
        description="Undercover Mistaravim operators blending into hostile urban sectors to capture high-value targets in coordination with Shabak.",
    ),
    CustomUnit(
        1864, 1360, "Unit 504 HUMINT Border Recon Team", 54, 145, "I",
        tech1=2646, cost_mult=0.80,
        initiative_add=2, stealth_override=150, spot1_override=41,
        description="Military Intelligence human-source officers managing cross-border scouts and real-time tactical agent networks.",
    ),
    CustomUnit(
        1865, 1360, "Unit 8200 Mobile SIGINT / Cyber-EW Vehicle", 82, 150, "I",
        tech1=2647, tech2=2650, def_mult=1.15,
        initiative_add=2, stealth_override=135, spot1_override=46, ecm=1,
        description="Mobile direction-finding, tactical cyber-injection, and electronic jamming platform supporting frontline forces.",
    ),
    CustomUnit(
        9519, 9156, "Captured '007' MiG-21F-13 (Operation Diamond)", 66, 74, "I",
        tech1=2646, air_mult=1.15, initiative_add=2, cost_mult=1.20,
        description="Iraqi MiG-21 fighter flown to Israel by defector Munir Redfa in 1966, enabling IAF test pilots to master Soviet delta performance.",
    ),

    # === v6 LAYERED ANTI-MISSILE FIXED FACILITIES & INTERCEPTABLE SALVOS ===
    CustomUnit(
        21908, 21224, "EL/M-2080 'Green Pine' ABM Radar", 98, None, "I",
        tech1=2620, tech2=2648, cost_mult=0.85, days_mult=0.85, def_mult=1.25,
        spot1_override=225,
        description="Long-range phased-array ballistic missile early-warning and fire-control radar scanning 225 km out for Iron Dome and Arrow batteries.",
    ),
    CustomUnit(
        21909, 21221, "Iron Dome Fixed C-RAM City Shield", 111, None, "I",
        tech1=2621, cost_mult=0.85, days_mult=0.85, def_mult=1.20,
        initiative_add=6, spot1_override=100,
        low_air_override=30.0, mid_air_override=16.0, high_air_override=3.0,
        air_range_override=75, combat_time_override=16, supply_cap_override=1200, ecm=1,
        description="Fixed hardened Iron Dome missile-interception dome protecting Israeli metropolitan and industrial hubs from rockets and drone swarms.",
    ),
    CustomUnit(
        21910, 21223, "Iron Beam 'Magen Or' Fixed Laser Dome", 125, None, "I",
        tech1=2633, cost_mult=0.80, days_mult=0.80, def_mult=1.25,
        initiative_add=7, spot1_override=100,
        low_air_override=36.0, mid_air_override=22.0, high_air_override=4.0,
        air_range_override=60, combat_time_override=40, supply_cap_override=2400, ecm=1,
        description="Grid-powered high-energy directed-energy laser shield providing near-continuous interception against massed rockets and drones.",
    ),
    CustomUnit(
        21911, 21221, "Arrow 3/4 Fixed Exo-Atmospheric ABM Complex", 117, None, "I",
        tech1=2620, tech2=2631, cost_mult=1.15, def_mult=1.30,
        initiative_add=5, spot1_override=160,
        low_air_override=4.0, mid_air_override=28.0, high_air_override=34.0,
        air_range_override=240, combat_time_override=12, supply_cap_override=960, ecm=1,
        description="Permanent strategic upper-tier ballistic missile defense base intercepting high-altitude MRBMs and hypersonic warheads.",
    ),
    CustomUnit(
        8851, 8555, "Syrian Scud-C / Fateh-110 Ballistic Salvo", 92, 135, "Z",
        tech1=2665, tech2=1778, fort_mult=1.20, range_add=6, standoff=1,
        description="True flying Mid-Air ballistic missile salvo fielded by Syria and allies, interceptable by David's Sling and Arrow.",
    ),
    CustomUnit(
        8852, 8696, "Qassam / Grad Interceptable Rocket Salvo", 101, 145, "Z",
        tech1=2667, soft_mult=0.75, fort_mult=0.75, cost_mult=0.25, days_mult=0.30,
        stealth_override=75,
        description="Low-altitude rocket salvo fired in waves toward southern towns and physically interceptable by Iron Dome and Iron Beam.",
    ),
    CustomUnit(
        8853, 8674, "Fajr-5 / Burkan Long-Range Rocket Salvo", 106, 145, "Z",
        tech1=2670, soft_mult=1.05, fort_mult=1.25, cost_mult=0.45, days_mult=0.50,
        stealth_override=85,
        description="Heavy northern long-range rocket munition targeting Haifa and central Israel, engaging Iron Dome and David's Sling.",
    ),
]


def _scale_num(val: str, mult: float) -> str:
    if not val or val == "0":
        return val
    try:
        num = float(val)
    except ValueError:
        return val
    scaled = num * mult
    if "." in val:
        return f"{scaled:.3f}".rstrip("0").rstrip(".")
    return str(max(1, int(round(scaled))))


def build_unit_files() -> Tuple[str, str]:
    """Return (Israel1948.UNIT text, UNITSTEXT localization rows)."""
    templates = load_vanilla_unit_templates()
    valid_meshes = load_valid_mesh_picnums()
    valid_techs = set(load_vanilla_ttrx().keys()) | {t.tech_id for t in ISRAELI_TECHS}
    custom_unit_ids = {u.unit_id for u in ISRAELI_UNITS}
    all_unit_ids = set(templates.keys()) | custom_unit_ids
    cfg = load_mod_config()
    shield_mult = SHIELD_MODE_MULTS.get(str(cfg.get("missile_shield_mode", "realistic")), 1.0)
    shield_unit_ids = {5860, 5861, 5867, 5868, 5869, 18863, 21909, 21910, 21911}

    lines = [
        "// Equipment data - Israel 1948 Custom Units",
        "// SR5ID, ModelCode+EquipName, ClassNum, PicNum, (YearAvail - 1900), (OutOfProd - 1900), `market availability`, TargetType, MoveType, Initiative, StealthStr, CarrierCapacity, Regions, NumSquadInBatt, Crew, UGTo, ReplaceBy, RefitTo, AbandonTo, Speed, MisislePtsCapacity, SpotType1, SpotType2, TechReq1, TechReq2, DaysToBuild, Cost, IGCost, URCost, Weight, SupplyLevel, TransportCap, MoveRange, TurretArc, FuelCap, CombatTime, SupplyCap, SoftAttack, HardAttack, FortAttack, LowAirAttack, MidAirAttack, HighAirAttack, NavalSurfaceAttack, NavalSubAttack, CloseCombatAttack, GroundDefense, TacAirDefense, IndirectDefense, CloseDefense, GroundAttRange, AirAttRange, SurfaceAttRange, SubAttRange, UPGRADEUnit, MISSILEUnit, IndirectFlag, BalisticArt, NBCProt, TurretRot, LimitedFiringArc, TurretImmed, LongDeckCarrier, HeliCarrier, DirectDef, ECMEquipped, NoEffLossMove, FTL, Survey, RiverXing, Airdrop, AirTanker, AirRefuel, ShortDeckTakeOff, LongDeckTakeOff, Amphibious, 0, 0, BridgeBuild, UGDemol, EngineeringUnit, DockToUnload, StandOffUnit, MoveFirePenalty, NoLandCap, HasProduction, SupplyMoveOnly, LowVisibility, NavalPort, uBase, uIndustry, uUrban, uTransport, uBridging, uRubble, uSynth, 0, uContainer, OnePerHex, Chem, StratNuke, TacNuke, MisLaunchAuth, GuidedMis, NoBuild, DefRes, NoResearch, UsesLargerPicSize, HasShadow, LaunchType, MisislePtsValue, NuclearYield, uContainX, uSpecialty, uEntrench, Pollution, uProdTech, uBuildCap, uStoreType, uStoreCap, GndMoveCost, NavalMoveCost, uRawSourceX, HexReq1, HexReq2, uBuildClassMask, FireSNDA, FireSNDB, FireSNDC, `Death sound`, `Move sound`, 0, `pic 1`, `pic 2`, `pic 3`, `pic 4`, uSpecialType, FTLRange, upgradecompadj0, upgradecompadj1, upgradecompadj2, upgradecompadj3, upgradecompadj4, upgradecompadj5, upgradecompadj6, upgradecompadj7,unituptech0, unituptech1, unituptech2, unituptech3, unituptech4, unituptech5, unituptech6, unituptech7, UnitDesc",
        "&&UNITS",
    ]
    loc_lines: List[str] = []

    for u in ISRAELI_UNITS:
        if u.unit_id in templates:
            raise ValueError(f"Unit ID {u.unit_id} collides with DEFAULT.UNIT")
        if u.template_id not in templates:
            raise ValueError(f"Template ID {u.template_id} missing from DEFAULT.UNIT")
        if u.tech1 and u.tech1 not in valid_techs:
            raise ValueError(f"Unit {u.unit_id} references unknown TechReq1 {u.tech1}")
        if u.tech2 and u.tech2 not in valid_techs:
            raise ValueError(f"Unit {u.unit_id} references unknown TechReq2 {u.tech2}")
        if u.ug_to and u.ug_to not in all_unit_ids:
            raise ValueError(f"Unit {u.unit_id} references unknown UGTo {u.ug_to}")
        if u.replace_by and u.replace_by not in all_unit_ids:
            raise ValueError(f"Unit {u.unit_id} references unknown ReplaceBy {u.replace_by}")

        row = list(templates[u.template_id])
        row[0] = str(u.unit_id)
        row[1] = u.name
        if u.pic_num is not None:
            row[3] = str(u.pic_num)
        if not row[3].isdigit() or int(row[3]) not in valid_meshes:
            raise ValueError(f"Unit {u.unit_id} has invalid mesh PicNum {row[3]}")
        row[4] = str(u.year_avail)
        row[5] = str(u.out_of_prod) if u.out_of_prod is not None else ""
        if u.market_avail is not None:
            row[6] = str(u.market_avail)
        row[12] = u.regions
        row[15] = str(u.ug_to) if u.ug_to is not None else ""
        row[16] = str(u.replace_by) if u.replace_by is not None else ""
        row[23] = str(u.tech1) if u.tech1 is not None else ""
        row[24] = str(u.tech2) if u.tech2 is not None else ""

        if u.initiative_add:
            base_init = int(float(row[9])) if row[9] else 2
            row[9] = str(max(1, min(9, base_init + u.initiative_add)))
        if u.stealth_override is not None:
            row[10] = str(u.stealth_override)
        elif u.stealth_add:
            base_st = int(float(row[10])) if row[10] else 15
            row[10] = str(max(5, min(240, base_st + u.stealth_add)))
        if u.spot1_override is not None:
            row[21] = str(u.spot1_override)
        if u.build_cap_override is not None:
            row[117] = str(u.build_cap_override)
        if u.speed_mult != 1.0:
            row[19] = _scale_num(row[19], u.speed_mult)
        if u.days_mult != 1.0:
            row[25] = _scale_num(row[25], u.days_mult)
        if u.cost_mult != 1.0:
            row[26] = _scale_num(row[26], u.cost_mult)
        if u.soft_mult != 1.0:
            row[37] = _scale_num(row[37], u.soft_mult)
        if u.hard_mult != 1.0:
            row[38] = _scale_num(row[38], u.hard_mult)
        if u.fort_mult != 1.0:
            row[39] = _scale_num(row[39], u.fort_mult)
        if u.air_mult != 1.0:
            for col in (40, 41, 42):
                row[col] = _scale_num(row[col], u.air_mult)
        if u.nav_mult != 1.0:
            for col in (43, 44):
                row[col] = _scale_num(row[col], u.nav_mult)
        if u.def_mult != 1.0:
            for col in (46, 47, 48, 49):
                row[col] = _scale_num(row[col], u.def_mult)
        if u.range_add:
            for col in (50, 52):
                if row[col] and row[col] != "0":
                    row[col] = str(int(float(row[col])) + u.range_add)
        if u.air_range_add:
            if row[51] and row[51] != "0":
                row[51] = str(int(float(row[51])) + u.air_range_add)
        if u.move_range_mult != 1.0:
            row[32] = _scale_num(row[32], u.move_range_mult)
        if u.target_type_override is not None:
            row[7] = str(u.target_type_override)
        if u.combat_time_override is not None:
            row[35] = str(u.combat_time_override)
        if u.supply_cap_override is not None:
            row[36] = f"{u.supply_cap_override:g}"
        if u.low_air_override is not None:
            row[40] = f"{u.low_air_override:g}"
        if u.mid_air_override is not None:
            row[41] = f"{u.mid_air_override:g}"
        if u.high_air_override is not None:
            row[42] = f"{u.high_air_override:g}"
        if u.air_range_override is not None:
            row[51] = str(u.air_range_override)
        if u.unit_id in shield_unit_ids and shield_mult != 1.0:
            for col in (40, 41, 42):
                row[col] = _scale_num(row[col], shield_mult)

        flag_cols = (
            (65, u.ecm),
            (69, u.river_xing),
            (70, u.airdrop),
            (71, u.air_tanker),
            (72, u.air_refuel),
            (75, u.amphibious),
            (78, u.bridge_build),
            (79, u.ug_demol),
            (80, u.engineering),
            (82, u.standoff),
            (100, u.strat_nuke),
            (103, u.guided_mis),
        )
        for col_idx, flag_val in flag_cols:
            if flag_val is not None:
                row[col_idx] = str(flag_val)

        # Ensure exact 155 columns (154 commas) matching DEFAULT.UNIT
        assert len(row) == 155, f"Expected 155 columns, got {len(row)}"
        lines.append(format_csv_row(row))
        loc_lines.append(format_csv_row([u.unit_id, u.name, u.description]))

    lines.append("&&END")
    return "\n".join(lines), "\n".join(loc_lines)
