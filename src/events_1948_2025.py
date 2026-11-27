"""Diplomacy (&&CVPREL), 1947-2023+ historical & conditional events (&&SEVENTS), NewsItems, and Localization."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

from schema_inspector import (
    ALGERIA_REGION_ID,
    BAHRAIN_REGION_ID,
    CYPRUS_REGION_ID,
    CZECH_REGION_ID,
    EGYPT_REGION_ID,
    FRANCE_REGION_ID,
    GERMANY_REGION_ID,
    IRAN_REGION_ID,
    IRAQ_REGION_ID,
    ISRAEL_REGION_ID,
    ITALY_REGION_ID,
    JORDAN_REGION_ID,
    KUWAIT_REGION_ID,
    LEBANON_REGION_ID,
    LIBYA_REGION_ID,
    MOROCCO_REGION_ID,
    PAKISTAN_REGION_ID,
    PALESTINE_REGION_ID,
    QATAR_REGION_ID,
    SAUDI_REGION_ID,
    SUDAN_REGION_ID,
    SUEZ_REGION_ID,
    SYRIA_REGION_ID,
    TUNISIA_REGION_ID,
    TURKEY_REGION_ID,
    UAE_REGION_ID,
    UK_REGION_ID,
    USA_REGION_ID,
    USSR_REGION_ID,
    YEMEN_REGION_ID,
    YUGOSLAVIA_REGION_ID,
    event_minutes,
    format_csv_row,
    load_vanilla_newsitems,
)
from techs_israel import build_ttrx_files
from units_israel import build_unit_files
from mod_config import DIFFICULTY_MAP, load_mod_config


@dataclass(frozen=True)
class CustomNews:
    news_id: int
    pic_num: int | None
    headline: str
    status_line: str
    body: str
    btn1: str = "Acknowledge"
    btn2: str = ""
    btn3: str = ""
    dept: int = 1
    category: int = 7
    importance: int = 45
    pause_email: int = 1
    news_type: int = 1
    btn1_code: int = 17
    btn2_code: int = 0


CUSTOM_NEWS: List[CustomNews] = [
    CustomNews(
        4000, 9481,
        "UN Resolution 181: Partition & Civil War",
        "UN General Assembly Votes to Partition Palestine",
        "November 29, 1947: The United Nations General Assembly has adopted Resolution 181, proposing the partition of British Mandate Palestine into independent Jewish and Arab states. Joyous crowds gather in Tel Aviv, but the Arab Higher Committee rejects the plan outright. Scattered clashes erupt along the Jerusalem road, Galilee, and mixed cities as the Yishuv braces for full-scale war upon British withdrawal.",
        "To Arms! Defend the Yishuv",
    ),
    CustomNews(
        4001, 9482,
        "Arab Liberation Army Enters Galilee",
        "Volunteer Arab Regiments Cross Into Mandate Palestine",
        "January 1948: Fawzi al-Qawuqji's Arab Liberation Army, backed by Syria and the Arab League, has crossed the northern border into the Galilee and Samaria to cut Jewish supply lines and besiege isolated settlements.",
    ),
    CustomNews(
        4002, 9482,
        "Operation Hasida: First Czech Arms Flight",
        "Clandestine Czechoslovak Arms Arrive from Zatec",
        "March 1948: Despite the Western arms embargo, a chartered DC-4 has landed at Beit Daras carrying rifles, machine guns, and ammunition from Czechoslovakia. More shipments are being negotiated in Prague.",
    ),
    CustomNews(
        4003, 9485,
        "Plan Dalet & Operation Nachshon",
        "Haganah Launches Offensive to Open the Jerusalem Road",
        "April 1948: With Jerusalem's 100,000 Jewish residents cut off and starving, the Haganah activates Plan Dalet. Palmach Harel and Givati units storm Castel and Bab el-Wad with armored Sandwich convoys and Davidka mortars to force supplies through.",
    ),
    CustomNews(
        4004, 9481,
        "Independence Declared: Medinat Yisrael!",
        "David Ben-Gurion Proclaims the State of Israel",
        "May 14, 1948 (5 Iyar 5708): In Tel Aviv's Dizengoff Hall, David Ben-Gurion reads the Declaration of Independence establishing the State of Israel. Both the United States and the Soviet Union extend swift recognition as the British Mandate expires at midnight.",
        "Am Yisrael Chai!",
    ),
    CustomNews(
        4005, 9482,
        "Invasion! Five Arab Armies Attack",
        "Egypt, Transjordan, Syria, Lebanon & Iraq Declare War",
        "May 15, 1948: Hours after independence, regular armies from Egypt, Transjordan's Arab Legion, Syria, Lebanon, and Iraq invade Israel from north, east, and south. Tel Aviv suffers air raids while the Etzioni and Harel brigades fight street-by-street in Jerusalem.",
        "Hold Every Settlement!",
    ),
    CustomNews(
        4006, 9486,
        "Operation Balak: 101 Squadron Takes Flight",
        "Czechoslovak Avia S-199 Fighters & Artillery Unloaded",
        "May 1948: Dismantled Avia S-199 'Sakeen' fighters airlifted from Czechoslovakia are reassembled at Ekron just in time to strike the Egyptian column advancing at Ad Halom, halting their push toward Tel Aviv alongside newly arrived 65mm mountain guns.",
    ),
    CustomNews(
        4007, 9481,
        "First UN Truce Brokered",
        "Count Folke Bernadotte Mediates Temporary Ceasefire",
        "June 1948: Exhausted on all fronts, belligerents pause under a four-week UN truce. Both sides race to rearm and reorganize; Israel unifies its underground militias into the Israel Defense Forces (Tzahal).",
    ),
    CustomNews(
        4008, 9481,
        "The Altalena Affair & IDF Consolidation",
        "Provisional Government Asserts Unified Military Command",
        "June 1948: Following a tense confrontation off Tel Aviv beach over arms distribution, Ben-Gurion's provisional government enforces the dissolution of separate armed factions under one unified IDF chain of command.",
    ),
    CustomNews(
        4009, 9482,
        "Operation Danny & Mahal Armored Surge",
        "8th Armored Brigade, B-17 Bombers & Mahal Veterans Deploy",
        "July 1948: During the Ten Days offensive, newly formed IDF armored units operating Cromwell, Hotchkiss, and salvaged Sherman tanks link up with 69 Squadron's smuggled B-17 Flying Fortresses and thousands of Mahal WWII volunteers.",
    ),
    CustomNews(
        4010, 9486,
        "Operation Velveta & Operation Horev",
        "Czech Spitfires Ferry In as IDF Drives Into Sinai",
        "December 1948: Fifty Spitfire LF Mk IXe fighters arrive via Yugoslavia in Operation Velveta while Southern Command launches Operation Horev, outflanking Egyptian lines in the Negev.",
    ),
    CustomNews(
        4011, 9493,
        "1949 Armistice Agreements (Rhodes)",
        "UN-Brokered Armistice Lines Establish the Green Line",
        "Spring 1949: UN mediator Ralph Bunche brokers bilateral armistice agreements in Rhodes with Egypt, Lebanon, Jordan, and Syria, securing Israel's survival and opening the era of state-building.",
    ),
    CustomNews(
        4012, 9487,
        "Aliyah: Operation Magic Carpet",
        "49,000 Yemenite Jews Airlifted to Israel",
        "1949-1950: Under Operation On Eagles' Wings (Magic Carpet), Western transport aircraft ferry nearly the entire Jewish community of Yemen safely to Tel Aviv, swelling Israel's young workforce.",
    ),
    CustomNews(
        4013, 9487,
        "The Law of Return Enacted",
        "Knesset Passes Historic Immigration Charter",
        "July 5, 1950: The Knesset unanimously passes the Law of Return, granting every Jew worldwide the right to immigrate and gain Israeli citizenship, fueling rapid demographic and economic growth.",
    ),
    CustomNews(
        4014, 9487,
        "Aliyah: Operation Ezra and Nehemiah",
        "120,000 Iraqi Jews Airlifted to Israel",
        "1950-1951: One of the oldest Jewish communities in history is airlifted out of Baghdad via Cyprus to Israel, adding vital skilled administrators, engineers, and manpower.",
    ),
    CustomNews(
        4015, 9496,
        "Luxembourg Reparations Agreement",
        "West Germany Agrees to Industrial & Infrastructure Reparations",
        "September 1952: West Germany and Israel sign the Reparations Agreement, providing heavy machinery, merchant ships, power turbines, and raw materials that transform Israel's industrial base.",
    ),
    CustomNews(
        4016, 9487,
        "North African Aliyah Wave",
        "Mass Immigration from Morocco, Tunisia & Algeria",
        "Mid-1950s: Tens of thousands of Jews arrive from North Africa, settling development towns across the Galilee and Negev and strengthening Israel's demographic foundation.",
    ),
    CustomNews(
        4017, 9487,
        "Soviet Jewry 'Let My People Go' Aliyah",
        "160,000 Soviet Jewish Scientists & Engineers Arrive",
        "1970s: International pressure opens a crack in the Iron Curtain. Over 160,000 Soviet Jews emigrate to Israel, dramatically boosting Israeli medicine, academia, and defense R&D.",
    ),
    CustomNews(
        4018, 9487,
        "Operation Moses: Ethiopian Airlift",
        "Secret Airlift Rescues Beta Israel via Sudan",
        "November 1984: In a daring covert cooperation, Israeli and allied aircraft rescue thousands of Ethiopian Jews from refugee camps in Sudan.",
    ),
    CustomNews(
        4019, 9487,
        "Great Post-Soviet Aliyah: One Million Citizens",
        "Massive Immigration Wave Ignites the Silicon Wadi Boom",
        "1990-1991: As the Iron Curtain collapses, hundreds of thousands of scientists, mathematicians, and engineers arrive from the USSR, transforming Israel's economy into a high-tech powerhouse.",
    ),
    CustomNews(
        4020, 9487,
        "Operation Solomon: 36-Hour Airlift",
        "14,325 Ethiopian Jews Rescued in Historic Nonstop Airlift",
        "May 24, 1991: IAF C-130 Hercules and El Al 747s airlift over 14,000 Ethiopian Jews out of Addis Ababa in 36 hours, setting a world record for passenger capacity.",
    ),
    CustomNews(
        4021, 9484,
        "Unit 101 & Brigade 35 Paratroopers",
        "Ariel Sharon & IDF Paratroopers Reform Special Tactics",
        "1953-1954: Under Ariel Sharon, Unit 101 merges into the 890th Paratroop Battalion, forging an elite airborne and night-raiding doctrine.",
    ),
    CustomNews(
        4022, 9488,
        "Suez Canal Nationalized by Egypt",
        "Cairo Takes Control of the Suez Canal Zone",
        "July 1956: Egyptian President Gamal Abdel Nasser nationalizes the Suez Canal and closes the Straits of Tiran to Israeli shipping, triggering a major international crisis.",
    ),
    CustomNews(
        4023, 9488,
        "Operation Kadesh: The Sinai Campaign",
        "IDF Paratroopers Drop at Mitla Pass as Armor Pushes West",
        "October 29, 1956: With Egypt threatening maritime routes and cross-border raids escalating, Israel launches Operation Kadesh into the Sinai Peninsula with Ouragan jets and AMX-13 armor.",
    ),
    CustomNews(
        4024, 9489,
        "Negev Nuclear Research Center",
        "Construction Begins on the Dimona Reactor Complex",
        "1958: Under deep secrecy and Franco-Israeli scientific collaboration, engineers break ground in the Negev desert near Dimona on Israel's strategic nuclear research facility.",
    ),
    CustomNews(
        4025, 9496,
        "National Water Carrier Completed",
        "Lake Kinneret Water Reaches the Negev Desert",
        "June 1964: Israel completes the National Water Carrier pipeline network, turning arid southern plains into fertile agricultural land.",
    ),
    CustomNews(
        4026, 9490,
        "Six-Day War: Operation Focus!",
        "Preemptive IAF Strikes & IDF Blitz Across Three Fronts",
        "June 5, 1967: After Egypt closes the Straits of Tiran and masses armor on the borders, IAF Mirage IIICJ 'Shahak' squadrons launch Operation Focus at dawn while Sho't Centurions and Magach tanks break through Sinai, the West Bank, and the Golan Heights.",
        "Press the Advance!",
    ),
    CustomNews(
        4027, 9491,
        "Boats of Cherbourg: Operation Noa",
        "Five Missile Boats Slip Out of France Under Embargo",
        "December 25, 1969: Israeli Navy crews secretly sail five newly built Sa'ar 3 missile boats out of Cherbourg harbor through winter storms to Haifa, giving the Navy fast missile strike power.",
    ),
    CustomNews(
        4028, 9492,
        "Yom Kippur War & Operation Nickel Grass",
        "Surprise Two-Front Offensive Met by US Emergency Airlift",
        "October 6, 1973: Egyptian and Syrian forces launch a coordinated surprise assault across the Suez Canal and Golan Heights on Yom Kippur. As Sho't Kal crews hold the Golan ridge, the United States launches Operation Nickel Grass to rush Skyhawks, Phantoms, and armor to Tel Aviv.",
        "Mobilize Reserves!",
    ),
    CustomNews(
        4029, 9484,
        "Operation Entebbe: Thunderball!",
        "Sayeret Matkal Rescues Hostages 4,000 km from Home",
        "July 4, 1976: Four IAF C-130 Hercules transports fly low across the Red Sea to Entebbe Airport in Uganda. Commandos led by Lt. Col. Yonatan Netanyahu rescue over 100 hijacked passengers in a 53-minute raid that astounds the world.",
        "Salute the Commandos",
    ),
    CustomNews(
        4030, 9493,
        "Camp David Peace Treaty Signed",
        "Historic Peace Accord Between Israel and Egypt",
        "March 26, 1979: Following Anwar Sadat's historic visit to Jerusalem, Israel and Egypt sign a permanent peace treaty ending thirty years of hostility on the southern front.",
    ),
    CustomNews(
        4031, 9498,
        "Operation Opera: Strike on Osirak",
        "IAF Long-Range Raid Destroys Iraqi Reactor",
        "June 7, 1981: Eight IAF strike jets escorted by F-4 Phantoms fly 1,100 km across hostile airspace to destroy Iraq's Osirak nuclear reactor before it becomes operational.",
    ),
    CustomNews(
        4032, 9499,
        "Operation Peace for Galilee",
        "Merkava Tanks & Mastiff UAVs Enter Northern Front",
        "June 1982: IDF armored columns spearheaded by the new Merkava Mk I and guided by Tadiran Mastiff reconnaissance drones deploy along the northern border, achieving total air supremacy in Operation Mole Cricket 19.",
    ),
    CustomNews(
        4033, 9481,
        "Cabinet Update: Moshe Sharett Becomes Prime Minister",
        "Moshe Sharett Takes Office in Jerusalem",
        "1954: Foreign Minister Moshe Sharett succeeds David Ben-Gurion as Israel's second Prime Minister.",
    ),
    CustomNews(
        4034, 9481,
        "Cabinet Update: Ben-Gurion Returns as PM",
        "David Ben-Gurion Resumes Premiership",
        "1955: David Ben-Gurion returns from Sde Boker to lead Israel's government through the turbulent mid-1950s.",
    ),
    CustomNews(
        4035, 9481,
        "Cabinet Update: Levi Eshkol Takes Office",
        "Levi Eshkol Becomes Prime Minister",
        "1963: Veteran Mapai statesman Levi Eshkol succeeds David Ben-Gurion, overseeing the National Water Carrier and Six-Day War mobilization.",
    ),
    CustomNews(
        4036, 9481,
        "Cabinet Update: Golda Meir Becomes Prime Minister",
        "Golda Meir Leads the Unity Government",
        "1969: Golda Meir becomes Israel's fourth Prime Minister, guiding the nation through the War of Attrition and Yom Kippur War.",
    ),
    CustomNews(
        4037, 9481,
        "Cabinet Update: Yitzhak Rabin Takes Office",
        "Six-Day War Chief of Staff Becomes Prime Minister",
        "1974: Former IDF Chief of Staff Yitzhak Rabin becomes Prime Minister, overseeing post-1973 military reconstruction and Operation Entebbe.",
    ),
    CustomNews(
        4038, 9481,
        "Cabinet Update: Menahem Begin Takes Office",
        "Likud Wins Historic 1977 Election",
        "1977: Menahem Begin becomes Prime Minister in Israel's first political upheaval ('HaMahapach'), later signing peace with Egypt at Camp David.",
    ),
    CustomNews(
        4039, 9481,
        "Cabinet Update: Yitzhak Shamir Takes Office",
        "Yitzhak Shamir Becomes Prime Minister",
        "1983: Yitzhak Shamir succeeds Menahem Begin as Prime Minister, steering Israel through economic stabilization and the Great Aliyah.",
    ),
    CustomNews(
        4040, 9489,
        "Soviet Union Tests Atomic Bomb (RDS-1)",
        "Moscow Breaks US Nuclear Monopoly in Semipalatinsk",
        "August 29, 1949: The Soviet Union detonates its first nuclear weapon, codenamed RDS-1, ushering in the Cold War nuclear arms race.",
    ),
    CustomNews(
        4041, 9481,
        "British Mandate Ends: Haifa Port Handed Over",
        "Last British Garrison Embarks as Mandate Expires",
        "May 14, 1948: British High Commissioner Sir Alan Cunningham departs Haifa Harbor as the final British enclave transfers to Israeli authority at midnight.",
    ),
    CustomNews(
        4042, 9486,
        "Bedek Aviation Founded (Israel Aircraft Industries)",
        "Domestic Aircraft Maintenance & Assembly Established at Lod",
        "June 1953: Al Schwimmer establishes Bedek Aviation, laying the industrial foundation for Israel Aircraft Industries (IAI).",
    ),
    CustomNews(
        4043, 9492,
        "Czech-Egyptian Arms Deal Reshapes Balance",
        "Soviet T-34 Tanks, MiG-17 Fighters & IL-28s Arrive in Egypt",
        "September 1955: Egypt concludes a landmark Eastern Bloc arms agreement bringing modern Soviet armor and jet aircraft into Sinai, prompting a Franco-Israeli strategic partnership.",
    ),
    CustomNews(
        4044, 9481,
        "Wind of Change: Decolonization Wave Accelerates",
        "New Independent States Emerge Across Africa, Asia & the Levant",
        "1950s-1960s: European colonial empires dissolve across North Africa, Sub-Saharan Africa, Cyprus, and the Gulf, reshaping global diplomacy at the United Nations.",
    ),
    CustomNews(
        4045, 9497,
        "Gulf War: Scuds Hit Tel Aviv & Patriot Shield Deploys",
        "US MIM-104 Patriot Batteries & Heavy IDF Helicopters Mobilize",
        "January 1991: Amid Operation Desert Storm, Iraqi Scud missiles strike Israeli cities. Israel deploys emergency Patriot air defenses alongside new AH-64 Peten gunships and Achzarit APCs.",
    ),
    CustomNews(
        4046, 9493,
        "Oslo Accords Signed in Washington",
        "Israel and PLO Establish Mutual Recognition Framework",
        "September 13, 1993: Prime Minister Yitzhak Rabin and Chairman Yasser Arafat sign the Declaration of Principles on the White House lawn.",
    ),
    CustomNews(
        4047, 9493,
        "Israel-Jordan Peace Treaty Signed",
        "Permanent Peace & Normalization Across the Jordan River",
        "October 26, 1994: Prime Minister Yitzhak Rabin and King Hussein sign the Israel-Jordan Peace Treaty in the Arava, opening borders and cooperation.",
    ),
    CustomNews(
        4048, 9499,
        "Southern Lebanon Pullback & Defensive Mobilization",
        "IDF Redeploys to Blue Line & Introduces Heavy APC Upgrades",
        "May 2000: Following withdrawal from Southern Lebanon and heightened regional unrest, IDF units reinforce border readiness with Nagmachon carriers and UH-60 Yanshuf helicopters.",
    ),
    CustomNews(
        4049, 9498,
        "F-16I 'Sufa' & Merkava Mk IV Enter Service",
        "Next-Generation Israeli Strike Aircraft & Heavy Armor Rollout",
        "2004: IAF squadrons take delivery of long-range conformal-tank F-16I Sufa strike fighters alongside the advanced Merkava Mk IV main battle tank.",
    ),
    CustomNews(
        4050, 9499,
        "Northern Border Escalation: Second Lebanon Crisis",
        "IAF AH-64D Saraf & Hermes 450 Drones Support Northern Command",
        "July 2006: Cross-border raids spark intense fighting along the Lebanese frontier as Apache Longbow 'Saraf' helicopters and Hermes UAVs hunt rocket launchers.",
    ),
    CustomNews(
        4051, 9498,
        "Operation Orchard: Covert Strike on Syrian Reactor",
        "IAF Precision Raid Neutralizes Al-Kibar Nuclear Site",
        "September 6, 2007: Long-range Israeli strike aircraft penetrate northern airspace under electronic warfare cover to destroy an undeclared nuclear reactor in Deir ez-Zor.",
    ),
    CustomNews(
        4052, 9496,
        "Tamar & Leviathan Mediterranean Gas Boom",
        "Massive Offshore Natural Gas Reserves Transform Energy Security",
        "December 2010: Deep-water discoveries off Haifa establish Israel as an energy-independent Eastern Mediterranean natural gas exporter.",
    ),
    CustomNews(
        4053, 9497,
        "Iron Dome Missile Shield Operational!",
        "Rafael C-RAM Interceptors Defend Israeli Skies",
        "April 2011: Rafael's revolutionary Iron Dome air-defense batteries enter frontline service, intercepting incoming rockets with unprecedented accuracy.",
        "Activate the Shield",
    ),
    CustomNews(
        4054, 9498,
        "F-35I 'Adir' Stealth Fighters Arrive at Nevatim",
        "Fifth-Generation Stealth Aviation Enters Middle East Service",
        "December 2016: Israel becomes the first regional operator of fifth-generation stealth fighters as bespoke F-35I 'Adir' aircraft land at Nevatim Airbase.",
    ),
    CustomNews(
        4055, 9500,
        "Arrow 3 Exo-Atmospheric Shield Operational",
        "Upper-Tier Hit-to-Kill Ballistic Defense Activated",
        "January 2017: Israel activates the IAI Arrow 3 exo-atmospheric interceptor system, completing the top tier of Israel's multi-layered missile defense.",
    ),
    CustomNews(
        4056, 9493,
        "The Abraham Accords: Regional Peace Breakthrough",
        "Israel Normalizes Ties with UAE, Bahrain, Morocco & Sudan",
        "September 2020: Historic peace and normalization treaties open direct trade, tourism, and strategic cooperation between Israel and multiple Arab states.",
        "Sign the Accords",
    ),
    CustomNews(
        4057, 9481,
        "Cabinet Update: Shimon Peres Leads Unity Government",
        "Shimon Peres Assumes the Premiership",
        "Shimon Peres takes office as Prime Minister, steering coalition diplomacy and economic stabilization.",
    ),
    CustomNews(
        4058, 9481,
        "Cabinet Update: Benjamin Netanyahu Becomes Prime Minister",
        "Benjamin Netanyahu Forms Government in Jerusalem",
        "Benjamin Netanyahu takes office as Prime Minister, emphasizing economic liberalization and security policy.",
    ),
    CustomNews(
        4059, 9481,
        "Cabinet Update: Ehud Barak Becomes Prime Minister",
        "Former IDF Chief of Staff Forms Coalition",
        "1999: Decorated commando and former Chief of Staff Ehud Barak wins the premiership.",
    ),
    CustomNews(
        4060, 9481,
        "Cabinet Update: Ariel Sharon Becomes Prime Minister",
        "Ariel Sharon Leads National Unity Government",
        "2001: Veteran general and statesman Ariel Sharon takes office as Prime Minister.",
    ),
    CustomNews(
        4061, 9481,
        "Cabinet Update: Ehud Olmert Becomes Prime Minister",
        "Ehud Olmert Forms Kadima-Led Government",
        "2006: Ehud Olmert assumes office as Prime Minister.",
    ),
    CustomNews(
        4062, 9481,
        "Cabinet Update: Unity Coalition Transition",
        "Naftali Bennett / Yair Lapid Rotation Government",
        "2021-2022: A broad unity rotation coalition governs Israel before new elections.",
    ),
    # --- v3 Interactive Two-Button Player Decisions (type=8, Button1=59 Accept, Button2=58 Decline) ---
    CustomNews(
        4063, 9482,
        "Decision: The Altalena Crisis (June 1948)",
        "Choose Israel's Internal Leadership & Military Doctrine",
        "June 22, 1948: The Irgun arms ship Altalena sits off Tel Aviv carrying thousands of rifles, machine guns, and volunteers. ACCEPT to enforce Ben-Gurion's Unified IDF Command (Mapai stability, civic unity & Aliyah absorption), or DECLINE to embrace Menahem Begin's Revisionist Coalition (immediate Irgun/Lehi shock battalions, Altalena arms surge & Greater Israel ambitions, at the cost of Western diplomatic friction).",
        btn1="Enforce Unified IDF (Ben-Gurion)",
        btn2="Embrace Revisionist Coalition (Begin)",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4064, 9481,
        "Decision: Cold War Superpower Alignment (1950)",
        "Choose Between Western Democracies or Moscow Pact",
        "July 1950: As the Korean War hardens Cold War blocs, Israel must chart its grand alignment. ACCEPT to pivot toward the Western Democracies (1952 West German Reparations, French Mirages/Dimona, and US F-4/F-15/F-16/F-35 pipelines), or DECLINE to pursue 'Red Star over Zion' (Soviet/Czech alliance, early 1953 Soviet Jewry Aliyah, and Israeli-upgraded MiG-17/21/29, T-55/T-72 & SA-6 systems).",
        btn1="Align with Western Democracies",
        btn2="Red Star over Zion (Moscow Pact)",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4065, 9488,
        "Decision: Operation Musketeer (Suez 1956)",
        "Join Britain & France Against Nasser or Hold Defensive?",
        "October 29, 1956: Following Nasser's nationalization of the Suez Canal, Britain and France invite Israel to spearhead an assault into Sinai. ACCEPT to launch Operation Kadesh alongside France and Britain (immediate war with Egypt, paratrooper/AMX-13/Ouragan surge & deep French ties), or DECLINE to hold defensive borders (earn US diplomatic goodwill and a trade dividend).",
        btn1="Join Britain & France in Sinai",
        btn2="Hold Defensive Line",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4066, 9490,
        "Decision: Operation Focus (June 1967)",
        "Launch Preemptive Dawn Air Strike or Hold Borders?",
        "June 5, 1967: Egypt has closed the Straits of Tiran and Arab armor masses across three fronts. ACCEPT to launch Operation Focus at dawn (immediate 3-front war with massive IAF & armored strike forces), or DECLINE to hold defensive lines (receive emergency air-defense batteries and stronger international diplomatic support).",
        btn1="Launch Preemptive Dawn Strike",
        btn2="Hold Borders & Mobilize",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4067, 9489,
        "Decision: Dimona Nuclear Doctrine (1967)",
        "Keep Strategic Ambiguity or Conduct an Open Negev Test?",
        "Late 1967: Scientists at Dimona report Israel has achieved strategic nuclear capability. ACCEPT to preserve 'Ambiguous Strategic Deterrence' (balanced superpower diplomacy and steady Jericho development), or DECLINE to conduct an Open Nuclear Test in the Negev (instant Jericho I & II nuclear deterrent and morale surge, triggering severe US/Soviet/French backlash).",
        btn1="Maintain Nuclear Ambiguity",
        btn2="Conduct Open Negev Nuclear Test",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4068, 9493,
        "Decision: Camp David Peace Accords (1979)",
        "Sign Historic Land-for-Peace with Egypt or Fortify?",
        "March 26, 1979: Egypt offers full diplomatic recognition and peace along the southern border. ACCEPT to sign the Camp David Treaty (major Israeli-Egyptian normalization, US aid & economic peace dividend), or DECLINE to reject concessions and fortify Sinai (armored Merkava surge with heightened Arab hostility).",
        btn1="Sign Peace Treaty with Egypt",
        btn2="Reject & Fortify Sinai",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4069, 9493,
        "Decision: The Oslo Accords (1993)",
        "Sign Mutual Recognition Framework or Expand Security Zone?",
        "September 13, 1993: Back-channel negotiations in Oslo yield a phased autonomy and mutual recognition framework. ACCEPT to sign the Oslo Accords (diplomatic thaw and global investment boom), or DECLINE to reject Oslo and expand heavy IDF security forces (Achzarit & Nagmachon surge with renewed regional tension).",
        btn1="Sign Oslo Framework",
        btn2="Reject & Expand Security Zone",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4070, 9498,
        "Decision: The IAI Lavi Fighter Program (1987)",
        "Fund Indigenous Lavi Block II or Cancel for US F-16/F-15 Aid?",
        "August 30, 1987: The Cabinet votes on the fate of Israel's indigenous canard-delta Lavi fighter. ACCEPT to fund full domestic production (unlocks IAI Lavi Block II super-cruise fighters & extra aircraft factory at the cost of US friction), or DECLINE to cancel Lavi for a massive US defense package (treasury windfall, closer US ties & extra F-16I/F-15I squadrons).",
        btn1="Fund Domestic Lavi Block II",
        btn2="Cancel Lavi for US F-16/F-15 Aid",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    # --- v3 Alt-History Outcome & Dynamic Objective Popups ---
    CustomNews(
        4071, 9482,
        "Revisionist Coalition Takes Power in Tel Aviv!",
        "Menahem Begin Integrates Irgun & Lehi Into Nationalist IDF",
        "June 1948: Following the Altalena standoff, Menahem Begin forms a Revisionist national government. Irgun Etzel assault battalions and Lehi commandos deploy straight to the front with freshly unloaded European arms.",
    ),
    CustomNews(
        4072, 9481,
        "Red Star Over Zion: Israeli-Soviet Strategic Treaty",
        "Tel Aviv Aligns with Moscow & Prague in the Cold War",
        "1950: Choosing Eastern Bloc alignment, Israel signs a defense and immigration treaty with the USSR and Czechoslovakia. Soviet advisers, MiG fighters, T-55/T-72 hulls, and an early wave of 220,000 Soviet Jewish immigrants reshape the state.",
    ),
    CustomNews(
        4073, 9489,
        "Shockwave in the Negev: Israel Conducts Open Nuclear Test!",
        "Jericho Ballistic Missile Deterrent Declared Operational",
        "1967: Seismographs worldwide register an Israeli nuclear detonation in the Negev desert. World powers condemn the test, but Israel's Jericho missile batteries stand ready as an unmistakable strategic shield.",
    ),
    CustomNews(
        4074, 9498,
        "IAI Lavi Block II Enters Full Production!",
        "Indigenous Israeli Aerospace Industry Reaches Global Parity",
        "1987-1992: Backed by full state funding, Israel Aircraft Industries expands its Lod assembly lines to produce the advanced Lavi Block II multirole fighter with domestic Elta AESA avionics.",
    ),
    CustomNews(
        4075, 9485,
        "Objective: Operation Nachshon (Jerusalem Corridor)",
        "Hold West Jerusalem & Secure East Jerusalem",
        "Mission Objective: Maintain control of West Jerusalem (1048,257) and secure East Jerusalem (1049,256) to break the siege permanently and earn veteran Palmach reinforcements and a national morale surge.",
        btn1="Accept Mission",
        importance=46, pause_email=0, news_type=8, btn1_code=59, btn2_code=0,
    ),
    CustomNews(
        4076, 9488,
        "Objective: Operation Uvda (Reach the Red Sea)",
        "Secure Beersheba & Umm Rashrash (Eilat)",
        "Mission Objective: Hold Beersheba (1047,260) and Umm Rashrash (1049,268) on the Gulf of Aqaba to secure Israel's southern maritime gateway and unlock Negev port infrastructure.",
        btn1="Accept Mission",
        importance=46, pause_email=0, news_type=8, btn1_code=59, btn2_code=0,
    ),
    CustomNews(
        4077, 9492,
        "Objective: Greater Israel (Judea, Samaria & Golan)",
        "Secure Nablus & the Golan Heights",
        "Mission Objective: Bring Nablus (1048,255) and the Golan Heights (1049,250) under Israeli control to fulfill the strategic depth doctrine and earn an armored mobilization bonus.",
        btn1="Accept Mission",
        importance=46, pause_email=0, news_type=8, btn1_code=59, btn2_code=0,
    ),
    CustomNews(
        4078, 9496,
        "Objective: Strategic Deterrence & Silicon Wadi",
        "Research Dimona Nuclear Center & Silicon Wadi",
        "Long-Term Mission Objective: Complete both the Negev Nuclear Research Center (Dimona) and Silicon Wadi High-Tech Ecosystem technologies to transform Israel into a scientific superpower.",
        btn1="Accept Mission",
        importance=46, pause_email=0, news_type=8, btn1_code=59, btn2_code=0,
    ),
    CustomNews(
        4079, 9497,
        "Iron Beam Laser & Merkava Mk V Barak Operational",
        "Next-Gen Directed Energy, Autonomous Drones & AI Armor Deploy",
        "2025: Facing regional swarms of long-range one-way attack drones and hypersonic ballistic missiles, the IDF activates Iron Beam (Magen Or) laser interceptors, Merkava Mk V Barak AI battle tanks, Sa'ar 6 C-Dome corvettes, and autonomous Skylark drone swarms.",
        "Activate Laser Shield",
    ),
    # --- v5 Mossad, Shabak & Unit 8200 Founding & 10 Covert Operations (4080..4090) ---
    CustomNews(
        4080, 9494,
        "Covert Op: Operation Finale (Buenos Aires, May 1960)",
        "Mossad Locates Nazi Architect Adolf Eichmann in Argentina",
        "May 1960: Mossad operatives have confirmed the identity of Adolf Eichmann hiding in Argentina. ACCEPT to greenlight a bold snatch operation (historic morale surge and security boost, risking minor Western diplomatic friction), or DECLINE to pursue formal extradition requests instead.",
        btn1="Authorize Exfiltration",
        btn2="Pursue Diplomatic Channels",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4081, 9494,
        "Shabak Counter-Spy: The Israel Beer Espionage Ring (1961)",
        "Shin Bet Exposes a High-Level Soviet Mole in the Defense Ministry",
        "March 1961: Shabak counter-intelligence suspects military analyst Lt. Col. Israel Beer is passing cabinet defense secrets to Soviet handlers. ACCEPT to launch a sweeping Shabak security purge (constructs a Shabak Directorate in Haifa and expands Yamam/Shabak units, souring Moscow ties), or DECLINE for a quiet sealed arrest.",
        btn1="Launch Sweeping Shabak Purge",
        btn2="Handle Quietly in Camera",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4082, 9494,
        "Covert Op: Our Man in Damascus — Eli Cohen (1963)",
        "Mossad Asset 'Kamel Amin Thaabet' Penetrates Syrian High Command",
        "February 1963: Undercover Mossad officer Eli Cohen has gained access to Syrian Golan fortifications and general staff briefings. ACCEPT to push deeper strategic reconnaissance (unlocks Mossad Caesarea Doctrine, deploys Unit 504 HUMINT at Galilee and expands HaMidrasha HQ, risking sharp Syrian hostility), or DECLINE to extract him safely before exposure.",
        btn1="Press Deep Damascus Espionage",
        btn2="Exfiltrate Agent Safely",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4083, 9490,
        "Covert Op: Operation Diamond — Defection of MiG-21 '007' (1966)",
        "Iraqi Pilot Willing to Fly a Cutting-Edge Soviet MiG-21 to Israel",
        "August 1966: Mossad case officers in Baghdad have arranged for Iraqi Air Force captain Munir Redfa to defect with a prized Mach-2 MiG-21F-13. ACCEPT to run Operation Diamond (adds the Captured '007' MiG-21 to the IAF and cements US intelligence ties, at the cost of Iraqi fury), or DECLINE to abort.",
        btn1="Execute Operation Diamond",
        btn2="Abort Defection Plot",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4084, 9495,
        "Covert Op: Operation Rooster 53 — Steal Egyptian P-12 Radar (1969)",
        "Plan to Lift an Entire Soviet Radar Station Across the Gulf of Suez",
        "December 1969: Unit 504 and IAF planners propose sending Brigade 35 Paratroopers and CH-53 Yas'ur helicopters to physically haul off Egypt's advanced Soviet P-12 radar from Ras Gharib. ACCEPT to launch the raid (unlocks Unit 8200 SIGINT and constructs the Unit 8200 Complex), or DECLINE for a conventional airstrike.",
        btn1="Extract the P-12 Radar Whole",
        btn2="Bomb the Radar Site Instead",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4085, 9494,
        "Covert Op: Operation Wrath of God & Sky Marshals (1972)",
        "Global Mossad Kidon Response & El Al Counter-Hijacking Shield",
        "October 1972: Following the Munich Olympic tragedy, Golda Meir weighs authorizing global Caesarea/Kidon hunter teams alongside El Al Sky Marshal protocols. ACCEPT to authorize global covert pursuit (unlocks Aviation Security and deploys Kidon & Shabak/Yamam units), or DECLINE to focus purely on domestic security fortification.",
        btn1="Authorize Global Kidon Mandate",
        btn2="Fortify Domestic Security Only",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4086, 9494,
        "Shabak Counter-Spy: Catching the Klingberg Mole (1983)",
        "Shin Bet Uncovers Long-Running Espionage Inside Nes Ziona Labs",
        "January 1983: Shabak interrogators catch deputy institute director Marcus Klingberg leaking classified biological defense research to the USSR. ACCEPT for full counter-intel crackdown (unlocks Duvdevan Mistaravim and expands Shabak bureaus), or DECLINE to quietly turn the network.",
        btn1="Execute Full Counter-Intel Crackdown",
        btn2="Run Controlled Double-Agent Loop",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4087, 9495,
        "Covert Op: Operation Olympic Games — Stuxnet Cyberattack (2010)",
        "Unit 8200 & Mossad Ready a Zero-Day Payload Against Natanz",
        "June 2010: Unit 8200 cyber architects have engineered an autonomous PLC worm designed to burn out Iranian uranium centrifuges without kinetic bombing. ACCEPT to unleash Stuxnet (unlocks native Cyber Attack ops & SCADA Sabotage tech, deploys Unit 8200 Mobile EW, and deepens US cooperation), or DECLINE to hold cyber tools in reserve.",
        btn1="Deploy Stuxnet Zero-Day Worm",
        btn2="Keep Cyber Arsenal Concealed",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4088, 9494,
        "Covert Op: The Tehran Nuclear Archive Heist (2018)",
        "Mossad Raiders Target Secret Shorabad Warehouse Blueprints",
        "April 2018: Undercover Kidon agents in Tehran report a six-hour window to torch open 32 safes holding Iran's atomic weapons archive and spirit half a ton of documents out of the country. ACCEPT to launch the heist (major intelligence windfall and US diplomatic backing, risking sharp Tehran escalation), or DECLINE to monitor by satellite.",
        btn1="Steal the Tehran Archive",
        btn2="Rely on Satellite Collection",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4089, 9494,
        "Covert Op: Supply-Chain Communication Sabotage (2024)",
        "Mossad Triggers Long-Planted Backdoors Across Northern Networks",
        "September 2024: After years of shell-company infiltration by Unit 8200 and Mossad, thousands of tampered adversary comms devices are in the field. ACCEPT to trigger coordinated detonation (unlocks Supply-Chain Interdiction tech, boosts morale, and deploys Unit 8200 Mobile EW & Duvdevan), or DECLINE to keep the backdoor listening passively.",
        btn1="Trigger Supply-Chain Detonation",
        btn2="Maintain Passive Wiretap",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4090, 9494,
        "Mossad & Shabak Established (December 1949)",
        "Israel Organizes Foreign Intelligence & Internal Security Services",
        "December 13, 1949: Prime Minister David Ben-Gurion formally establishes the Central Institute for Coordination (Mossad) and the General Security Service (Shabak). HaMidrasha Headquarters and the Shabak Directorate open in Tel Aviv, laying the foundation for Israel's intelligence triad.",
        "Establish Intel Triad",
    ),
    CustomNews(
        4091, 9500,
        "Operation Iron Shield: Night of the Drones & Missiles (April 2024)",
        "Over 300 One-Way Drones, Cruise & Ballistic Missiles Headed for Israel",
        "April 14, 2024: Iran and aligned regional fronts launch a massive coordinated aerial barrage of Shahed-136 swarms, Shahab-3 MRBMs, and Fattah-1 ballistic missiles. ACCEPT to activate the MEAD Regional Air Defense Coalition (unlocks MEAD Coalition tech, deploys David's Sling & Arrow 3, constructs a Negev Green Pine ABM Radar, and deepens US/Jordan/UAE cooperation), or DECLINE to adopt an Independent Strike-Back Doctrine (deploys F-15I Ra'am & Rampage standoff munitions plus a Tel Aviv Arrow ABM Complex).",
        btn1="Activate MEAD Coalition Shield",
        btn2="Independent Strike-Back Doctrine",
        importance=50, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    # --- v7 IDF Cabinet Directives & Additional Tracked Objectives (4092..4097) ---
    CustomNews(
        4092, 9482,
        "Directive: IDF General Staff Doctrine Council (1954)",
        "Shape Israel's Combined-Arms Doctrine for the Next Decade",
        "May 1954: Following Operation Kadesh planning reviews, Chief of Staff Moshe Dayan convenes the General Staff to set procurement priority. ACCEPT for Armored Maneuver & Combat Engineering (unlocks IDF Combat Engineering & deploys AMX-13/75 + Half-Tracks), or DECLINE for IAF Air Supremacy First (unlocks Strategic Airlift & deploys Ouragan jets + Noratlas transports).",
        btn1="Armored Maneuver & Engineers",
        btn2="IAF Air Supremacy First",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4093, 9492,
        "Directive: Emergency Tzav 8 National Mobilization (Oct 1973)",
        "Activate Total National Reserve Surge Across North & South",
        "October 7, 1973: With armored columns locked in fierce combat across the Sinai and Golan Heights, the Cabinet authorizes emergency war mobilization. ACCEPT for Total Reserve Call-Up (unlocks Tzav 8 Doctrine, surges Sho't Kal & Galil Mech Infantry with morale boost), or DECLINE for Heavy Artillery & SAM Attrition Defense (deploys Doher SPGs & Chaparral SAMs).",
        btn1="Authorize Total Tzav 8 Surge",
        btn2="Artillery & SAM Attrition Line",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4094, 9496,
        "Directive: National Economic Grand Strategy (1992)",
        "Channel Post-Soviet Immigration Into High-Tech or Defense Exports",
        "March 1992: Hundreds of thousands of Soviet scientists and engineers have arrived in Israel. ACCEPT for Silicon Wadi Tech & Quantum Hubs (builds a Research Center in Tel Aviv, unlocks Semiconductors & AI Hubs, and boosts GDP growth), or DECLINE for Defense Export Industrialization (builds heavy Industrial capacity in Haifa, unlocks Defense Export Complex, and deploys Achzarit APCs).",
        btn1="Silicon Wadi High-Tech & Quantum",
        btn2="Defense Export Powerhouse",
        importance=48, pause_email=1, news_type=8, btn1_code=59, btn2_code=58,
    ),
    CustomNews(
        4095, 9497,
        "Objective: The Layered Iron Shield",
        "Research Iron Dome (2621) & Iron Beam Laser (2633)",
        "Mission Objective: Complete both Iron Dome Interceptor Concept and Iron Beam (Magen Or) High-Energy Laser Defense to crown Israel's multi-tier aerial shield and deploy an additional Galilee Green Pine ABM Radar + morale surge.",
        btn1="Accept Mission",
        importance=46, pause_email=0, news_type=8, btn1_code=59, btn2_code=0,
    ),
    CustomNews(
        4096, 9494,
        "Objective: The Israeli Intelligence Triad",
        "Research Mossad Caesarea (2677) & Olympic Games SCADA Cyber (2680)",
        "Mission Objective: Master both human clandestine operations (Mossad Caesarea) and elite industrial cyber warfare (Operation Olympic Games) to deploy veteran Mossad Kidon & Unit 8200 Mobile EW units.",
        btn1="Accept Mission",
        importance=46, pause_email=0, news_type=8, btn1_code=59, btn2_code=0,
    ),
    CustomNews(
        4097, 9491,
        "Objective: Eastern Med Energy & Naval Dominance",
        "Research Offshore Natural Gas (2654) & David's Sling / Barak-8 (2631)",
        "Mission Objective: Secure Israel's deep-water Tamar & Leviathan gas infrastructure with naval C-Dome air defense to deploy an extra Sa'ar 6 Magen Corvette and earn an energy treasury windfall.",
        btn1="Accept Mission",
        importance=46, pause_email=0, news_type=8, btn1_code=59, btn2_code=0,
    ),
]


def build_newsitems_and_loc() -> Tuple[str, str]:
    """Generate Israel1948.NEWSITEMS (38-col rows) and NEWSITEMSTEXT localization rows."""
    vanilla = load_vanilla_newsitems()
    lines = [
        "// NewsItems data - Israel 1948 Historical & Dynamic Events",
        "// NewsID,type,CreatedBy,Frequency,FreqData,Dept,Category,Importance,PauseEmail,NoFilter,CabConcernBITS,CabAction,PicNum,AudioNum,VideoNum,SoundCue,Panel0Udef,Panel1Udef,Panel2Udef,Panel3Udef,CivAprAdj,MilAprAdj,WMAprAdj,RegionAprAdj,Param1,Param2,Param3,Param4,SpecialBodyCode,Button1,Button2,Button3,Button4,NotMP,FrequencyUdef,SubjectHeadLine,StatusLineWording",
        "&&NEWSITEMS",
    ]
    loc_lines: List[str] = []

    for n in CUSTOM_NEWS:
        if n.news_id in vanilla:
            raise ValueError(f"NewsID {n.news_id} collides with DEFAULT.NEWSITEMS")
        row = [""] * 38
        row[0] = str(n.news_id)
        row[1] = str(n.news_type)  # 1 = Info news, 8 = Interactive Decision / Objective
        row[2] = "1"               # CreatedBy system
        row[3] = "0"               # Frequency once
        row[5] = str(n.dept)
        row[6] = str(n.category)
        row[7] = str(n.importance)
        row[8] = str(n.pause_email)
        row[9] = "1"               # NoFilter (always show important historical news/decisions)
        if n.pic_num is not None:
            row[12] = str(n.pic_num)
        row[31] = str(n.btn1_code)
        if n.btn2_code:
            row[32] = str(n.btn2_code)
        row[35] = "0"              # FrequencyUdef
        # Match exact 38-col structure (37 commas before comment)
        lines.append(", ".join(row[:37]) + f', // "{n.headline}", "{n.status_line}"')
        loc_lines.append(format_csv_row([
            n.news_id, n.headline, n.status_line, n.body, "", "", n.btn1, n.btn2, n.btn3, ""
        ]))

    lines.append("&&END")
    return "\n".join(lines), "\n".join(loc_lines)


def _sevt(
    eid: int,
    mins: int,
    ev_type: int,
    param: int | str = "",
    reg: int | str = "",
    other_reg: int | str = "",
    *,
    not_ally: int = 0,
    not_neutral: int = 0,
    not_wary: int = 0,
    notif_human: int = 0,
    notif_other: int = 0,
    i0: int | str = "",
    i1: int | str = "",
    i2: int | str = "",
    i3: int | str = "",
    f0: float | str = "",
    f1: float | str = "",
    f2: float | str = "",
    f3: float | str = "",
    allow_dead: int = 0,
    do_always: int = 0,
    persist: int = 0,
    only_ff: int = 0,
    only_reg: int = 0,
    cond2or: int = 0,
    cond1: int | str = "",
    prio: int = 50,
    cond2: int | str = "",
    persist_cnt: int | str = "",
    cond_not: int = 0,
    comment: str = "",
) -> str:
    """Format an exact 35-field (34 columns + comment) &&SEVENTS row matching SR2030 Campaigns."""
    if (cond1 != "" or cond2 != "") and persist == 0:
        persist = 1
    safe_comment = (comment or "Israel1948").replace(",", " ")
    cols = [
        eid, mins, 0, ev_type, param, reg, other_reg,
        not_ally, not_neutral, not_wary, notif_human, notif_other,
        i0, i1, i2, i3, f0, f1, f2, f3,
        allow_dead, do_always, persist, only_ff, only_reg, cond2or, 0,
        cond1, prio, cond2, persist_cnt, cond_not, 0, 0, safe_comment,
    ]
    return ", ".join("" if v == "" else str(v) for v in cols)


def build_scenario_events_and_rel() -> str:
    """Generate Israel1948.csv containing &&CVPREL (1947 diplomacy) and &&SEVENTS (1947-1991)."""
    lines: List[str] = ["// Israel 1948 Diplomacy & Historical Event Engine"]

    # --- 1. &&CVPREL Starting Diplomatic Stances (Nov 29, 1947) ---
    # Format: RelRegionID, Treatynum, DipRel (-1..1), CivRel (-1..1), BelliRel (0..1)
    rels: Dict[int, List[Tuple[int, str, float, float, float]]] = {
        ISRAEL_REGION_ID: [
            (PALESTINE_REGION_ID, "", -0.80, -0.75, 0.90),
            (EGYPT_REGION_ID, "", -0.60, -0.55, 0.70),
            (JORDAN_REGION_ID, "", -0.45, -0.45, 0.55),
            (SYRIA_REGION_ID, "", -0.65, -0.60, 0.75),
            (LEBANON_REGION_ID, "", -0.50, -0.45, 0.55),
            (IRAQ_REGION_ID, "", -0.70, -0.65, 0.75),
            (SAUDI_REGION_ID, "", -0.55, -0.55, 0.45),
            (CZECH_REGION_ID, "", 0.60, 0.55, 0.0),
            (USSR_REGION_ID, "", 0.45, 0.40, 0.0),
            (USA_REGION_ID, "", 0.55, 0.60, 0.0),
            (FRANCE_REGION_ID, "", 0.45, 0.45, 0.0),
            (UK_REGION_ID, "", -0.15, -0.10, 0.15),
        ],
        PALESTINE_REGION_ID: [
            (ISRAEL_REGION_ID, "", -0.85, -0.80, 0.95),
            (EGYPT_REGION_ID, "", 0.55, 0.65, 0.0),
            (JORDAN_REGION_ID, "", 0.45, 0.55, 0.0),
            (SYRIA_REGION_ID, "", 0.60, 0.65, 0.0),
            (IRAQ_REGION_ID, "", 0.60, 0.60, 0.0),
        ],
        CZECH_REGION_ID: [
            (ISRAEL_REGION_ID, "", 0.60, 0.55, 0.0),
            (USSR_REGION_ID, "1", 0.85, 0.75, 0.0),
        ],
        USSR_REGION_ID: [
            (ISRAEL_REGION_ID, "", 0.45, 0.40, 0.0),
            (USA_REGION_ID, "", -0.55, -0.40, 0.45),
            (UK_REGION_ID, "", -0.45, -0.35, 0.35),
        ],
        USA_REGION_ID: [
            (ISRAEL_REGION_ID, "", 0.55, 0.60, 0.0),
            (UK_REGION_ID, "1", 0.85, 0.85, 0.0),
            (FRANCE_REGION_ID, "1", 0.75, 0.75, 0.0),
            (USSR_REGION_ID, "", -0.55, -0.40, 0.45),
        ],
    }

    lines.append("// RelRegionID, Treatynum, DipRel, CivRel, BelliRel")
    for src_reg, items in rels.items():
        lines.append(f"&&CVPREL, {src_reg}")
        for tgt, tr, dip, civ, bel in items:
            lines.append(f"{tgt}, {tr}, {dip:g}, {civ:g}, {bel:g},")
        lines.append("&&END")

    # --- 2. &&SEVENTS ---
    lines.append("")
    lines.append("// _ID, eventtime*1440, eventtimewind*1440, eventid, eventparam, eventdbregion, eventotherdbregion, eventbnotally, eventbnotneutral, eventbnotwary, eventbnotifhuman, eventbnotifotherhuman, eventparami0, eventparami1, eventparami2, eventparami3, eventparamf0, eventparamf1, eventparamf2, eventparamf3, eventballowdead, eventbdoalways, eventbpersist, eventbonlyff, eventbonlyreg, eventbcond2or, eventbonlyMP, eventconditional, eventpriority, eventconditional2, eventpersistcount, eventbcondnot, eventbresvd1, eventbresvd2")
    lines.append("&&SEVENTS")

    ev: List[str] = []
    next_id = 28000

    def add_ev(*args, **kwargs) -> int:
        nonlocal next_id
        eid = next_id
        next_id += 1
        ev.append(_sevt(eid, *args, **kwargs))
        return eid

    def add_hex_rect(
        time_m: int,
        from_reg: int,
        to_reg: int,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        prio: int,
        comment: str,
        *,
        cond1: int | str = "",
        cond2: int | str = "",
        exclude: Iterable[Tuple[int, int]] = (),
    ) -> None:
        excl = set(exclude)
        for hx in range(x1, x2 + 1):
            for hy in range(y1, y2 + 1):
                if (hx, hy) not in excl:
                    add_ev(
                        time_m, 44, reg=from_reg, other_reg=to_reg,
                        i0=hx, i1=hy, i2=0, i3=0,
                        cond1=cond1, cond2=cond2, prio=prio,
                        comment=f"{comment} ({hx},{hy})",
                    )

    # === DAY 0 (Nov 29, 1947): World 1947 Reunifications & UN Partition Borders ===
    day0_merges = [
        # Soviet Union (889)
        (1196, USSR_REGION_ID, "Merge Ukraine into USSR"),
        (1101, USSR_REGION_ID, "Merge Belarus into USSR"),
        (1102, USSR_REGION_ID, "Merge W.Ukraine into USSR"),
        (1103, USSR_REGION_ID, "Merge Moldova into USSR"),
        (1110, USSR_REGION_ID, "Merge Latvia into USSR"),
        (1111, USSR_REGION_ID, "Merge Lithuania into USSR"),
        (1112, USSR_REGION_ID, "Merge Estonia into USSR"),
        (1113, USSR_REGION_ID, "Merge Kaliningrad into USSR"),
        (1121, USSR_REGION_ID, "Merge S.Ukraine into USSR"),
        (1122, USSR_REGION_ID, "Merge Donbas into USSR"),
        (801, USSR_REGION_ID, "Merge St Petersburg into USSR"),
        (802, USSR_REGION_ID, "Merge Moscow into USSR"),
        (803, USSR_REGION_ID, "Merge W.Urals into USSR"),
        (804, USSR_REGION_ID, "Merge Volgograd into USSR"),
        (805, USSR_REGION_ID, "Merge N.Caucasus into USSR"),
        (806, USSR_REGION_ID, "Merge E.Siberia into USSR"),
        (807, USSR_REGION_ID, "Merge C.Siberia into USSR"),
        (808, USSR_REGION_ID, "Merge W.Siberia into USSR"),
        (809, USSR_REGION_ID, "Merge S.Ossetia into USSR"),
        (810, USSR_REGION_ID, "Merge Abkhazia into USSR"),
        (812, USSR_REGION_ID, "Merge Crimea into USSR"),
        (701, USSR_REGION_ID, "Merge Armenia into USSR"),
        (702, USSR_REGION_ID, "Merge Azerbaijan into USSR"),
        (799, USSR_REGION_ID, "Merge Georgia into USSR"),
        (704, USSR_REGION_ID, "Merge Kazakhstan into USSR"),
        (705, USSR_REGION_ID, "Merge Uzbekistan into USSR"),
        (706, USSR_REGION_ID, "Merge Turkmenistan into USSR"),
        (707, USSR_REGION_ID, "Merge Kyrgyzstan into USSR"),
        (708, USSR_REGION_ID, "Merge Tajikistan into USSR"),
        # Yugoslavia (1004), Cyprus (1116), Czechoslovakia (1109), Pakistan (910)
        (1001, YUGOSLAVIA_REGION_ID, "Merge Bosnia 1001 into Yugoslavia"),
        (1002, YUGOSLAVIA_REGION_ID, "Merge Serb Republic into Yugoslavia"),
        (1003, YUGOSLAVIA_REGION_ID, "Merge Croatia into Yugoslavia"),
        (1005, YUGOSLAVIA_REGION_ID, "Merge Montenegro into Yugoslavia"),
        (1006, YUGOSLAVIA_REGION_ID, "Merge Kosovo into Yugoslavia"),
        (1008, YUGOSLAVIA_REGION_ID, "Merge Slovenia into Yugoslavia"),
        (1098, YUGOSLAVIA_REGION_ID, "Merge Bosnia 1098 into Yugoslavia"),
        (1115, YUGOSLAVIA_REGION_ID, "Merge Macedonia into Yugoslavia"),
        (1117, CYPRUS_REGION_ID, "Merge Northern Cyprus into Cyprus"),
        (1108, CZECH_REGION_ID, "Merge Slovakia into Czechoslovakia"),
        (912, PAKISTAN_REGION_ID, "Merge East Pakistan into Pakistan"),
        # Syria (694), Yemen (696), Turkey (699), Sudan (308), India (989), China (1999)
        (607, SYRIA_REGION_ID, "Merge Mainland Syria into Syria"),
        (617, SYRIA_REGION_ID, "Merge ISIS into Syria"),
        (618, SYRIA_REGION_ID, "Merge Rojava into Syria"),
        (612, IRAQ_REGION_ID, "Merge Kurdistan into Iraq"),
        (609, TURKEY_REGION_ID, "Merge Turkey alt into Turkey"),
        (611, YEMEN_REGION_ID, "Merge N.Yemen into Yemen"),
        (619, UK_REGION_ID, "Aden Protectorate under UK"),
        (620, YEMEN_REGION_ID, "Merge Houthi into Yemen"),
        (109, UK_REGION_ID, "Suez Canal Zone under UK"),
        (313, SUDAN_REGION_ID, "Merge South Sudan into Sudan"),
        (906, 989, "Merge West India into India"),
        (1903, 1999, "Merge S.China into China"),
        (1904, 1999, "Merge N.China into China"),
        # Unite Gaza (502) & West Bank (504) into Palestine (599) BEFORE carving UN Partition
        (502, PALESTINE_REGION_ID, "Unite Gaza into Palestine 599"),
        (504, PALESTINE_REGION_ID, "Unite West Bank into Palestine 599"),
    ]
    for src_r, dst_r, cmt in day0_merges:
        add_ev(0, 8, reg=src_r, other_reg=dst_r, i0=1, i1=1, i2=1, prio=98, comment=cmt)

    # Return Golan Heights hexes to Syria (694) on Day 0
    for gx, gy in [(1049, 249), (1049, 250), (1049, 251), (1050, 249), (1050, 250)]:
        add_ev(0, 44, reg=ISRAEL_REGION_ID, other_reg=SYRIA_REGION_ID, i0=gx, i1=gy, i2=0, i3=0, prio=96, comment=f"Return Golan to Syria ({gx},{gy})")

    # UN Partition Plan (Nov 29, 1947) Individual Hex Transfers (eventid=44, single-hex mode)
    # Give Israel (501) Eastern Galilee/Jezreel, Haifa/Coastal Plain, West Jerusalem, and Negev
    for ix, iy in [(1048, 250), (1048, 251), (1048, 252), (1047, 252), (1046, 256), (1048, 257), (1048, 260), (1049, 260)]:
        add_ev(0, 44, reg=PALESTINE_REGION_ID, other_reg=ISRAEL_REGION_ID, i0=ix, i1=iy, i2=0, i3=0, prio=94, comment=f"UN Partition Israel ({ix},{iy})")
    add_hex_rect(0, PALESTINE_REGION_ID, ISRAEL_REGION_ID, 1045, 251, 1047, 255, 94, "UN Partition Coastal Plain", exclude=[(1047, 251), (1045, 251)])
    add_hex_rect(0, PALESTINE_REGION_ID, ISRAEL_REGION_ID, 1046, 261, 1049, 268, 94, "UN Partition Negev")

    # Give Palestine (599) Western Galilee/Acre/Nazareth, Samaria/East Jerusalem, Judea/Hebron, Beersheba, Gaza coast
    pal_explicit = [
        (1046, 250), (1047, 250), (1047, 251),
        (1048, 254), (1048, 255), (1049, 254), (1049, 255), (1049, 256),
        (1047, 258), (1048, 258), (1049, 257), (1049, 258), (1047, 259), (1048, 259), (1049, 259),
        (1047, 260),
    ]
    for px, py in pal_explicit:
        add_ev(0, 44, reg=ISRAEL_REGION_ID, other_reg=PALESTINE_REGION_ID, i0=px, i1=py, i2=0, i3=0, prio=92, comment=f"UN Partition Palestine ({px},{py})")
    add_hex_rect(0, ISRAEL_REGION_ID, PALESTINE_REGION_ID, 1043, 256, 1045, 260, 92, "UN Partition Gaza-Isdud Strip")

    # British Mandate Haifa Enclave (Nov 29, 1947 -> May 14, 1948 Evacuation)
    add_ev(0, 44, reg=ISRAEL_REGION_ID, other_reg=UK_REGION_ID, i0=1045, i1=251, i2=0, i3=0, prio=91, comment="British Mandate Haifa Port Enclave")
    add_ev(0, 10, param=2, reg=UK_REGION_ID, i0=0, i1=2, i2=1045, i3=251, prio=89, comment="British Haifa Mandate Garrison")

    # Confirm 1947 World Leaders on Day 0
    day0_leaders = [
        (ISRAEL_REGION_ID, 318, "Confirm David Ben-Gurion"),
        (PALESTINE_REGION_ID, 4508, "Confirm Amin al-Husseini"),
        (JORDAN_REGION_ID, 648, "Confirm King Abdullah I"),
        (EGYPT_REGION_ID, 413, "Confirm King Farouk"),
        (SYRIA_REGION_ID, 4509, "Confirm Shukri al-Quwatli"),
        (LEBANON_REGION_ID, 4511, "Confirm Bechara El Khoury"),
        (IRAQ_REGION_ID, 388, "Confirm King Faisal II"),
        (SAUDI_REGION_ID, 404, "Confirm Ibn Saud"),
        (USSR_REGION_ID, 200, "Confirm Joseph Stalin"),
        (USA_REGION_ID, 100, "Confirm Harry Truman"),
        (UK_REGION_ID, 410, "Confirm Clement Attlee"),
        (YUGOSLAVIA_REGION_ID, 336, "Confirm Josip Tito"),
        (989, 341, "Confirm Jawaharlal Nehru"),
        (1999, 310, "Confirm Mao Zedong"),
    ]
    for lreg, lid, cmt in day0_leaders:
        add_ev(0, 20, reg=lreg, i0=lid, prio=88, comment=cmt)

    add_ev(0, 1, param=4000, reg=ISRAEL_REGION_ID, notif_human=1, prio=85, comment="Opening News: UN Resolution 181")
    add_ev(0, 2, reg=PALESTINE_REGION_ID, other_reg=ISRAEL_REGION_ID, not_ally=1, i0=1, prio=80, comment="Civil War: Palestine vs Israel")
    add_ev(0, 68, param=1, reg=PALESTINE_REGION_ID, i0=2, i1=25, i2=1048, i3=257, prio=75, comment="AI Hotspot: West Jerusalem")
    add_ev(0, 68, param=1, reg=ISRAEL_REGION_ID, i0=2, i1=25, i2=1049, i3=256, prio=75, comment="AI Hotspot: Jerusalem Corridor")

    # Helper conditions
    isr_alive = add_ev(0, 45, reg=ISRAEL_REGION_ID, i0=9, i1=5, persist=1, prio=99, comment="COND: Israel 501 isAlive")
    isr_human = add_ev(0, 45, reg=ISRAEL_REGION_ID, i0=14, i1=0, persist=1, prio=99, comment="COND: Israel 501 isHuman")
    uk_alive = add_ev(0, 45, reg=UK_REGION_ID, i0=9, i1=5, persist=1, prio=99, comment="COND: UK 1399 isAlive")
    ussr_alive = add_ev(0, 45, reg=USSR_REGION_ID, i0=9, i1=5, persist=1, prio=99, comment="COND: USSR 889 isAlive")

    def add_decision_fork(t_mins: int, news_id: int, label: str) -> Tuple[int, int]:
        acc_id = add_ev(
            t_mins, 59, param=news_id, reg=ISRAEL_REGION_ID,
            cond1=isr_alive, cond2=isr_human, prio=92,
            comment=f"FORK {label}",
        )
        dec_id = add_ev(
            t_mins + 2880, 45, reg=ISRAEL_REGION_ID, i0=9, i1=5,
            cond1=acc_id, cond_not=1, persist=1, prio=93,
            comment=f"COND: {label} Declined",
        )
        return acc_id, dec_id

    # === 1948 WAR OF INDEPENDENCE ===
    pal_alive = add_ev(event_minutes(1948, 1, 15), 45, reg=PALESTINE_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Palestine 599 isAlive")
    add_ev(event_minutes(1948, 1, 15), 1, param=4001, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="News: Arab Liberation Army")
    add_ev(event_minutes(1948, 1, 15), 10, param=2, reg=PALESTINE_REGION_ID, i0=0, i1=2, i2=1047, i3=251, cond1=pal_alive, prio=75, comment="Spawn ALA at Nazareth")
    add_ev(event_minutes(1948, 1, 15), 10, param=1, reg=PALESTINE_REGION_ID, i0=0, i1=2, i2=1048, i3=255, cond1=pal_alive, prio=75, comment="Spawn ALA at Nablus")

    # Mar 31, 1948: Operation Hasida (First Czech Arms Flight)
    t_hasida = event_minutes(1948, 3, 31)
    add_ev(t_hasida, 1, param=4002, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="News: Operation Hasida")
    add_ev(t_hasida, 10, param=871, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=isr_alive, prio=75, comment="Spawn Hish arms from Hasida")
    add_ev(t_hasida, 14, reg=CZECH_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.25, f1=0.20, cond1=isr_alive, prio=70, comment="Czech-Israel Arms Relations")

    # Apr 6, 1948: Plan Dalet & Operation Nachshon
    t_nachshon = event_minutes(1948, 4, 6)
    add_ev(t_nachshon, 1, param=4003, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="News: Plan Dalet & Nachshon")
    add_ev(t_nachshon, 10, param=872, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=256, cond1=isr_alive, prio=75, comment="Spawn Harel Brigade")
    add_ev(t_nachshon, 10, param=878, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=256, cond1=isr_alive, prio=75, comment="Spawn Sandwich Convoy")
    add_ev(t_nachshon, 10, param=4873, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=257, cond1=isr_alive, prio=75, comment="Spawn Davidka Mortar")

    # May 14, 1948: British Withdrawal at Haifa & Declaration of Independence!
    t_indep = event_minutes(1948, 5, 14)
    add_ev(t_indep, 1, param=4041, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=91, comment="News: British Mandate Ends at Haifa")
    add_ev(t_indep, 44, reg=UK_REGION_ID, other_reg=ISRAEL_REGION_ID, i0=1045, i1=251, i2=0, i3=0, cond1=isr_alive, cond2=uk_alive, prio=91, comment="UK evacuates Haifa Port to Israel (1045,251)")
    add_ev(t_indep, 1, param=4004, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=90, comment="News: Declaration of Independence")
    add_ev(t_indep, 22, reg=ISRAEL_REGION_ID, i0=2603, cond1=isr_alive, prio=85, comment="Grant Tech: IDF Unified Command")
    add_ev(t_indep, 24, reg=ISRAEL_REGION_ID, f1=1.20, cond1=isr_alive, prio=80, comment="Independence Morale & Treasury Surge")
    add_ev(t_indep, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.35, f1=0.35, cond1=isr_alive, prio=75, comment="US Recognizes Israel")
    add_ev(t_indep, 14, reg=USSR_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.30, f1=0.25, cond1=isr_alive, prio=75, comment="USSR Recognizes Israel")

    # May 15, 1948: Arab League Invasion (Conditional not-ally!)
    t_inv = event_minutes(1948, 5, 15)
    add_ev(t_inv, 1, param=4005, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=92, comment="News: Five Arab Armies Invade")
    for inv_reg, inv_name in [
        (EGYPT_REGION_ID, "Egypt"),
        (JORDAN_REGION_ID, "Transjordan"),
        (SYRIA_REGION_ID, "Syria"),
        (LEBANON_REGION_ID, "Lebanon"),
        (IRAQ_REGION_ID, "Iraq"),
    ]:
        alive_id = add_ev(t_inv, 45, reg=inv_reg, i0=9, i1=5, persist=1, prio=95, comment=f"COND: {inv_name} alive")
        add_ev(t_inv, 2, reg=inv_reg, other_reg=ISRAEL_REGION_ID, not_ally=1, i0=4, cond1=isr_alive, cond2=alive_id, prio=85, comment=f"{inv_name} DoW Israel")
    add_ev(t_inv, 10, param=2, reg=IRAQ_REGION_ID, i0=0, i1=3, i2=1052, i3=255, prio=80, comment="Iraqi Expeditionary Force")
    add_ev(t_inv, 68, param=1, reg=EGYPT_REGION_ID, i0=2, i1=35, i2=1046, i3=255, prio=75, comment="Egyptian Target: Tel Aviv")
    add_ev(t_inv, 68, param=1, reg=JORDAN_REGION_ID, i0=2, i1=35, i2=1048, i3=257, prio=75, comment="Arab Legion Target: West Jerusalem")
    add_ev(t_inv, 68, param=1, reg=SYRIA_REGION_ID, i0=2, i1=30, i2=1048, i3=251, prio=75, comment="Syrian Target: Tiberias")

    # May 25, 1948: Operation Balak
    t_balak = event_minutes(1948, 5, 25)
    add_ev(t_balak, 1, param=4006, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=85, comment="News: Operation Balak")
    add_ev(t_balak, 10, param=9500, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=80, comment="101 Sqn Avia S-199")
    add_ev(t_balak, 10, param=4871, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=isr_alive, prio=80, comment="65mm Napoleonchik Guns")
    add_ev(t_balak, 10, param=879, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=isr_alive, prio=80, comment="M3 Zachlam Half-Tracks")

    # June 1948: First Truce & FORK 1 (Altalena Crisis: Ben-Gurion Mapai vs Begin Revisionist)
    add_ev(event_minutes(1948, 6, 11), 1, param=4007, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=75, comment="News: First UN Truce")
    t_alt = event_minutes(1948, 6, 22)
    alt_acc, alt_dec = add_decision_fork(t_alt, 4063, "Altalena Crisis")
    add_ev(t_alt + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.15, cond1=alt_acc, cond2=isr_alive, prio=78, comment="Altalena Unified IDF Morale Boost")
    add_ev(t_alt + 1440, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.15, f1=0.15, cond1=alt_acc, cond2=isr_alive, prio=74, comment="Altalena Unified IDF Western Goodwill")
    # Altalena Option B: Revisionist Coalition (Begin + Irgun/Lehi shock units)
    add_ev(t_alt + 2880, 1, param=4071, reg=ISRAEL_REGION_ID, cond1=alt_dec, cond2=isr_human, prio=88, comment="News: Revisionist Coalition Takes Power")
    add_ev(t_alt + 2880, 20, reg=ISRAEL_REGION_ID, i0=320, cond1=alt_dec, cond2=isr_human, prio=86, comment="Altalena: Begin Becomes PM in 1948")
    add_ev(t_alt + 2880, 22, reg=ISRAEL_REGION_ID, i0=2622, cond1=alt_dec, cond2=isr_human, prio=85, comment="Grant Tech: Revisionist Irgun-Lehi Doctrine")
    add_ev(t_alt + 2880, 10, param=882, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=alt_dec, cond2=isr_human, prio=82, comment="Altalena: Spawn Irgun Etzel Battalions")
    add_ev(t_alt + 2880, 10, param=883, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=257, cond1=alt_dec, cond2=isr_human, prio=82, comment="Altalena: Spawn Lehi Urban Commandos")
    add_ev(t_alt + 2880, 10, param=879, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=alt_dec, cond2=isr_human, prio=80, comment="Altalena: Extra Zachlam Half-Tracks")
    add_ev(t_alt + 2880, 10, param=4871, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=alt_dec, cond2=isr_human, prio=80, comment="Altalena: Extra 65mm Guns")
    add_ev(t_alt + 2880, 14, reg=UK_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.35, f1=-0.25, cond1=alt_dec, cond2=isr_human, prio=76, comment="Altalena Revisionist Friction vs UK")
    add_ev(t_alt + 2880, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.25, f1=-0.15, cond1=alt_dec, cond2=isr_human, prio=76, comment="Altalena Revisionist Friction vs USA")

    # July 9, 1948: Operation Danny & Mahal Armored Surge
    t_danny = event_minutes(1948, 7, 9)
    add_ev(t_danny, 1, param=4009, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=85, comment="News: Operation Danny & Mahal")
    add_ev(t_danny, 22, reg=ISRAEL_REGION_ID, i0=2602, cond1=isr_alive, prio=82, comment="Grant Tech: Mahal Overseas Recruitment")
    add_ev(t_danny, 10, param=873, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Mahal Volunteer Bn")
    add_ev(t_danny, 10, param=2861, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=251, cond1=isr_alive, prio=78, comment="Cromwell Tanks")
    add_ev(t_danny, 10, param=2860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Hotchkiss H-39 Tanks")
    add_ev(t_danny, 10, param=2862, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="M4A1 Meir Sherman")
    add_ev(t_danny, 10, param=9509, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="P-51D Mustang")
    add_ev(t_danny, 10, param=10874, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="103 Sqn Beaufighter")
    add_ev(t_danny, 10, param=12860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="69 Sqn B-17G")
    add_ev(t_danny, 10, param=14863, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="IAF C-47 Dakota Airlift")
    add_ev(t_danny, 10, param=5863, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="IDF Bofors 40mm AA Tel Aviv")

    # Dec 20, 1948: Operation Velveta (Spitfires) & Horev
    t_velv = event_minutes(1948, 12, 20)
    add_ev(t_velv, 1, param=4010, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="News: Operation Velveta")
    add_ev(t_velv, 10, param=9501, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="Czech Spitfires LF Mk IXe")
    add_ev(t_velv, 10, param=19864, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1045, i3=251, cond1=isr_alive, prio=78, comment="INS Haganah Corvette")

    # Apr 3, 1949: Rhodes Armistice Agreements (Smart Sandbox: diplomatic thaw + news, no forced white peace)
    t_rhodes = event_minutes(1949, 4, 3)
    add_ev(t_rhodes, 1, param=4011, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=85, comment="News: Rhodes Armistice Agreements")
    for ar_reg, ar_name in [(EGYPT_REGION_ID, "Egypt"), (LEBANON_REGION_ID, "Lebanon"), (JORDAN_REGION_ID, "Jordan"), (SYRIA_REGION_ID, "Syria")]:
        ar_alive = add_ev(t_rhodes, 45, reg=ar_reg, i0=9, i1=5, persist=1, prio=95, comment=f"COND: {ar_name} alive 1949")
        add_ev(t_rhodes, 14, reg=ISRAEL_REGION_ID, other_reg=ar_reg, f0=0.20, f1=0.15, cond1=isr_alive, cond2=ar_alive, prio=72, comment=f"Rhodes Armistice Thaw with {ar_name}")

    # Aug 29, 1949: USSR Atomic Bomb Test (RDS-1)
    t_rds1 = event_minutes(1949, 8, 29)
    add_ev(t_rds1, 1, param=4040, reg=USSR_REGION_ID, cond1=ussr_alive, prio=82, comment="News: USSR RDS-1 Atomic Bomb")
    add_ev(t_rds1, 22, reg=USSR_REGION_ID, i0=968, cond1=ussr_alive, prio=80, comment="USSR Unlocks Nuclear Weapons Production")
    add_ev(t_rds1, 22, reg=USSR_REGION_ID, i0=756, cond1=ussr_alive, prio=80, comment="USSR Unlocks Nuclear Weapons Test")

    # === GLOBAL DECOLONIZATION WAVES (1951 - 1975) ===
    decol_list = [
        (1951, 12, 24, LIBYA_REGION_ID, UK_REGION_ID, 2, "Libya"),
        (1953, 11, 9, 2104, FRANCE_REGION_ID, 2, "Cambodia"),
        (1953, 10, 22, 2105, FRANCE_REGION_ID, 2, "Laos"),
        (1956, 1, 1, SUDAN_REGION_ID, UK_REGION_ID, 1, "Sudan"),
        (1956, 3, 2, MOROCCO_REGION_ID, FRANCE_REGION_ID, 2, "Morocco"),
        (1956, 3, 20, TUNISIA_REGION_ID, FRANCE_REGION_ID, 1, "Tunisia"),
        (1957, 3, 6, 210, UK_REGION_ID, 1, "Ghana"),
        (1957, 8, 31, 2111, UK_REGION_ID, 2, "Malaysia"),
        (1960, 8, 16, CYPRUS_REGION_ID, UK_REGION_ID, 1, "Cyprus"),
        (1960, 10, 1, 201, UK_REGION_ID, 1, "Nigeria"),
        (1960, 1, 1, 204, FRANCE_REGION_ID, 1, "Cameroon"),
        (1960, 6, 26, 404, FRANCE_REGION_ID, 1, "Madagascar"),
        (1961, 6, 19, KUWAIT_REGION_ID, UK_REGION_ID, 2, "Kuwait"),
        (1962, 7, 5, ALGERIA_REGION_ID, FRANCE_REGION_ID, 4, "Algeria"),
        (1963, 12, 12, 301, UK_REGION_ID, 1, "Kenya"),
        (1965, 8, 9, 2113, UK_REGION_ID, 1, "Singapore"),
        (1971, 8, 15, BAHRAIN_REGION_ID, UK_REGION_ID, 2, "Bahrain"),
        (1971, 9, 3, QATAR_REGION_ID, UK_REGION_ID, 2, "Qatar"),
        (1971, 12, 2, UAE_REGION_ID, UK_REGION_ID, 2, "UAE"),
        (1975, 6, 25, 406, 1798, 4, "Mozambique"),
        (1975, 11, 11, 410, 1798, 4, "Angola"),
    ]
    add_ev(event_minutes(1960, 10, 1), 1, param=4044, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=76, comment="News: Decolonization Wave")
    for dy, dm, dd, col_reg, par_reg, gov_t, cname in decol_list:
        td = event_minutes(dy, dm, dd)
        c_al = add_ev(td, 45, reg=col_reg, i0=9, i1=5, persist=1, prio=94, comment=f"COND: {cname} alive")
        p_al = add_ev(td, 45, reg=par_reg, i0=9, i1=5, persist=1, prio=94, comment=f"COND: {cname} parent alive")
        add_ev(td, 18, reg=col_reg, other_reg=par_reg, i0=0, i1=gov_t, cond1=c_al, cond2=p_al, prio=78, comment=f"Independence of {cname}")

    # === ALIYAH WAVES & NATION BUILDING (1949 - 1991) ===
    aliyah_waves = [
        (1949, 6, 15, 4012, 45000, None, None, "Aliyah: Operation Magic Carpet (Yemen)"),
        (1951, 3, 15, 4014, 120000, 21002, (1046, 256), "Aliyah: Operation Ezra & Nehemiah (Iraq)"),
        (1956, 3, 1, 4016, 180000, 21533, (1047, 260), "Aliyah: North African Wave"),
        (1971, 4, 1, 4017, 160000, 21100, (1046, 255), "Aliyah: Soviet Jewry Wave"),
        (1984, 11, 21, 4018, 22000, None, None, "Aliyah: Operation Moses (Ethiopia)"),
        (1990, 1, 15, 4019, 650000, 21100, (1046, 251), "Aliyah: Great Post-Soviet Aliyah"),
        (1991, 5, 24, 4020, 25000, None, None, "Aliyah: Operation Solomon (Ethiopia)"),
    ]
    for y, m, d, nid, manpower, fac_id, fac_xy, cmt in aliyah_waves:
        tm = event_minutes(y, m, d)
        add_ev(tm, 1, param=nid, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment=cmt)
        add_ev(tm, 103, reg=ISRAEL_REGION_ID, i0=1, f0=float(manpower), cond1=isr_alive, prio=75, comment=f"{cmt} Manpower")
        if fac_id and fac_xy:
            add_ev(tm, 34, param=fac_id, reg=-1, i0=0, i1=1, i2=fac_xy[0], i3=fac_xy[1], cond1=isr_alive, prio=70, comment=f"{cmt} Facility")

    add_ev(event_minutes(1950, 7, 5), 1, param=4013, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="Law of Return")
    add_ev(event_minutes(1950, 7, 5), 22, reg=ISRAEL_REGION_ID, i0=2604, cond1=isr_alive, prio=76, comment="Unlock Law of Return Tech")

    # === FORK 2 (July 15, 1950): Cold War Superpower Alignment (West vs Red Star over Zion) ===
    t_align = event_minutes(1950, 7, 15)
    west_acc, sov_dec = add_decision_fork(t_align, 4064, "Cold War Alignment")
    # Western Alignment Bonus
    add_ev(t_align + 1440, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.25, f1=0.20, cond1=west_acc, cond2=isr_alive, prio=78, comment="West Alignment US Ties")
    add_ev(t_align + 1440, 14, reg=FRANCE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.25, f1=0.20, cond1=west_acc, cond2=isr_alive, prio=78, comment="West Alignment French Ties")
    # Soviet Alignment Path (Red Star over Zion)
    add_ev(t_align + 2880, 1, param=4072, reg=ISRAEL_REGION_ID, cond1=sov_dec, cond2=isr_human, prio=88, comment="News: Red Star Over Zion")
    add_ev(t_align + 2880, 22, reg=ISRAEL_REGION_ID, i0=2623, cond1=sov_dec, cond2=isr_human, prio=85, comment="Grant Tech: Mapam-Moscow Pact")
    add_ev(t_align + 2880, 14, reg=USSR_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.65, f1=0.55, cond1=sov_dec, cond2=isr_human, prio=80, comment="Soviet Pact USSR Relations")
    add_ev(t_align + 2880, 14, reg=CZECH_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.60, f1=0.50, cond1=sov_dec, cond2=isr_human, prio=80, comment="Soviet Pact Czech Relations")
    add_ev(t_align + 2880, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.45, f1=-0.35, cond1=sov_dec, cond2=isr_human, prio=78, comment="Soviet Pact US Rift")
    add_ev(t_align + 2880, 14, reg=UK_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.40, f1=-0.30, cond1=sov_dec, cond2=isr_human, prio=78, comment="Soviet Pact UK Rift")
    add_ev(t_align + 2880, 14, reg=FRANCE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.30, f1=-0.25, cond1=sov_dec, cond2=isr_human, prio=78, comment="Soviet Pact France Rift")
    # Early 1953 Soviet Aliyah + Custom Israeli-Soviet Arms Pipeline (1953 - 1985)
    t_sov53 = event_minutes(1953, 5, 1)
    add_ev(t_sov53, 103, reg=ISRAEL_REGION_ID, i0=1, f0=220000.0, cond1=sov_dec, cond2=isr_human, prio=78, comment="Early Soviet Aliyah Manpower")
    add_ev(t_sov53, 34, param=21100, reg=-1, i0=0, i1=1, i2=1046, i3=251, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet-Israeli Haifa Research Center")
    add_ev(t_sov53, 10, param=9514, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet Path: MiG-17F Sakeen-2")
    t_sov58 = event_minutes(1958, 6, 1)
    add_ev(t_sov58, 22, reg=ISRAEL_REGION_ID, i0=2624, cond1=sov_dec, cond2=isr_human, prio=80, comment="Grant Tech: IMI Eastern-Bloc Modernization")
    add_ev(t_sov58, 10, param=2869, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=260, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet Path: Tiran-S T-55")
    add_ev(event_minutes(1962, 6, 1), 10, param=9515, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet Path: MiG-21SM Shahak-S")
    add_ev(event_minutes(1968, 6, 1), 10, param=5862, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet Path: SA-6 Kinneret SAM")
    add_ev(event_minutes(1978, 6, 1), 10, param=2870, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet Path: Merkava-S T-72M")
    add_ev(event_minutes(1982, 6, 1), 10, param=884, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=251, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet Path: BMP-2 Zelda-S")
    add_ev(event_minutes(1985, 6, 1), 10, param=9516, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=sov_dec, cond2=isr_human, prio=76, comment="Soviet Path: MiG-29S Barak-S")

    t_lux = event_minutes(1952, 9, 10)
    add_ev(t_lux, 1, param=4015, reg=ISRAEL_REGION_ID, cond1=west_acc, cond2=isr_alive, prio=80, comment="Luxembourg Reparations")
    add_ev(t_lux, 24, reg=ISRAEL_REGION_ID, f1=1.25, cond1=west_acc, cond2=isr_alive, prio=75, comment="Reparations Economic Boost")
    add_ev(t_lux, 34, param=21055, reg=-1, i0=0, i1=1, i2=1046, i3=251, cond1=west_acc, cond2=isr_alive, prio=72, comment="Haifa Industrial Expansion")

    # June 1, 1953: Bedek Aviation / IAI Founded + Mosquitos
    t_iai = event_minutes(1953, 6, 1)
    add_ev(t_iai, 1, param=4042, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="News: Bedek Aviation Founded")
    add_ev(t_iai, 34, param=21211, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="IAI Aircraft Production at Lod/Tel Aviv")
    add_ev(t_iai, 10, param=10873, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=74, comment="DH.98 Mosquito FB.6")

    # Aug 1, 1953: Unit 101 / Paratroopers
    add_ev(event_minutes(1953, 8, 1), 1, param=4021, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=78, comment="Unit 101 Paratroopers")
    add_ev(event_minutes(1953, 8, 1), 10, param=875, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=isr_alive, prio=74, comment="Spawn Brigade 35 Paratroopers")

    # Sept 27, 1955: Czech-Egyptian Arms Deal & Franco-Israeli Arms Pivot
    t_cz = event_minutes(1955, 9, 27)
    egy55 = add_ev(t_cz, 45, reg=EGYPT_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Egypt alive 1955")
    add_ev(t_cz, 1, param=4043, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=egy55, prio=82, comment="News: Czech-Egyptian Arms Deal")
    add_ev(t_cz, 10, param=2154, reg=EGYPT_REGION_ID, i0=0, i1=3, i2=1041, i3=261, cond1=egy55, prio=76, comment="Egypt T-34/85 Shipment")
    add_ev(t_cz, 10, param=9331, reg=EGYPT_REGION_ID, i0=0, i1=2, i2=1027, i3=266, cond1=egy55, prio=76, comment="Egypt MiG-17 Fresco Wing")
    add_ev(t_cz, 10, param=12137, reg=EGYPT_REGION_ID, i0=0, i1=1, i2=1027, i3=266, cond1=egy55, prio=76, comment="Egypt IL-28 Beagle Bombers")
    add_ev(t_cz, 14, reg=FRANCE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.40, f1=0.35, cond1=west_acc, cond2=isr_alive, prio=76, comment="Franco-Israeli Arms Partnership")
    add_ev(t_cz, 14, reg=UK_REGION_ID, other_reg=EGYPT_REGION_ID, f0=0.35, f1=0.25, cond1=sov_dec, cond2=egy55, prio=74, comment="Soviet Israel Alt: Egypt Pivots West")

    # July 26, 1956: Suez Nationalization & FORK 3 (Oct 29, 1956 Operation Musketeer)
    egy_alive = add_ev(event_minutes(1956, 7, 26), 45, reg=EGYPT_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Egypt alive 1956")
    suez_alive = add_ev(event_minutes(1956, 7, 26), 45, reg=SUEZ_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Suez Zone alive")
    add_ev(event_minutes(1956, 7, 26), 1, param=4022, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=egy_alive, prio=80, comment="News: Suez Nationalized")
    add_ev(event_minutes(1956, 7, 26), 8, reg=SUEZ_REGION_ID, other_reg=EGYPT_REGION_ID, i0=1, i1=1, i2=1, cond1=egy_alive, cond2=suez_alive, prio=75, comment="Egypt annexes Suez Zone")

    t_kadesh = event_minutes(1956, 10, 29)
    pal56 = add_ev(t_kadesh, 45, reg=PALESTINE_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Palestine alive 1956")
    add_ev(t_kadesh, 14, reg=EGYPT_REGION_ID, other_reg=ISRAEL_REGION_ID, not_ally=1, f0=-0.55, f1=-0.45, cond1=isr_alive, cond2=egy_alive, prio=78, comment="Sinai Crisis Escalation vs Egypt")
    add_ev(t_kadesh, 10, param=887, reg=EGYPT_REGION_ID, i0=0, i1=1, i2=1041, i3=261, cond1=isr_alive, cond2=egy_alive, prio=76, comment="Egypt El-Sa'ka Commandos Sinai")
    add_ev(t_kadesh, 10, param=894, reg=PALESTINE_REGION_ID, i0=0, i1=2, i2=1044, i3=259, cond1=isr_alive, cond2=pal56, prio=76, comment="Fedayeen Cross-Border Raiders")
    suez_acc, suez_dec = add_decision_fork(t_kadesh, 4065, "Operation Musketeer")
    add_ev(t_kadesh + 1440, 2, reg=ISRAEL_REGION_ID, other_reg=EGYPT_REGION_ID, not_ally=1, i0=4, cond1=suez_acc, cond2=egy_alive, prio=84, comment="Musketeer: Israel Strikes Sinai")
    add_ev(t_kadesh + 1440, 10, param=875, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=suez_acc, cond2=isr_alive, prio=80, comment="Musketeer: Paratroopers Mitla Drop")
    add_ev(t_kadesh + 1440, 10, param=14864, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=suez_acc, cond2=isr_alive, prio=78, comment="Musketeer: Nord Noratlas Airlift")
    add_ev(t_kadesh + 1440, 10, param=18861, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1045, i3=251, cond1=suez_acc, cond2=isr_alive, prio=78, comment="Musketeer: INS Eilat K-40 Destroyer")
    add_ev(t_kadesh + 1440, 10, param=2863, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=260, cond1=suez_acc, cond2=isr_alive, prio=78, comment="Musketeer: Spawn AMX-13/75")
    add_ev(t_kadesh + 1440, 10, param=9502, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=suez_acc, cond2=isr_alive, prio=78, comment="Musketeer: Spawn Ouragan Jets")
    add_ev(t_kadesh + 1440, 14, reg=FRANCE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.35, f1=0.30, cond1=suez_acc, cond2=isr_alive, prio=76, comment="Musketeer: French Alliance Boost")
    add_ev(t_kadesh + 2880, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.25, f1=0.20, cond1=suez_dec, cond2=isr_human, prio=76, comment="Suez Defensive: US Goodwill")
    add_ev(t_kadesh + 2880, 24, reg=ISRAEL_REGION_ID, f1=1.15, cond1=suez_dec, cond2=isr_human, prio=76, comment="Suez Defensive: Trade Dividend")

    # 1958 Dimona & 1964 Water Carrier
    add_ev(event_minutes(1958, 1, 1), 1, param=4024, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=78, comment="Dimona Construction")
    add_ev(event_minutes(1958, 1, 1), 22, reg=ISRAEL_REGION_ID, i0=2608, cond1=isr_alive, prio=74, comment="Unlock Dimona Tech")
    add_ev(event_minutes(1964, 6, 10), 1, param=4025, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=78, comment="National Water Carrier")
    add_ev(event_minutes(1964, 6, 10), 22, reg=ISRAEL_REGION_ID, i0=2607, cond1=isr_alive, prio=74, comment="Unlock Water Carrier Tech")

    # June 5, 1967: FORK 4 (Operation Focus Preemptive Strike vs Hold Borders) & Arab Buildup
    t_67 = event_minutes(1967, 6, 5)
    add_ev(t_67, 14, reg=FRANCE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.35, f1=-0.25, cond1=west_acc, cond2=isr_alive, prio=75, comment="De Gaulle 1967 Arms Embargo")
    add_ev(t_67, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.35, f1=0.30, cond1=west_acc, cond2=isr_alive, prio=75, comment="US-Israel Strategic Alignment")

    egy67 = add_ev(t_67, 45, reg=EGYPT_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Egypt alive 1967")
    syr67 = add_ev(t_67, 45, reg=SYRIA_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Syria alive 1967")
    jor67 = add_ev(t_67, 45, reg=JORDAN_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Jordan alive 1967")
    for foe, f_alive, fname in [(EGYPT_REGION_ID, egy67, "Egypt"), (SYRIA_REGION_ID, syr67, "Syria"), (JORDAN_REGION_ID, jor67, "Jordan")]:
        add_ev(t_67, 14, reg=foe, other_reg=ISRAEL_REGION_ID, not_ally=1, f0=-0.65, f1=-0.50, cond1=isr_alive, cond2=f_alive, prio=76, comment=f"1967 Crisis Tension vs {fname}")
    add_ev(t_67, 10, param=2210, reg=EGYPT_REGION_ID, i0=0, i1=2, i2=1041, i3=261, cond1=egy67, prio=74, comment="Egypt Soviet T-55 Sinai")
    add_ev(t_67, 10, param=9156, reg=EGYPT_REGION_ID, i0=0, i1=2, i2=1027, i3=266, cond1=egy67, prio=74, comment="Egypt MiG-21 Wing")
    add_ev(t_67, 10, param=5601, reg=EGYPT_REGION_ID, i0=0, i1=2, i2=1032, i3=260, cond1=egy67, prio=74, comment="Egypt SA-2 Guideline SAM")
    add_ev(t_67, 10, param=19868, reg=EGYPT_REGION_ID, i0=0, i1=2, i2=1032, i3=260, cond1=egy67, prio=74, comment="Egypt Komar Styx Missile Boats")
    add_ev(t_67, 22, reg=ISRAEL_REGION_ID, i0=2627, cond1=isr_alive, prio=76, comment="Unlock Tech: Layered Medium-Range Air Defense")
    add_ev(t_67, 10, param=2210, reg=SYRIA_REGION_ID, i0=0, i1=2, i2=1052, i3=247, cond1=syr67, prio=74, comment="Syria Soviet T-55")
    add_ev(t_67, 10, param=9156, reg=SYRIA_REGION_ID, i0=0, i1=1, i2=1052, i3=246, cond1=syr67, prio=74, comment="Syria MiG-21")
    add_ev(t_67, 10, param=2209, reg=JORDAN_REGION_ID, i0=0, i1=2, i2=1052, i3=256, cond1=jor67, prio=74, comment="Jordan Centurion Brigades")

    focus_acc, focus_dec = add_decision_fork(t_67, 4066, "Operation Focus 1967")
    for foe, f_alive, fname in [(EGYPT_REGION_ID, egy67, "Egypt"), (SYRIA_REGION_ID, syr67, "Syria"), (JORDAN_REGION_ID, jor67, "Jordan")]:
        add_ev(t_67 + 1440, 2, reg=ISRAEL_REGION_ID, other_reg=foe, not_ally=1, i0=4, cond1=focus_acc, cond2=f_alive, prio=84, comment=f"Operation Focus DoW vs {fname}")
    add_ev(t_67 + 1440, 10, param=9504, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=focus_acc, cond2=isr_alive, prio=82, comment="Focus: Mirage IIICJ Shahak")
    add_ev(t_67 + 1440, 10, param=10875, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=focus_acc, cond2=isr_alive, prio=80, comment="Focus: Fouga Tzukit")
    add_ev(t_67 + 1440, 10, param=2864, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=260, cond1=focus_acc, cond2=isr_alive, prio=82, comment="Focus: Sho't Meteor")
    add_ev(t_67 + 1440, 10, param=2866, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=focus_acc, cond2=isr_alive, prio=82, comment="Focus: Magach 3")
    add_ev(t_67 + 1440, 10, param=9515, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=focus_acc, cond2=sov_dec, prio=80, comment="Focus Soviet Path: MiG-21SM Surge")
    # Hold Defensive Option B
    add_ev(t_67 + 2880, 10, param=5129, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=focus_dec, cond2=isr_human, prio=78, comment="1967 Defensive: TCM-20 AA Tel Aviv")
    add_ev(t_67 + 2880, 10, param=5129, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1048, i3=251, cond1=focus_dec, cond2=isr_human, prio=78, comment="1967 Defensive: TCM-20 AA Galilee")
    add_ev(t_67 + 2880, 10, param=5864, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=focus_dec, cond2=isr_human, prio=78, comment="1967 Defensive: MIM-23 Hawk SAM")
    add_ev(t_67 + 2880, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.20, f1=0.20, cond1=focus_dec, cond2=isr_human, prio=76, comment="1967 Defensive: US Goodwill")
    add_ev(t_67 + 2880, 14, reg=UK_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.20, f1=0.15, cond1=focus_dec, cond2=isr_human, prio=76, comment="1967 Defensive: UK Goodwill")

    # Nov 15, 1967: FORK 5 (Dimona Nuclear Ambiguity vs Open Nuclear Test)
    t_dim = event_minutes(1967, 11, 15)
    nuke_amb, nuke_open = add_decision_fork(t_dim, 4067, "Dimona Nuclear Doctrine")
    add_ev(t_dim + 1440, 22, reg=ISRAEL_REGION_ID, i0=2612, cond1=nuke_amb, cond2=isr_alive, prio=82, comment="Dimona Ambiguity Tech Unlock")
    add_ev(t_dim + 2880, 1, param=4073, reg=ISRAEL_REGION_ID, cond1=nuke_open, cond2=isr_human, prio=88, comment="News: Open Nuclear Test in Negev")
    add_ev(t_dim + 2880, 22, reg=ISRAEL_REGION_ID, i0=2612, cond1=nuke_open, cond2=isr_human, prio=84, comment="Open Test: Deterrence Tech")
    add_ev(t_dim + 2880, 22, reg=ISRAEL_REGION_ID, i0=968, cond1=nuke_open, cond2=isr_human, prio=84, comment="Open Test: Nuclear Weapons Production")
    add_ev(t_dim + 2880, 22, reg=ISRAEL_REGION_ID, i0=756, cond1=nuke_open, cond2=isr_human, prio=84, comment="Open Test: Nuclear Weapons Test")
    add_ev(t_dim + 2880, 10, param=8097, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1049, i3=261, cond1=nuke_open, cond2=isr_human, prio=80, comment="Open Test: Jericho I Battery")
    add_ev(t_dim + 2880, 10, param=8864, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1049, i3=261, cond1=nuke_open, cond2=isr_human, prio=80, comment="Open Test: Jericho II Prototype")
    add_ev(t_dim + 2880, 24, reg=ISRAEL_REGION_ID, f1=1.25, cond1=nuke_open, cond2=isr_human, prio=78, comment="Open Test: Deterrence Morale Surge")
    add_ev(t_dim + 2880, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.40, f1=-0.30, cond1=nuke_open, cond2=isr_human, prio=76, comment="Open Test: US Backlash")
    add_ev(t_dim + 2880, 14, reg=USSR_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.35, f1=-0.25, cond1=nuke_open, cond2=isr_human, prio=76, comment="Open Test: USSR Backlash")
    add_ev(t_dim + 2880, 14, reg=FRANCE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.30, f1=-0.20, cond1=nuke_open, cond2=isr_human, prio=76, comment="Open Test: French Backlash")

    # Boats of Cherbourg (Dec 25, 1969)
    add_ev(event_minutes(1969, 12, 25), 1, param=4027, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=82, comment="News: Boats of Cherbourg")
    add_ev(event_minutes(1969, 12, 25), 10, param=19865, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1045, i3=251, cond1=isr_alive, prio=78, comment="Spawn Sa'ar 3 Missile Boats")

    # Yom Kippur War (Oct 6, 1973) - Soviet SAM/Sagger Umbrella + Arab Invasion + Operation Nickel Grass
    t_73 = event_minutes(1973, 10, 6)
    egy73 = add_ev(t_73, 45, reg=EGYPT_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Egypt alive 1973")
    syr73 = add_ev(t_73, 45, reg=SYRIA_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Syria alive 1973")
    add_ev(t_73, 1, param=4028, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=88, comment="News: Yom Kippur War")
    for s_uid, s_reg, c_ev, sx, sy, s_cmt in [
        (5607, EGYPT_REGION_ID, egy73, 1032, 260, "Egypt SA-3 Goa SAM"),
        (5613, EGYPT_REGION_ID, egy73, 1041, 261, "Egypt SA-6 Gainful SAM"),
        (5310, EGYPT_REGION_ID, egy73, 1041, 261, "Egypt ZSU-23-4 Shilka"),
        (3358, EGYPT_REGION_ID, egy73, 1041, 261, "Egypt AT-3 Sagger Teams"),
        (6863, EGYPT_REGION_ID, egy73, 1032, 260, "Egypt Suez Crossing Bridge Engineers"),
        (2214, EGYPT_REGION_ID, egy73, 1041, 261, "Egypt T-62 Armor"),
        (409, EGYPT_REGION_ID, egy73, 1041, 261, "Egypt BMP-1 Mech Infantry"),
        (4602, EGYPT_REGION_ID, egy73, 1027, 266, "Egypt Scud Brigade"),
        (5613, SYRIA_REGION_ID, syr73, 1052, 247, "Syria SA-6 SAM"),
        (5310, SYRIA_REGION_ID, syr73, 1052, 247, "Syria ZSU-23-4 Shilka"),
        (3358, SYRIA_REGION_ID, syr73, 1052, 247, "Syria AT-3 Sagger Teams"),
        (2214, SYRIA_REGION_ID, syr73, 1052, 247, "Syria T-62 Armor"),
    ]:
        add_ev(t_73, 10, param=s_uid, reg=s_reg, i0=0, i1=2, i2=sx, i3=sy, cond1=isr_alive, cond2=c_ev, prio=82, comment=s_cmt)
    add_ev(t_73, 22, reg=EGYPT_REGION_ID, i0=2664, cond1=egy73, prio=78, comment="Egypt Unlock Operation Badr Doctrine")
    add_ev(t_73, 2, reg=EGYPT_REGION_ID, other_reg=ISRAEL_REGION_ID, not_ally=1, i0=4, cond1=isr_alive, cond2=egy73, prio=80, comment="1973 Egypt offensive")
    add_ev(t_73, 2, reg=SYRIA_REGION_ID, other_reg=ISRAEL_REGION_ID, not_ally=1, i0=4, cond1=isr_alive, cond2=syr73, prio=80, comment="1973 Syria offensive")

    t_ng = event_minutes(1973, 10, 14)
    add_ev(t_ng, 10, param=9505, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Nickel Grass: A-4H Skyhawk")
    add_ev(t_ng, 10, param=9506, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="Nickel Grass: F-4E Phantom")
    add_ev(t_ng, 10, param=14865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Nickel Grass: C-130H Karnaf")
    add_ev(t_ng, 10, param=5865, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="Nickel Grass: Chaparral Drakon SAM")
    add_ev(t_ng, 10, param=2865, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="Sho't Kal Gimel Golan")
    add_ev(t_ng, 10, param=4878, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="M109A2 Doher 155mm SPG")
    add_ev(t_ng, 10, param=14860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="CH-53D Yas'ur Helicopters")

    # Operation Entebbe (July 4, 1976) & First F-15A Baz (Dec 10, 1976)
    t_ent = event_minutes(1976, 7, 4)
    add_ev(t_ent, 1, param=4029, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=88, comment="News: Operation Entebbe")
    add_ev(t_ent, 10, param=876, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=80, comment="Spawn Sayeret Matkal")
    add_ev(t_ent, 10, param=14865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Entebbe: C-130H Karnaf Raid Flight")
    add_ev(t_ent, 10, param=14866, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Entebbe: B707 Re'em Aerial Tanker")
    add_ev(t_ent, 24, reg=ISRAEL_REGION_ID, f1=1.25, cond1=isr_alive, prio=76, comment="Entebbe Morale Surge")
    add_ev(event_minutes(1976, 12, 10), 10, param=9510, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=isr_alive, prio=78, comment="Deploy First F-15A Baz")

    # Camp David Accords (Mar 26, 1979) - FORK 6A (Accept Peace vs Reject & Fortify)
    t_cd = event_minutes(1979, 3, 26)
    egy79 = add_ev(t_cd, 45, reg=EGYPT_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Egypt alive 1979")
    cd_acc, cd_dec = add_decision_fork(t_cd, 4068, "Camp David Accords")
    add_ev(t_cd + 1440, 14, reg=ISRAEL_REGION_ID, other_reg=EGYPT_REGION_ID, f0=0.65, f1=0.50, cond1=cd_acc, cond2=egy79, prio=78, comment="Camp David Normalization")
    add_ev(t_cd + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.20, cond1=cd_acc, cond2=egy79, prio=76, comment="Camp David US Aid Dividend")
    add_ev(t_cd + 2880, 10, param=2229, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=260, cond1=cd_dec, cond2=isr_human, prio=78, comment="Fortify Sinai: Merkava Surge")
    add_ev(t_cd + 2880, 14, reg=EGYPT_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.40, f1=-0.30, cond1=cd_dec, cond2=egy79, prio=76, comment="Camp David Rejected Hostility")

    # Operation Opera (June 7, 1981) + F-16A Netz
    t_op = event_minutes(1981, 6, 7)
    irq81 = add_ev(t_op, 45, reg=IRAQ_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Iraq alive 1981")
    add_ev(t_op, 1, param=4031, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=irq81, prio=82, comment="News: Operation Opera (Osirak)")
    add_ev(t_op, 10, param=9511, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=west_acc, cond2=isr_alive, prio=78, comment="Deploy F-16A Netz Strike Flight")

    # Operation Peace for Galilee (June 6, 1982) + Syrian T-72/MiG-23 & Israeli AH-1S/Pereh
    t_82 = event_minutes(1982, 6, 6)
    syr82 = add_ev(t_82, 45, reg=SYRIA_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Syria alive 1982")
    add_ev(t_82, 1, param=4032, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=82, comment="News: Peace for Galilee")
    add_ev(t_82, 10, param=2229, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=251, cond1=isr_alive, prio=78, comment="Deploy Merkava Mk I")
    add_ev(t_82, 10, param=13912, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=251, cond1=isr_alive, prio=78, comment="Deploy Tadiran Mastiff UAV")
    add_ev(t_82, 10, param=13919, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Deploy E-2C Daya AWACS")
    add_ev(t_82, 10, param=6860, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=251, cond1=isr_alive, prio=76, comment="Deploy D9R Doobi Bulldozer")
    add_ev(t_82, 10, param=7860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy AH-1S Cobra Tzefa")
    add_ev(t_82, 10, param=3861, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=isr_alive, prio=76, comment="Deploy Pereh Tamuz")
    add_ev(t_82, 22, reg=SYRIA_REGION_ID, i0=2665, cond1=syr82, prio=76, comment="Syria Unlock Golan Deep-Defense")
    add_ev(t_82, 10, param=2875, reg=SYRIA_REGION_ID, i0=0, i1=2, i2=1052, i3=247, cond1=syr82, prio=75, comment="Syria Republican Guard T-72M1")
    add_ev(t_82, 10, param=9200, reg=SYRIA_REGION_ID, i0=0, i1=1, i2=1052, i3=246, cond1=syr82, prio=75, comment="Syria MiG-23 Flogger")

    # Aug 30, 1987: FORK 7 (IAI Lavi Fighter Program: Fund Domestic vs Cancel for US Aid)
    t_lavi = event_minutes(1987, 8, 30)
    lavi_acc, lavi_dec = add_decision_fork(t_lavi, 4070, "IAI Lavi Program")
    add_ev(t_lavi + 1440, 1, param=4074, reg=ISRAEL_REGION_ID, cond1=lavi_acc, cond2=isr_alive, prio=84, comment="News: IAI Lavi Block II Funded")
    add_ev(t_lavi + 1440, 22, reg=ISRAEL_REGION_ID, i0=2625, cond1=lavi_acc, cond2=isr_alive, prio=82, comment="Grant Tech: IAI Lavi Block II")
    add_ev(t_lavi + 1440, 34, param=21211, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=lavi_acc, cond2=isr_alive, prio=78, comment="Lavi Production Line Expansion")
    add_ev(t_lavi + 1440, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.20, f1=-0.15, cond1=lavi_acc, cond2=isr_alive, prio=74, comment="Lavi Funding US Trade Friction")
    add_ev(event_minutes(1992, 6, 1), 10, param=9517, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=lavi_acc, cond2=isr_alive, prio=80, comment="Deploy IAI Lavi Block II Squadrons")
    # Cancel Lavi for US Aid Package
    add_ev(t_lavi + 2880, 24, reg=ISRAEL_REGION_ID, f1=1.35, cond1=lavi_dec, cond2=isr_human, prio=80, comment="Cancel Lavi: US Defense Aid Windfall")
    add_ev(t_lavi + 2880, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.25, f1=0.20, cond1=lavi_dec, cond2=isr_human, prio=78, comment="Cancel Lavi: US Strategic Ties")
    add_ev(event_minutes(1996, 6, 1), 10, param=11860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=lavi_dec, cond2=isr_human, prio=78, comment="US Package: F-15I Ra'am Deep-Strike")
    add_ev(event_minutes(2004, 6, 1), 10, param=9512, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=lavi_dec, cond2=isr_human, prio=78, comment="US Package: Extra F-16I Sufa")

    # === 1990 - 2023+ MODERN ERA ===
    add_ev(event_minutes(1990, 2, 1), 22, reg=ISRAEL_REGION_ID, i0=2619, cond1=isr_alive, prio=74, comment="Unlock Silicon Wadi Tech")

    # Jan 18, 1991: Gulf War Scud Attacks & Patriot Shield
    t_gw = event_minutes(1991, 1, 18)
    irq91 = add_ev(t_gw, 45, reg=IRAQ_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Iraq alive 1991")
    add_ev(t_gw, 1, param=4045, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=84, comment="News: Gulf War Scuds & Patriots")
    add_ev(t_gw, 10, param=5652, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Patriot PAC-2 Tel Aviv")
    add_ev(t_gw, 10, param=5652, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=251, cond1=isr_alive, prio=78, comment="Patriot PAC-2 Haifa")
    add_ev(t_gw, 10, param=880, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy Achzarit Mk I APC")
    add_ev(t_gw, 10, param=6861, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy Puma Combat Eng APC")
    add_ev(t_gw, 10, param=13917, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy IAI Harpy SEAD Drone")
    add_ev(t_gw, 10, param=7861, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=76, comment="Deploy AH-64A Apache Peten")
    add_ev(t_gw, 10, param=9001, reg=IRAQ_REGION_ID, i0=0, i1=1, i2=1100, i3=247, cond1=isr_alive, cond2=irq91, prio=76, comment="Iraq Al-Hussein Scud Battery")

    # Sept 13, 1993: FORK 6B (Oslo Accords vs Security Expansion)
    t_oslo = event_minutes(1993, 9, 13)
    pal93 = add_ev(t_oslo, 45, reg=PALESTINE_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Palestine alive 1993")
    oslo_acc, oslo_dec = add_decision_fork(t_oslo, 4069, "Oslo Accords")
    add_ev(t_oslo + 1440, 14, reg=ISRAEL_REGION_ID, other_reg=PALESTINE_REGION_ID, f0=0.45, f1=0.35, cond1=oslo_acc, cond2=pal93, prio=76, comment="Oslo Normalization Step")
    add_ev(t_oslo + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.15, cond1=oslo_acc, cond2=isr_alive, prio=74, comment="Oslo Growth Dividend")
    add_ev(t_oslo + 2880, 10, param=880, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=257, cond1=oslo_dec, cond2=isr_human, prio=76, comment="Oslo Rejected: Achzarit Security Bn")
    add_ev(t_oslo + 2880, 10, param=881, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=257, cond1=oslo_dec, cond2=isr_human, prio=76, comment="Oslo Rejected: Nagmachon Security Bn")
    add_ev(t_oslo + 2880, 14, reg=PALESTINE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.40, f1=-0.35, cond1=oslo_dec, cond2=pal93, prio=74, comment="Oslo Rejected Hostility")

    # === 4 DYNAMIC ISRAELI CAMPAIGN OBJECTIVES (ev_type=59 + 45 + 61) ===
    # 1. Operation Nachshon: Hold West Jerusalem (1048,257) & East Jerusalem (1049,256)
    t_obj1 = event_minutes(1948, 4, 6)
    obj1 = add_ev(t_obj1, 59, param=4075, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=isr_human, prio=82, comment="OBJ1: Operation Nachshon")
    o1_c1 = add_ev(t_obj1, 45, reg=ISRAEL_REGION_ID, i0=8, i1=3, i2=1048, i3=257, cond1=obj1, persist=1, prio=80, comment="OBJ1 Own West Jerusalem")
    o1_c2 = add_ev(t_obj1, 45, reg=ISRAEL_REGION_ID, i0=8, i1=3, i2=1049, i3=256, cond1=obj1, persist=1, prio=80, comment="OBJ1 Own East Jerusalem")
    o1_done = add_ev(t_obj1, 61, reg=ISRAEL_REGION_ID, i0=obj1, i1=1, cond1=o1_c1, cond2=o1_c2, prio=78, comment="OBJ1 Complete Nachshon")
    add_ev(t_obj1, 24, reg=ISRAEL_REGION_ID, f1=1.18, cond1=o1_done, prio=76, comment="OBJ1 Reward Morale")
    add_ev(t_obj1, 10, param=872, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=257, cond1=o1_done, prio=76, comment="OBJ1 Reward Palmach Veteran")

    # 2. Operation Uvda: Hold Beersheba (1047,260) & Umm Rashrash (1049,268)
    t_obj2 = event_minutes(1948, 10, 15)
    obj2 = add_ev(t_obj2, 59, param=4076, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=isr_human, prio=82, comment="OBJ2: Operation Uvda")
    o2_c1 = add_ev(t_obj2, 45, reg=ISRAEL_REGION_ID, i0=8, i1=3, i2=1047, i3=260, cond1=obj2, persist=1, prio=80, comment="OBJ2 Own Beersheba")
    o2_c2 = add_ev(t_obj2, 45, reg=ISRAEL_REGION_ID, i0=8, i1=3, i2=1049, i3=268, cond1=obj2, persist=1, prio=80, comment="OBJ2 Own Umm Rashrash")
    o2_done = add_ev(t_obj2, 61, reg=ISRAEL_REGION_ID, i0=obj2, i1=1, cond1=o2_c1, cond2=o2_c2, prio=78, comment="OBJ2 Complete Uvda")
    add_ev(t_obj2, 34, param=21055, reg=-1, i0=0, i1=1, i2=1049, i3=268, cond1=o2_done, prio=76, comment="OBJ2 Reward Eilat Port Industry")
    add_ev(t_obj2, 24, reg=ISRAEL_REGION_ID, f1=1.15, cond1=o2_done, prio=76, comment="OBJ2 Reward Treasury")

    # 3. Greater Israel Objective (unlocked on Revisionist path): Hold Nablus (1048,255) & Golan (1049,250)
    t_obj3 = event_minutes(1948, 6, 25)
    obj3 = add_ev(t_obj3, 59, param=4077, reg=ISRAEL_REGION_ID, cond1=alt_dec, cond2=isr_human, prio=82, comment="OBJ3: Greater Israel")
    o3_c1 = add_ev(t_obj3, 45, reg=ISRAEL_REGION_ID, i0=8, i1=3, i2=1048, i3=255, cond1=obj3, persist=1, prio=80, comment="OBJ3 Own Nablus")
    o3_c2 = add_ev(t_obj3, 45, reg=ISRAEL_REGION_ID, i0=8, i1=3, i2=1049, i3=250, cond1=obj3, persist=1, prio=80, comment="OBJ3 Own Golan Heights")
    o3_done = add_ev(t_obj3, 61, reg=ISRAEL_REGION_ID, i0=obj3, i1=1, cond1=o3_c1, cond2=o3_c2, prio=78, comment="OBJ3 Complete Greater Israel")
    add_ev(t_obj3, 24, reg=ISRAEL_REGION_ID, f1=1.22, cond1=o3_done, prio=76, comment="OBJ3 Reward Mobilization")
    add_ev(t_obj3, 10, param=2865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=o3_done, prio=76, comment="OBJ3 Reward Sho't Kal")

    # 4. Strategic Deterrence & Silicon Wadi: Research Dimona (2608) & Silicon Wadi (2619)
    t_obj4 = event_minutes(1958, 1, 5)
    obj4 = add_ev(t_obj4, 59, param=4078, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=isr_human, prio=80, comment="OBJ4: Dimona & Silicon Wadi")
    o4_c1 = add_ev(t_obj4, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2608, cond1=obj4, persist=1, prio=78, comment="OBJ4 Knows Dimona Tech")
    o4_c2 = add_ev(t_obj4, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2619, cond1=obj4, persist=1, prio=78, comment="OBJ4 Knows Silicon Wadi Tech")
    o4_done = add_ev(t_obj4, 61, reg=ISRAEL_REGION_ID, i0=obj4, i1=1, cond1=o4_c1, cond2=o4_c2, prio=76, comment="OBJ4 Complete Tech Superpower")
    add_ev(t_obj4, 24, reg=ISRAEL_REGION_ID, f1=1.30, cond1=o4_done, prio=74, comment="OBJ4 Reward Economic Boom")

    # Oct 26, 1994: Israel-Jordan Peace Treaty
    t_jp = event_minutes(1994, 10, 26)
    jor94 = add_ev(t_jp, 45, reg=JORDAN_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Jordan alive 1994")
    add_ev(t_jp, 1, param=4047, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=jor94, prio=84, comment="News: Israel-Jordan Peace Treaty")
    add_ev(t_jp, 14, reg=ISRAEL_REGION_ID, other_reg=JORDAN_REGION_ID, f0=0.70, f1=0.60, cond1=isr_alive, cond2=jor94, prio=76, comment="Israel-Jordan Peace Normalization")

    # May 24, 2000: South Lebanon Pullback & Green Pine ABM Early-Warning Radars
    t_00 = event_minutes(2000, 5, 24)
    add_ev(t_00, 1, param=4048, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="News: South Lebanon Pullback")
    add_ev(t_00, 10, param=881, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1048, i3=257, cond1=isr_alive, prio=76, comment="Deploy Nagmachon Heavy APC")
    add_ev(t_00, 10, param=14862, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy UH-60L Yanshuf")
    add_ev(t_00, 34, param=21908, reg=-1, i0=0, i1=1, i2=1046, i3=256, cond1=isr_alive, prio=76, comment="Build Green Pine ABM Radar Center")
    add_ev(t_00, 34, param=21908, reg=-1, i0=0, i1=1, i2=1047, i3=252, cond1=isr_alive, prio=76, comment="Build Green Pine ABM Radar Galilee")

    # Feb 19, 2004: F-16I Sufa, F-15I Ra'am, Delilah, Sa'ar 5 & Merkava Mk IV Modernization
    t_04 = event_minutes(2004, 2, 19)
    add_ev(t_04, 1, param=4049, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=80, comment="News: F-16I Sufa & Merkava Mk IV")
    add_ev(t_04, 10, param=9512, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=76, comment="Deploy F-16I Sufa")
    add_ev(t_04, 10, param=11860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=76, comment="Deploy F-15I Ra'am Deep-Strike")
    add_ev(t_04, 10, param=8997, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy Delilah Cruise Missiles")
    add_ev(t_04, 10, param=18862, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1045, i3=251, cond1=isr_alive, prio=76, comment="Deploy Sa'ar 5 Stealth Corvette")
    add_ev(t_04, 10, param=2321, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=isr_alive, prio=76, comment="Deploy Merkava Mk IV")

    # July 12, 2006: Second Lebanon Crisis & Asymmetric Drone/Rocket Escalation
    t_06 = event_minutes(2006, 7, 12)
    leb06 = add_ev(t_06, 45, reg=LEBANON_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Lebanon alive 2006")
    pal06 = add_ev(t_06, 45, reg=PALESTINE_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Palestine alive 2006")
    add_ev(t_06, 1, param=4050, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=82, comment="News: Second Lebanon Crisis")
    add_ev(t_06, 10, param=7862, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=isr_alive, prio=76, comment="Deploy AH-64D Saraf")
    add_ev(t_06, 10, param=13914, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy Hermes 450 Zik Armed UAV")
    add_ev(t_06, 10, param=13920, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy G550 Eitam CAEW Radar")
    add_ev(t_06, 10, param=13921, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=76, comment="Deploy G550 Shavit ELINT")
    add_ev(t_06, 22, reg=LEBANON_REGION_ID, i0=2669, cond1=leb06, prio=76, comment="Lebanon Unlock Katyusha & Kornet-EM")
    add_ev(t_06, 22, reg=LEBANON_REGION_ID, i0=2670, cond1=leb06, prio=76, comment="Lebanon Unlock Heavy Rockets & Drones")
    add_ev(t_06, 10, param=4883, reg=LEBANON_REGION_ID, i0=0, i1=2, i2=1046, i3=248, cond1=isr_alive, cond2=leb06, prio=75, comment="Lebanon Fajr-5 Katyusha Battery")
    add_ev(t_06, 10, param=8853, reg=LEBANON_REGION_ID, i0=0, i1=2, i2=1046, i3=248, cond1=isr_alive, cond2=leb06, prio=75, comment="Lebanon Fajr-5 Interceptable Rocket Salvo")
    add_ev(t_06, 10, param=3863, reg=LEBANON_REGION_ID, i0=0, i1=2, i2=1046, i3=248, cond1=isr_alive, cond2=leb06, prio=75, comment="Lebanon Kornet-EM Ambush Team")
    add_ev(t_06, 10, param=9002, reg=LEBANON_REGION_ID, i0=0, i1=2, i2=1047, i3=245, cond1=isr_alive, cond2=leb06, prio=75, comment="Lebanon Ababil Attack Drone")
    add_ev(t_06, 22, reg=PALESTINE_REGION_ID, i0=2667, cond1=pal06, prio=76, comment="Palestine Unlock Qassam Rockets")
    add_ev(t_06, 22, reg=PALESTINE_REGION_ID, i0=2668, cond1=pal06, prio=76, comment="Palestine Unlock Tunnel Warfare")
    add_ev(t_06, 10, param=4881, reg=PALESTINE_REGION_ID, i0=0, i1=2, i2=1044, i3=259, cond1=isr_alive, cond2=pal06, prio=75, comment="Palestine Qassam Grad Launch Cell")
    add_ev(t_06, 10, param=8852, reg=PALESTINE_REGION_ID, i0=0, i1=2, i2=1044, i3=259, cond1=isr_alive, cond2=pal06, prio=75, comment="Palestine Qassam Interceptable Rocket Salvo")
    add_ev(t_06, 10, param=895, reg=PALESTINE_REGION_ID, i0=0, i1=2, i2=1044, i3=259, cond1=isr_alive, cond2=pal06, prio=75, comment="Palestine Tunnel Commando Cell")

    # Sept 6, 2007: Operation Orchard
    syr07 = add_ev(event_minutes(2007, 9, 6), 45, reg=SYRIA_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Syria alive 2007")
    add_ev(event_minutes(2007, 9, 6), 1, param=4051, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=syr07, prio=82, comment="News: Operation Orchard")

    # Dec 29, 2010: Tamar & Leviathan Gas Boom
    t_gas = event_minutes(2010, 12, 29)
    add_ev(t_gas, 1, param=4052, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=82, comment="News: Tamar & Leviathan Gas")
    add_ev(t_gas, 34, param=21010, reg=-1, i0=0, i1=1, i2=1045, i3=251, cond1=isr_alive, prio=76, comment="Mediterranean Gas Power Hub")
    add_ev(t_gas, 24, reg=ISRAEL_REGION_ID, f1=1.25, cond1=isr_alive, prio=75, comment="Gas Boom Treasury Surge")

    # April 7, 2011: Iron Dome Shield, Trophy Armor & Strategic UCAVs Operational
    t_idome = event_minutes(2011, 4, 7)
    add_ev(t_idome, 1, param=4053, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=86, comment="News: Iron Dome Operational")
    add_ev(t_idome, 22, reg=ISRAEL_REGION_ID, i0=2621, cond1=isr_alive, prio=82, comment="Unlock Iron Dome Tech")
    add_ev(t_idome, 22, reg=ISRAEL_REGION_ID, i0=2630, cond1=isr_alive, prio=80, comment="Unlock Trophy APS Tech")
    add_ev(t_idome, 22, reg=ISRAEL_REGION_ID, i0=2641, cond1=isr_alive, prio=80, comment="Unlock Strategic Armed UAV Tech")
    add_ev(t_idome, 10, param=5860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Iron Dome Tel Aviv")
    add_ev(t_idome, 10, param=5860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=78, comment="Iron Dome Beersheba")
    add_ev(t_idome, 34, param=21909, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Build Fixed Iron Dome City Shield Tel Aviv")
    add_ev(t_idome, 34, param=21909, reg=-1, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=78, comment="Build Fixed Iron Dome City Shield Beersheba")
    add_ev(t_idome, 10, param=2871, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=78, comment="Deploy Merkava Mk IVm Trophy")
    add_ev(t_idome, 10, param=10876, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Deploy IAI Eitan Heron TP UCAV")
    add_ev(t_idome, 10, param=8994, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Deploy IAI Harop Loitering Munition")

    # Dec 12, 2016 & Jan 18, 2017: F-35I Adir & Arrow 3
    t_f35 = event_minutes(2016, 12, 12)
    add_ev(t_f35, 1, param=4054, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=84, comment="News: F-35I Adir Arrives")
    add_ev(t_f35, 10, param=9513, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=80, comment="Deploy F-35I Adir at Nevatim")
    t_ar3 = event_minutes(2017, 1, 18)
    add_ev(t_ar3, 1, param=4055, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=84, comment="News: Arrow 3 Operational")
    add_ev(t_ar3, 10, param=5861, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=256, cond1=isr_alive, prio=80, comment="Deploy Arrow 3 Battery")
    add_ev(t_ar3, 34, param=21911, reg=-1, i0=0, i1=1, i2=1046, i3=256, cond1=isr_alive, prio=78, comment="Build Fixed Arrow 3/4 ABM Complex Center")
    add_ev(t_ar3, 34, param=21911, reg=-1, i0=0, i1=1, i2=1046, i3=251, cond1=isr_alive, prio=78, comment="Build Fixed Arrow 3/4 ABM Complex Haifa")

    # Sept 15, 2020: Abraham Accords
    t_ab = event_minutes(2020, 9, 15)
    add_ev(t_ab, 1, param=4056, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=86, comment="News: Abraham Accords")
    add_ev(t_ab, 24, reg=ISRAEL_REGION_ID, f1=1.18, cond1=isr_alive, prio=76, comment="Abraham Accords Economic Boost")
    for ab_reg, ab_name in [(UAE_REGION_ID, "UAE"), (BAHRAIN_REGION_ID, "Bahrain"), (MOROCCO_REGION_ID, "Morocco"), (SUDAN_REGION_ID, "Sudan")]:
        ab_al = add_ev(t_ab, 45, reg=ab_reg, i0=9, i1=5, persist=1, prio=95, comment=f"COND: {ab_name} alive 2020")
        add_ev(t_ab, 14, reg=ISRAEL_REGION_ID, other_reg=ab_reg, f0=0.65, f1=0.55, cond1=isr_alive, cond2=ab_al, prio=76, comment=f"Abraham Accords Normalization with {ab_name}")

    # April 14, 2024: Operation Iron Shield (Drone & Ballistic Barrage Crisis)
    t_shield24 = event_minutes(2024, 4, 14)
    irn24 = add_ev(t_shield24, 45, reg=IRAN_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Iran alive Apr 2024")
    usa24 = add_ev(t_shield24, 45, reg=USA_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: USA alive Apr 2024")
    jor24 = add_ev(t_shield24, 45, reg=JORDAN_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Jordan alive Apr 2024")
    uae24 = add_ev(t_shield24, 45, reg=UAE_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: UAE alive Apr 2024")
    add_ev(t_shield24, 22, reg=IRAN_REGION_ID, i0=2672, cond1=irn24, prio=80, comment="Iran Unlock Shahab Ballistic Corps")
    add_ev(t_shield24, 22, reg=IRAN_REGION_ID, i0=2673, cond1=irn24, prio=80, comment="Iran Unlock Shahed Drone Swarms")
    add_ev(t_shield24, 10, param=9050, reg=IRAN_REGION_ID, i0=0, i1=2, i2=0, i3=0, cond1=isr_alive, cond2=irn24, prio=78, comment="Iron Shield: Iran Shahed-136 Salvo")
    add_ev(t_shield24, 10, param=9059, reg=IRAN_REGION_ID, i0=0, i1=1, i2=0, i3=0, cond1=isr_alive, cond2=irn24, prio=78, comment="Iron Shield: Iran Shahab-3 MRBM")
    add_ev(t_shield24, 10, param=9060, reg=IRAN_REGION_ID, i0=0, i1=1, i2=0, i3=0, cond1=isr_alive, cond2=irn24, prio=78, comment="Iron Shield: Iran Fattah-1 Ballistic")
    sh_acc, sh_dec = add_decision_fork(t_shield24, 4091, "Operation Iron Shield 2024")
    add_ev(t_shield24 + 1440, 22, reg=ISRAEL_REGION_ID, i0=2661, cond1=sh_acc, cond2=isr_alive, prio=82, comment="Iron Shield: Unlock MEAD Coalition")
    add_ev(t_shield24 + 1440, 10, param=5867, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=sh_acc, cond2=isr_alive, prio=80, comment="Iron Shield: David's Sling Center")
    add_ev(t_shield24 + 1440, 10, param=5861, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=sh_acc, cond2=isr_alive, prio=80, comment="Iron Shield: Arrow 3 Negev")
    add_ev(t_shield24 + 1440, 34, param=21908, reg=-1, i0=0, i1=1, i2=1047, i3=260, cond1=sh_acc, cond2=isr_alive, prio=78, comment="Iron Shield: Build Negev Green Pine Radar")
    add_ev(t_shield24 + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.18, cond1=sh_acc, cond2=isr_alive, prio=76, comment="Iron Shield Coalition Morale Boost")
    add_ev(t_shield24 + 1440, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.22, f1=0.18, cond1=sh_acc, cond2=usa24, prio=74, comment="Iron Shield US Defense Pact Boost")
    add_ev(t_shield24 + 1440, 14, reg=JORDAN_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.15, f1=0.10, cond1=sh_acc, cond2=jor24, prio=74, comment="Iron Shield MEAD Jordan Coordination")
    add_ev(t_shield24 + 1440, 14, reg=UAE_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.18, f1=0.12, cond1=sh_acc, cond2=uae24, prio=74, comment="Iron Shield MEAD UAE Coordination")
    # Independent Strike-Back Option
    add_ev(t_shield24 + 2880, 10, param=11860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=sh_dec, cond2=isr_alive, prio=80, comment="Strike-Back: F-15I Ra'am Deep Strike")
    add_ev(t_shield24 + 2880, 10, param=8998, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=sh_dec, cond2=isr_alive, prio=78, comment="Strike-Back: Rampage Standoff Munitions")
    add_ev(t_shield24 + 2880, 34, param=21911, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=sh_dec, cond2=isr_alive, prio=78, comment="Strike-Back: Build Tel Aviv Arrow ABM Complex")
    add_ev(t_shield24 + 2880, 14, reg=IRAN_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.40, f1=-0.30, cond1=sh_dec, cond2=irn24, prio=74, comment="Strike-Back: Tehran Hostility Spike")

    # June 1, 2025: Iron Beam Laser, Merkava Mk V Barak & Regional Drone/Hypersonic Era
    t_25 = event_minutes(2025, 6, 1)
    irn25 = add_ev(t_25, 45, reg=IRAN_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Iran alive 2025")
    yem25 = add_ev(t_25, 45, reg=YEMEN_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Yemen alive 2025")
    add_ev(t_25, 1, param=4079, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=86, comment="News: Iron Beam & Merkava Mk V Barak")
    for tid_25, tcmt_25 in [
        (2632, "Carmel & Merkava Barak AI"),
        (2633, "Iron Beam Laser"),
        (2642, "Supersonic Standoff Missiles"),
        (2643, "Autonomous Drone Swarms"),
    ]:
        add_ev(t_25, 22, reg=ISRAEL_REGION_ID, i0=tid_25, cond1=isr_alive, prio=82, comment=f"Unlock 2025 Tech: {tcmt_25}")
    add_ev(t_25, 10, param=5868, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=80, comment="Deploy Iron Beam Laser Tel Aviv")
    add_ev(t_25, 10, param=5868, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=isr_alive, prio=80, comment="Deploy Iron Beam Laser North")
    add_ev(t_25, 34, param=21910, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Build Fixed Iron Beam Laser Dome Tel Aviv")
    add_ev(t_25, 34, param=21910, reg=-1, i0=0, i1=1, i2=1046, i3=251, cond1=isr_alive, prio=78, comment="Build Fixed Iron Beam Laser Dome Haifa")
    add_ev(t_25, 10, param=2872, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=isr_alive, prio=78, comment="Deploy Merkava Mk V Barak")
    add_ev(t_25, 10, param=18863, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1045, i3=251, cond1=isr_alive, prio=78, comment="Deploy Sa'ar 6 Magen C-Dome")
    add_ev(t_25, 10, param=8998, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=isr_alive, prio=78, comment="Deploy Rampage Supersonic Standoff")
    add_ev(t_25, 10, param=13918, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Deploy Skylark Micro-Drone Swarm")
    add_ev(t_25, 10, param=5867, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=256, cond1=isr_alive, prio=78, comment="Deploy David's Sling Barak-MX")
    # Iran & Yemen modern drone / ballistic deployments
    add_ev(t_25, 22, reg=IRAN_REGION_ID, i0=2673, cond1=irn25, prio=78, comment="Iran Unlock Armed UAVs & Shahed Swarms")
    add_ev(t_25, 22, reg=IRAN_REGION_ID, i0=2674, cond1=irn25, prio=78, comment="Iran Unlock Shahed-238 & Fattah Hypersonic")
    add_ev(t_25, 10, param=9050, reg=IRAN_REGION_ID, i0=0, i1=2, i2=0, i3=0, cond1=isr_alive, cond2=irn25, prio=76, comment="Iran Shahed-136 Swarm")
    add_ev(t_25, 10, param=13922, reg=IRAN_REGION_ID, i0=0, i1=1, i2=0, i3=0, cond1=isr_alive, cond2=irn25, prio=76, comment="Iran Mohajer-6 UAV")
    add_ev(t_25, 10, param=9060, reg=IRAN_REGION_ID, i0=0, i1=1, i2=0, i3=0, cond1=isr_alive, cond2=irn25, prio=76, comment="Iran Fattah-1 Hypersonic")
    add_ev(t_25, 22, reg=YEMEN_REGION_ID, i0=2675, cond1=yem25, prio=78, comment="Yemen Unlock Red Sea Anti-Ship Blockade")
    add_ev(t_25, 10, param=9063, reg=YEMEN_REGION_ID, i0=0, i1=2, i2=0, i3=0, cond1=isr_alive, cond2=yem25, prio=76, comment="Yemen Red Sea Anti-Ship Battery")

    # === v5 MOSSAD, SHABAK & UNIT 8200 ESPIONAGE ENGINE ===
    usa_alive = add_ev(0, 45, reg=USA_REGION_ID, i0=9, i1=5, persist=1, prio=99, comment="COND: USA 2989 isAlive")
    irn_alive = add_ev(0, 45, reg=IRAN_REGION_ID, i0=9, i1=5, persist=1, prio=99, comment="COND: Iran 601 isAlive")

    # Dec 13, 1949: Founding of Mossad & Shabak + Initial HaMidrasha & Security Bureau
    t_intel49 = event_minutes(1949, 12, 13)
    add_ev(t_intel49, 1, param=4090, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=84, comment="News: Mossad & Shabak Established")
    add_ev(t_intel49, 22, reg=ISRAEL_REGION_ID, i0=2646, cond1=isr_alive, prio=82, comment="Unlock Tech: Mossad Foreign Intelligence")
    add_ev(t_intel49, 22, reg=ISRAEL_REGION_ID, i0=2676, cond1=isr_alive, prio=82, comment="Unlock Tech: Shabak Security & Counter-Espionage")
    add_ev(t_intel49, 34, param=21905, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Build Mossad HaMidrasha HQ Tel Aviv")
    add_ev(t_intel49, 34, param=21906, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=isr_alive, prio=78, comment="Build Shabak Directorate Tel Aviv")

    # Rival Middle East Intelligence Agencies
    egy_intel54 = add_ev(event_minutes(1954, 7, 1), 45, reg=EGYPT_REGION_ID, i0=9, i1=5, persist=1, prio=94, comment="COND: Egypt alive 1954")
    add_ev(event_minutes(1954, 7, 1), 22, reg=EGYPT_REGION_ID, i0=2682, cond1=egy_intel54, prio=76, comment="Egypt Unlock Mukhabarat Intel")
    syr_intel63 = add_ev(event_minutes(1963, 3, 8), 45, reg=SYRIA_REGION_ID, i0=9, i1=5, persist=1, prio=94, comment="COND: Syria alive 1963")
    add_ev(event_minutes(1963, 3, 8), 22, reg=SYRIA_REGION_ID, i0=2683, cond1=syr_intel63, prio=76, comment="Syria Unlock Air Force Intel Directorate")
    add_ev(event_minutes(1984, 8, 18), 22, reg=IRAN_REGION_ID, i0=2684, cond1=irn_alive, prio=76, comment="Iran Unlock MOIS & Cyber Command")

    # Op 1 (May 11, 1960): Operation Finale (Eichmann Capture)
    t_eich = event_minutes(1960, 5, 11)
    eich_acc, eich_dec = add_decision_fork(t_eich, 4080, "Operation Finale (Eichmann)")
    add_ev(t_eich + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.18, cond1=eich_acc, cond2=isr_alive, prio=78, comment="Operation Finale Morale Surge")
    add_ev(t_eich + 1440, 10, param=924, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=eich_acc, cond2=isr_alive, prio=76, comment="Finale: Deploy Shabak/Yamam Team")
    add_ev(t_eich + 1440, 14, reg=UK_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.08, f1=-0.05, cond1=eich_acc, cond2=uk_alive, prio=72, comment="Finale Diplomatic Cooling UK")
    add_ev(t_eich + 2880, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.08, f1=0.05, cond1=eich_dec, cond2=usa_alive, prio=72, comment="Finale Extradition US Goodwill")

    # Op 2 (Mar 31, 1961): Shabak Counter-Spy — Israel Beer Ring
    t_beer = event_minutes(1961, 3, 31)
    beer_acc, beer_dec = add_decision_fork(t_beer, 4081, "Israel Beer Counter-Spy")
    add_ev(t_beer + 1440, 34, param=21906, reg=-1, i0=0, i1=1, i2=1046, i3=251, cond1=beer_acc, cond2=isr_alive, prio=78, comment="Shabak Directorate Haifa")
    add_ev(t_beer + 1440, 10, param=924, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=251, cond1=beer_acc, cond2=isr_alive, prio=76, comment="Deploy Shabak/Yamam Haifa")
    add_ev(t_beer + 1440, 14, reg=USSR_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.18, f1=-0.12, cond1=beer_acc, cond2=ussr_alive, prio=74, comment="Israel Beer USSR Friction")
    add_ev(t_beer + 2880, 24, reg=ISRAEL_REGION_ID, f1=1.05, cond1=beer_dec, cond2=isr_alive, prio=72, comment="Quiet Arrest Stability")

    # Op 3 (Feb 10, 1963): Eli Cohen — Our Man in Damascus
    t_cohen = event_minutes(1963, 2, 10)
    syr63 = add_ev(t_cohen, 45, reg=SYRIA_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Syria alive Feb 1963")
    cohen_acc, cohen_dec = add_decision_fork(t_cohen, 4082, "Eli Cohen Damascus")
    add_ev(t_cohen + 1440, 22, reg=ISRAEL_REGION_ID, i0=2677, cond1=cohen_acc, cond2=isr_alive, prio=80, comment="Unlock Tech: Mossad Caesarea & Kidon")
    add_ev(t_cohen + 1440, 10, param=1864, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=cohen_acc, cond2=isr_alive, prio=78, comment="Deploy Unit 504 HUMINT Galilee")
    add_ev(t_cohen + 1440, 34, param=21905, reg=-1, i0=0, i1=1, i2=1046, i3=254, cond1=cohen_acc, cond2=isr_alive, prio=76, comment="Expand Mossad HaMidrasha Facility")
    add_ev(t_cohen + 1440, 14, reg=SYRIA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.25, f1=-0.20, cond1=cohen_acc, cond2=syr63, prio=74, comment="Eli Cohen Syria Hostility")
    add_ev(t_cohen + 2880, 10, param=1864, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=cohen_dec, cond2=isr_alive, prio=74, comment="Cohen Extracted Unit 504 Team")

    # Op 4 (Aug 16, 1966): Operation Diamond — Captured '007' MiG-21F-13
    t_diam = event_minutes(1966, 8, 16)
    irq66 = add_ev(t_diam, 45, reg=IRAQ_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Iraq alive 1966")
    diam_acc, diam_dec = add_decision_fork(t_diam, 4083, "Operation Diamond MiG-21")
    add_ev(t_diam + 1440, 10, param=9519, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=diam_acc, cond2=isr_alive, prio=82, comment="Diamond: Deploy Captured 007 MiG-21")
    add_ev(t_diam + 1440, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.25, f1=0.20, cond1=diam_acc, cond2=usa_alive, prio=76, comment="Diamond: US Technical Intelligence Boost")
    add_ev(t_diam + 1440, 14, reg=IRAQ_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.35, f1=-0.25, cond1=diam_acc, cond2=irq66, prio=74, comment="Diamond: Iraq Diplomatic Fury")
    add_ev(t_diam + 2880, 24, reg=ISRAEL_REGION_ID, f1=1.05, cond1=diam_dec, cond2=isr_alive, prio=72, comment="Diamond Aborted Caution")

    # Op 5 (Dec 26, 1969): Operation Rooster 53 — Steal P-12 Radar
    t_roost = event_minutes(1969, 12, 26)
    egy69 = add_ev(t_roost, 45, reg=EGYPT_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Egypt alive Dec 1969")
    roost_acc, roost_dec = add_decision_fork(t_roost, 4084, "Operation Rooster 53")
    add_ev(t_roost + 1440, 22, reg=ISRAEL_REGION_ID, i0=2647, cond1=roost_acc, cond2=isr_alive, prio=82, comment="Rooster 53: Unlock Unit 8200 SIGINT")
    add_ev(t_roost + 1440, 34, param=21907, reg=-1, i0=0, i1=1, i2=1046, i3=256, cond1=roost_acc, cond2=isr_alive, prio=78, comment="Rooster 53: Build Unit 8200 Complex")
    add_ev(t_roost + 1440, 10, param=14860, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=roost_acc, cond2=isr_alive, prio=76, comment="Rooster 53: CH-53D Yas'ur Squadron")
    add_ev(t_roost + 1440, 14, reg=EGYPT_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.25, f1=-0.20, cond1=roost_acc, cond2=egy69, prio=74, comment="Rooster 53 Egypt Humiliation")
    add_ev(t_roost + 2880, 10, param=9505, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=roost_dec, cond2=isr_alive, prio=74, comment="Rooster Bombing Alternative")

    # Op 6 (Oct 15, 1972): Operation Wrath of God & Sky Marshals
    t_wog = event_minutes(1972, 10, 15)
    wog_acc, wog_dec = add_decision_fork(t_wog, 4085, "Wrath of God & Sky Marshals")
    add_ev(t_wog + 1440, 22, reg=ISRAEL_REGION_ID, i0=2679, cond1=wog_acc, cond2=isr_alive, prio=80, comment="Unlock Tech: El Al Aviation Security")
    add_ev(t_wog + 1440, 10, param=898, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=wog_acc, cond2=isr_alive, prio=78, comment="Deploy Mossad Kidon Cell")
    add_ev(t_wog + 1440, 10, param=924, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=wog_acc, cond2=isr_alive, prio=76, comment="Deploy Shabak/Yamam Counter-Terror")
    add_ev(t_wog + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.15, cond1=wog_acc, cond2=isr_alive, prio=76, comment="Wrath of God Resolve Boost")
    add_ev(t_wog + 1440, 14, reg=UK_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.10, f1=-0.05, cond1=wog_acc, cond2=uk_alive, prio=72, comment="Covert Pursuit European Friction")
    add_ev(t_wog + 2880, 34, param=21906, reg=-1, i0=0, i1=1, i2=1048, i3=257, cond1=wog_dec, cond2=isr_alive, prio=74, comment="Domestic Shabak Fortification Jerusalem")

    # Op 7 (Jan 19, 1983): Shabak Counter-Spy — Klingberg Mole
    t_kling = event_minutes(1983, 1, 19)
    kling_acc, kling_dec = add_decision_fork(t_kling, 4086, "Klingberg Counter-Spy")
    add_ev(t_kling + 1440, 22, reg=ISRAEL_REGION_ID, i0=2678, cond1=kling_acc, cond2=isr_alive, prio=80, comment="Unlock Tech: Duvdevan Mistaravim")
    add_ev(t_kling + 1440, 10, param=925, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=257, cond1=kling_acc, cond2=isr_alive, prio=78, comment="Deploy Duvdevan Mistaravim")
    add_ev(t_kling + 1440, 34, param=21906, reg=-1, i0=0, i1=1, i2=1046, i3=256, cond1=kling_acc, cond2=isr_alive, prio=76, comment="Build Shabak Directorate Rehovot")
    add_ev(t_kling + 1440, 14, reg=USSR_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.18, f1=-0.12, cond1=kling_acc, cond2=ussr_alive, prio=74, comment="Klingberg Case USSR Friction")
    add_ev(t_kling + 2880, 24, reg=ISRAEL_REGION_ID, f1=1.06, cond1=kling_dec, cond2=isr_alive, prio=72, comment="Controlled Double-Agent Payoff")

    # Op 8 (June 18, 2010): Operation Olympic Games (Stuxnet)
    t_stux = event_minutes(2010, 6, 18)
    stux_acc, stux_dec = add_decision_fork(t_stux, 4087, "Operation Olympic Games Stuxnet")
    add_ev(t_stux + 1440, 22, reg=ISRAEL_REGION_ID, i0=2650, cond1=stux_acc, cond2=isr_alive, prio=82, comment="Stuxnet: Unlock Unit 8200 Cyber Attack")
    add_ev(t_stux + 1440, 22, reg=ISRAEL_REGION_ID, i0=2680, cond1=stux_acc, cond2=isr_alive, prio=82, comment="Stuxnet: Unlock SCADA Cyber Sabotage")
    add_ev(t_stux + 1440, 10, param=1865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=stux_acc, cond2=isr_alive, prio=78, comment="Stuxnet: Unit 8200 Mobile SIGINT/EW")
    add_ev(t_stux + 1440, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.22, f1=0.18, cond1=stux_acc, cond2=usa_alive, prio=76, comment="Stuxnet Joint US Cyber Partnership")
    add_ev(t_stux + 1440, 14, reg=IRAN_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.40, f1=-0.30, cond1=stux_acc, cond2=irn_alive, prio=74, comment="Stuxnet Iran Shadow War Escalation")
    add_ev(t_stux + 2880, 24, reg=ISRAEL_REGION_ID, f1=1.08, cond1=stux_dec, cond2=isr_alive, prio=72, comment="Cyber Reserve Preservation")

    # Op 9 (April 30, 2018): Tehran Nuclear Archive Heist
    t_arch = event_minutes(2018, 4, 30)
    arch_acc, arch_dec = add_decision_fork(t_arch, 4088, "Tehran Nuclear Archive Heist")
    add_ev(t_arch + 1440, 10, param=898, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=arch_acc, cond2=isr_alive, prio=80, comment="Archive Heist: Kidon Raiders")
    add_ev(t_arch + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.18, cond1=arch_acc, cond2=isr_alive, prio=78, comment="Archive Heist Intel Dividend")
    add_ev(t_arch + 1440, 14, reg=USA_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=0.20, f1=0.18, cond1=arch_acc, cond2=usa_alive, prio=76, comment="Archive Presented to Washington")
    add_ev(t_arch + 1440, 14, reg=IRAN_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.35, f1=-0.25, cond1=arch_acc, cond2=irn_alive, prio=74, comment="Tehran Archive Fury")
    add_ev(t_arch + 2880, 10, param=13916, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=arch_dec, cond2=isr_alive, prio=74, comment="Satellite Recon Alternative")

    # Op 10 (Sept 17, 2024): Supply-Chain Communication Sabotage
    t_sup = event_minutes(2024, 9, 17)
    leb24 = add_ev(t_sup, 45, reg=LEBANON_REGION_ID, i0=9, i1=5, persist=1, prio=95, comment="COND: Lebanon alive Sept 2024")
    sup_acc, sup_dec = add_decision_fork(t_sup, 4089, "Supply-Chain Sabotage 2024")
    add_ev(t_sup + 1440, 22, reg=ISRAEL_REGION_ID, i0=2681, cond1=sup_acc, cond2=isr_alive, prio=82, comment="Unlock Tech: Supply-Chain Interdiction")
    add_ev(t_sup + 1440, 10, param=1865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=252, cond1=sup_acc, cond2=isr_alive, prio=78, comment="Deploy Unit 8200 Mobile EW North")
    add_ev(t_sup + 1440, 10, param=925, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=sup_acc, cond2=isr_alive, prio=78, comment="Deploy Duvdevan Northern Command")
    add_ev(t_sup + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.16, cond1=sup_acc, cond2=isr_alive, prio=76, comment="Supply-Chain Shock Surge")
    add_ev(t_sup + 1440, 14, reg=LEBANON_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.35, f1=-0.30, cond1=sup_acc, cond2=leb24, prio=74, comment="Supply-Chain Lebanon Hostility")
    add_ev(t_sup + 1440, 14, reg=IRAN_REGION_ID, other_reg=ISRAEL_REGION_ID, f0=-0.30, f1=-0.25, cond1=sup_acc, cond2=irn_alive, prio=74, comment="Supply-Chain Iran Hostility")
    add_ev(t_sup + 2880, 10, param=13921, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=sup_dec, cond2=isr_alive, prio=74, comment="Passive SIGINT Collection G550 Shavit")

    # === v7 IDF CABINET DIRECTIVES & ADDITIONAL CAMPAIGN OBJECTIVES (4092..4097) ===
    t_dir1 = event_minutes(1954, 5, 1)
    d1_acc, d1_dec = add_decision_fork(t_dir1, 4092, "IDF Doctrine Council 1954")
    add_ev(t_dir1 + 1440, 22, reg=ISRAEL_REGION_ID, i0=2626, cond1=d1_acc, cond2=isr_alive, prio=80, comment="Doctrine: Unlock Armored Combat Eng")
    add_ev(t_dir1 + 1440, 10, param=2863, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1047, i3=260, cond1=d1_acc, cond2=isr_alive, prio=78, comment="Doctrine: AMX-13/75 Regiment")
    add_ev(t_dir1 + 1440, 10, param=879, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=d1_acc, cond2=isr_alive, prio=76, comment="Doctrine: Zachlam Half-Tracks")
    add_ev(t_dir1 + 2880, 22, reg=ISRAEL_REGION_ID, i0=2636, cond1=d1_dec, cond2=isr_alive, prio=80, comment="Doctrine: Unlock IAF Strategic Airlift")
    add_ev(t_dir1 + 2880, 10, param=9502, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=d1_dec, cond2=isr_alive, prio=78, comment="Doctrine: MD-450 Ouragan Wing")
    add_ev(t_dir1 + 2880, 10, param=14864, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=d1_dec, cond2=isr_alive, prio=76, comment="Doctrine: Nord Noratlas Wing")

    t_dir2 = event_minutes(1973, 10, 7)
    d2_acc, d2_dec = add_decision_fork(t_dir2, 4093, "Tzav 8 Mobilization 1973")
    add_ev(t_dir2 + 1440, 22, reg=ISRAEL_REGION_ID, i0=2660, cond1=d2_acc, cond2=isr_alive, prio=82, comment="Tzav 8: Unlock Rapid Reserve Doctrine")
    add_ev(t_dir2 + 1440, 10, param=2865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=d2_acc, cond2=isr_alive, prio=78, comment="Tzav 8: Sho't Kal Reserve Brigade")
    add_ev(t_dir2 + 1440, 10, param=877, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1046, i3=255, cond1=d2_acc, cond2=isr_alive, prio=76, comment="Tzav 8: Galil Reserve Infantry")
    add_ev(t_dir2 + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.15, cond1=d2_acc, cond2=isr_alive, prio=74, comment="Tzav 8: National Unity Surge")
    add_ev(t_dir2 + 2880, 10, param=4878, reg=ISRAEL_REGION_ID, i0=0, i1=2, i2=1047, i3=260, cond1=d2_dec, cond2=isr_alive, prio=78, comment="Attrition: Doher 155mm SPG")
    add_ev(t_dir2 + 2880, 10, param=5865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1048, i3=251, cond1=d2_dec, cond2=isr_alive, prio=76, comment="Attrition: Chaparral Drakon SAM")

    t_dir3 = event_minutes(1992, 3, 1)
    d3_acc, d3_dec = add_decision_fork(t_dir3, 4094, "Economic Strategy 1992")
    add_ev(t_dir3 + 1440, 22, reg=ISRAEL_REGION_ID, i0=2655, cond1=d3_acc, cond2=isr_alive, prio=80, comment="Econ: Unlock Semiconductors & Quantum")
    add_ev(t_dir3 + 1440, 34, param=21100, reg=-1, i0=0, i1=1, i2=1046, i3=255, cond1=d3_acc, cond2=isr_alive, prio=76, comment="Econ: Tel Aviv Research Center")
    add_ev(t_dir3 + 1440, 24, reg=ISRAEL_REGION_ID, f1=1.20, cond1=d3_acc, cond2=isr_alive, prio=76, comment="Econ: Silicon Wadi Growth Boom")
    add_ev(t_dir3 + 2880, 22, reg=ISRAEL_REGION_ID, i0=2652, cond1=d3_dec, cond2=isr_alive, prio=80, comment="Econ: Unlock Defense Export Complex")
    add_ev(t_dir3 + 2880, 34, param=21055, reg=-1, i0=0, i1=1, i2=1046, i3=251, cond1=d3_dec, cond2=isr_alive, prio=76, comment="Econ: Haifa Heavy Industry")
    add_ev(t_dir3 + 2880, 10, param=880, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=d3_dec, cond2=isr_alive, prio=74, comment="Econ: Achzarit Mk I Batch")

    # Objective 5: The Layered Iron Shield (2621 + 2633)
    t_obj5 = event_minutes(2011, 5, 1)
    obj5 = add_ev(t_obj5, 59, param=4095, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=isr_human, prio=80, comment="OBJ5: Layered Iron Shield")
    o5_c1 = add_ev(t_obj5, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2621, cond1=obj5, persist=1, prio=78, comment="OBJ5 Knows Iron Dome")
    o5_c2 = add_ev(t_obj5, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2633, cond1=obj5, persist=1, prio=78, comment="OBJ5 Knows Iron Beam")
    o5_done = add_ev(t_obj5, 61, reg=ISRAEL_REGION_ID, i0=obj5, i1=1, cond1=o5_c1, cond2=o5_c2, prio=76, comment="OBJ5 Complete Iron Shield")
    add_ev(t_obj5, 34, param=21908, reg=-1, i0=0, i1=1, i2=1048, i3=251, cond1=o5_done, prio=76, comment="OBJ5 Reward Upper Galilee Green Pine")
    add_ev(t_obj5, 24, reg=ISRAEL_REGION_ID, f1=1.18, cond1=o5_done, prio=74, comment="OBJ5 Reward Shield Morale")

    # Objective 6: The Israeli Intelligence Triad (2677 + 2680)
    t_obj6 = event_minutes(1963, 4, 1)
    obj6 = add_ev(t_obj6, 59, param=4096, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=isr_human, prio=80, comment="OBJ6: Intelligence Triad")
    o6_c1 = add_ev(t_obj6, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2677, cond1=obj6, persist=1, prio=78, comment="OBJ6 Knows Mossad Caesarea")
    o6_c2 = add_ev(t_obj6, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2680, cond1=obj6, persist=1, prio=78, comment="OBJ6 Knows Olympic Games Cyber")
    o6_done = add_ev(t_obj6, 61, reg=ISRAEL_REGION_ID, i0=obj6, i1=1, cond1=o6_c1, cond2=o6_c2, prio=76, comment="OBJ6 Complete Intelligence Triad")
    add_ev(t_obj6, 10, param=898, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=o6_done, prio=76, comment="OBJ6 Reward Kidon Cell")
    add_ev(t_obj6, 10, param=1865, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1046, i3=255, cond1=o6_done, prio=76, comment="OBJ6 Reward Unit 8200 EW")

    # Objective 7: Eastern Med Energy & Naval Dominance (2654 + 2631)
    t_obj7 = event_minutes(2010, 12, 30)
    obj7 = add_ev(t_obj7, 59, param=4097, reg=ISRAEL_REGION_ID, cond1=isr_alive, cond2=isr_human, prio=80, comment="OBJ7: Med Energy & Naval")
    o7_c1 = add_ev(t_obj7, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2654, cond1=obj7, persist=1, prio=78, comment="OBJ7 Knows Offshore Gas")
    o7_c2 = add_ev(t_obj7, 45, reg=ISRAEL_REGION_ID, i0=21, i1=2631, cond1=obj7, persist=1, prio=78, comment="OBJ7 Knows David's Sling Barak-8")
    o7_done = add_ev(t_obj7, 61, reg=ISRAEL_REGION_ID, i0=obj7, i1=1, cond1=o7_c1, cond2=o7_c2, prio=76, comment="OBJ7 Complete Naval Dominance")
    add_ev(t_obj7, 10, param=18863, reg=ISRAEL_REGION_ID, i0=0, i1=1, i2=1045, i3=251, cond1=o7_done, prio=76, comment="OBJ7 Reward Sa'ar 6 Magen")
    add_ev(t_obj7, 24, reg=ISRAEL_REGION_ID, f1=1.22, cond1=o7_done, prio=74, comment="OBJ7 Reward Energy Treasury")

    # === HISTORICAL ISRAELI, REGIONAL & SUPERPOWER LEADER TRANSITIONS (1951 - 2022) ===
    isr_pm_events = [
        (1954, 1, 26, 4033, 4500, "PM Moshe Sharett"),
        (1955, 11, 3, 4034, 318, "PM David Ben-Gurion Returns"),
        (1963, 6, 26, 4035, 4501, "PM Levi Eshkol"),
        (1969, 3, 17, 4036, 319, "PM Golda Meir"),
        (1974, 6, 3, 4037, 4502, "PM Yitzhak Rabin"),
        (1977, 6, 20, 4038, 320, "PM Menahem Begin"),
        (1983, 10, 10, 4039, 321, "PM Yitzhak Shamir"),
        (1984, 9, 13, 4057, 4503, "PM Shimon Peres (1984)"),
        (1986, 10, 20, 4039, 321, "PM Yitzhak Shamir Returns"),
        (1992, 7, 13, 4037, 4502, "PM Yitzhak Rabin Returns"),
        (1995, 11, 4, 4057, 4503, "PM Shimon Peres (1995)"),
        (1996, 6, 18, 4058, 2110, "PM Benjamin Netanyahu (1996)"),
        (1999, 7, 6, 4059, 4513, "PM Ehud Barak"),
        (2001, 3, 7, 4060, 4512, "PM Ariel Sharon"),
        (2006, 4, 14, 4061, 4514, "PM Ehud Olmert"),
        (2009, 3, 31, 4058, 2110, "PM Benjamin Netanyahu (2009)"),
        (2021, 6, 13, 4062, 4257, "PM Naftali Bennett"),
        (2022, 7, 1, 4062, 3424, "PM Yair Lapid"),
        (2022, 12, 29, 4058, 2110, "PM Benjamin Netanyahu (2022)"),
    ]
    for y, m, d, nid, lid, cmt in isr_pm_events:
        tm = event_minutes(y, m, d)
        add_ev(tm, 1, param=nid, reg=ISRAEL_REGION_ID, cond1=isr_alive, prio=72, comment=f"News: {cmt}")
        add_ev(tm, 20, reg=ISRAEL_REGION_ID, i0=lid, cond1=isr_alive, prio=70, comment=cmt)

    world_leaders = [
        # Egypt, Jordan, Syria, Iraq, Palestine
        (1954, 11, 14, EGYPT_REGION_ID, 315, "Egypt: Nasser"),
        (1970, 10, 15, EGYPT_REGION_ID, 316, "Egypt: Sadat"),
        (1981, 10, 14, EGYPT_REGION_ID, 317, "Egypt: Mubarak"),
        (1951, 7, 20, JORDAN_REGION_ID, 411, "Jordan: King Talal"),
        (1952, 8, 11, JORDAN_REGION_ID, 390, "Jordan: King Hussein"),
        (1999, 2, 7, JORDAN_REGION_ID, 3527, "Jordan: King Abdullah II"),
        (1970, 11, 13, SYRIA_REGION_ID, 4510, "Syria: Hafez al-Assad"),
        (2000, 7, 17, SYRIA_REGION_ID, 2108, "Syria: Bashar al-Assad"),
        (1979, 7, 16, IRAQ_REGION_ID, 337, "Iraq: Saddam Hussein"),
        (1969, 2, 4, PALESTINE_REGION_ID, 4515, "Palestine: Yasser Arafat"),
        # USA
        (1953, 1, 20, USA_REGION_ID, 101, "USA: Eisenhower"),
        (1961, 1, 20, USA_REGION_ID, 102, "USA: Kennedy"),
        (1963, 11, 22, USA_REGION_ID, 103, "USA: Johnson"),
        (1969, 1, 20, USA_REGION_ID, 104, "USA: Nixon"),
        (1974, 8, 9, USA_REGION_ID, 105, "USA: Ford"),
        (1977, 1, 20, USA_REGION_ID, 106, "USA: Carter"),
        (1981, 1, 20, USA_REGION_ID, 107, "USA: Reagan"),
        (1989, 1, 20, USA_REGION_ID, 108, "USA: G.H.W. Bush"),
        (1993, 1, 20, USA_REGION_ID, 109, "USA: Clinton"),
        (2001, 1, 20, USA_REGION_ID, 110, "USA: G.W. Bush"),
        (2009, 1, 20, USA_REGION_ID, 111, "USA: Obama"),
        (2021, 1, 20, USA_REGION_ID, 2236, "USA: Biden"),
        # USSR / Russia
        (1953, 9, 7, USSR_REGION_ID, 202, "USSR: Khrushchev"),
        (1964, 10, 14, USSR_REGION_ID, 203, "USSR: Brezhnev"),
        (1982, 11, 12, USSR_REGION_ID, 204, "USSR: Andropov"),
        (1985, 3, 11, USSR_REGION_ID, 206, "USSR: Gorbachev"),
        (1991, 12, 25, USSR_REGION_ID, 207, "Russia: Yeltsin"),
        (2000, 5, 7, USSR_REGION_ID, 208, "Russia: Putin"),
        # UK & France
        (1951, 10, 26, UK_REGION_ID, 300, "UK: Churchill"),
        (1955, 4, 6, UK_REGION_ID, 4228, "UK: Anthony Eden"),
        (1979, 5, 4, UK_REGION_ID, 301, "UK: Margaret Thatcher"),
        (1958, 6, 1, FRANCE_REGION_ID, 302, "France: Charles de Gaulle"),
        (1981, 5, 21, FRANCE_REGION_ID, 304, "France: Francois Mitterrand"),
    ]
    for ly, lm, ld, wreg, wlid, wcmt in world_leaders:
        t_wl = event_minutes(ly, lm, ld)
        r_al = add_ev(t_wl, 45, reg=wreg, i0=9, i1=5, persist=1, prio=92, comment=f"COND: {wcmt} reg alive")
        add_ev(t_wl, 20, reg=wreg, i0=wlid, cond1=r_al, prio=70, comment=wcmt)

    lines.extend(ev)
    lines.append("&&END")
    return "\n".join(lines)


def build_localization_text() -> str:
    """Build Israel1948-Text.csv with FILETEXT, REGIONTEXT, TTRTEXT, UNITSTEXT, NEWSITEMSTEXT."""
    _, ttr_loc = build_ttrx_files()
    _, unit_loc = build_unit_files()
    _, news_loc = build_newsitems_and_loc()

    region_overrides = [
        (ISRAEL_REGION_ID, "Israel",
         "\\42 November 29, 1947: The UN General Assembly has voted for Resolution 181 to partition Mandate Palestine. Under a Western arms embargo, David Ben-Gurion and the Haganah must organize clandestine factories, hold the Jerusalem road, import Czech arms, and build the modern State of Israel from 1947 to 2023+.",
         "Israeli"),
        (PALESTINE_REGION_ID, "Palestine",
         "\\42 November 29, 1947: Rejecting the UN Partition Plan, Arab militias and volunteer formations mobilize across Samaria, Judea, Gaza, and Galilee.",
         "Palestinian"),
        (JORDAN_REGION_ID, "Transjordan",
         "\\42 The Hashemite Kingdom of Transjordan fields the disciplined British-trained Arab Legion under King Abdullah I.",
         "Jordanian"),
        (EGYPT_REGION_ID, "Egypt",
         "\\42 The Kingdom of Egypt commands the largest army and air force in the Arab League as tensions boil over Palestine and the Suez Canal.",
         "Egyptian"),
        (SYRIA_REGION_ID, "Syria",
         "\\42 Newly independent from French Mandate rule, Syria holds the Golan Heights and prepares to back the Arab Liberation Army.",
         "Syrian"),
        (LEBANON_REGION_ID, "Lebanon",
         "\\42 The Lebanese Republic balances delicate internal politics along Israel's northern border.",
         "Lebanese"),
        (IRAQ_REGION_ID, "Iraq",
         "\\42 Hashemite Iraq dispatches armored and infantry expeditionary brigades westward across Transjordan.",
         "Iraqi"),
        (USSR_REGION_ID, "Soviet Union",
         "\\42 The Union of Soviet Socialist Republics initially backs UN partition and permits Czechoslovak arms sales before pivoting during the Cold War.",
         "Soviet"),
        (CZECH_REGION_ID, "Czechoslovakia",
         "\\42 Czechoslovakia's surplus WWII arms depots prove decisive in Operation Hasida, Operation Balak, and Operation Velveta.",
         "Czechoslovak"),
        (YUGOSLAVIA_REGION_ID, "Yugoslavia",
         "\\42 The Federal People's Republic of Yugoslavia under Josip Broz Tito charts an independent communist course in the Balkans and permits Operation Velveta staging.",
         "Yugoslav"),
        (UK_REGION_ID, "United Kingdom",
         "\\42 Britain administers colonial territories worldwide and maintains a final Mandate enclave at Haifa Port until May 14, 1948.",
         "British"),
        (USA_REGION_ID, "United States",
         "\\42 President Harry Truman weighs Cold War strategy, the US nuclear monopoly, and rapid recognition of the nascent State of Israel.",
         "American"),
    ]

    parts: List[str] = [
        "// SCENARIO TEXT - Israel 1948",
        "&&FILETEXT, 0",
        'Israel 1948, "November 29, 1947 - Partition to Statehood", "\\42 On November 29, 1947, the UN General Assembly adopted Resolution 181. Lead Israel from the desperate days of the Haganah and 1948 War of Independence through Aliyah waves, Cold War flashpoints, and decades of nation-building."',
        "&&END",
        "",
        "&&REGIONTEXT, 0",
    ]
    for rid, name, desc, adj in region_overrides:
        parts.append(format_csv_row([rid, name, desc, "", adj]))
    parts.extend([
        "&&END",
        "",
        "&&TTRTEXT, 0",
        ttr_loc,
        "&&END",
        "",
        "&&UNITSTEXT, 0",
        unit_loc,
        "&&END",
        "",
        "&&NEWSITEMSTEXT, 0",
        news_loc,
        "&&END",
    ])
    return "\n".join(parts)


def build_scenario_definition() -> str:
    """Build Sandbox/Israel 1948.scenario with standard Cache/Israel1948.SAV + DLC Skin4/Styles."""
    cfg = load_mod_config()
    diff_str = DIFFICULTY_MAP.get(str(cfg.get("difficulty", "historic")), "2, 2, 2")
    music_val = str(cfg.get("map_music", 0))
    grey_val = "0" if cfg.get("color_portraits", True) else "1"
    return "\n".join([
        "// SCENARIO DEFINITION - Israel 1948: Partition to Statehood (DLC Edition)",
        "// ifset key: 0x01: Load CVP; 0x02: Load Rest of Source; 0x03: Load all; 0x04: Load Cache",
        "",
        "#ifset 0x01",
        '#include "Israel1948.CVP", "MAPS\\"',
        '#include "Israel1948.REGIONINCL", "MAPS\\"',
        '#include "Theatres.csv", "MAPS\\"',
        "#endifset",
        "",
        "#ifset 0x02",
        '#include "DEFAULT.UNIT", "MAPS\\DATA\\"',
        '#include "Israel1948.UNIT", "MAPS\\DATA\\"',
        '#include "DEFAULT.PPLX", "MAPS\\DATA\\"',
        '#include "Israel1948.PPLX", "MAPS\\DATA\\"',
        '#include "DEFAULT.TTRX", "MAPS\\DATA\\"',
        '#include "Israel1948.TTRX", "MAPS\\DATA\\"',
        '#include "DEFAULT.TERX", "MAPS\\DATA\\"',
        '#include "Israel1948.WMDATA", "MAPS\\DATA\\"',
        '#include "DEFAULT.PRF", "MAPS\\DATA\\"',
        '#include "DEFAULT.NEWSITEMS", "MAPS\\DATA\\"',
        '#include "AllSourceLoad.INI", "MAPS\\DATA\\"',
        "#endifset",
        "",
        "#ifset 0x02",
        "&&MAP",
        'mapfile "World2030"',
        "&&END",
        "",
        '#include "Israel1948.OOF", "MAPS\\"',
        '#include "Israel1948.OOB", "MAPS\\ORBATS\\"',
        '#include "AllLoad.INI", "INI\\"',
        "// Load custom DLC Styles & NewsItems after AllLoad.INI so defaults do not override them",
        '#include "Israel1948-Styles.csv"',
        '#include "Israel1948.NEWSITEMS", "MAPS\\DATA\\"',
        '#include "Israel1948.csv"',
        "#endifset",
        "",
        "#ifset 0x04",
        "&&SAV",
        'savfile "Israel1948"',
        "&&END",
        "#endifset",
        "",
        "#ifset 0x04",
        "// Reload custom DLC Styles & NewsItems after &&SAV + AllLoad.ini",
        '#include "Israel1948-Styles.csv"',
        '#include "Israel1948.NEWSITEMS", "MAPS\\DATA\\"',
        "#endifset",
        "",
        '#include "Israel1948_Regions.csv"',
        '#include "LocalText-Regions.csv", "", Y',
        '#include "Israel1948-Text.csv", "", Y',
        "",
        "&&GMC",
        "startymd:       1947, 11, 29",
        "defaultregion:  501",
        "scenarioid:     ISR48",
        f"difficulty:     {diff_str}",
        "resources:      2",
        "initialfunds:   1",
        "reservelimit:   ",
        "aistance:       ",
        "startyear:      ",
        "techtreedefault: 0",
        "nocapitalmove:  0",
        "regionequip:    1",
        "limitdareffect: 0",
        "limitmareffect: 0",
        "wminvolve:      1",
        "wmduse:         1",
        "fastbuild:      0",
        "govchoice:      1",
        "grouployaltymerge: 0",
        "groupresearchmerge: 1",
        "relationseffect: 2",
        "limitinscenario: 1",
        f"mapmusic:       {music_val}",
        "mapgui:         4",
        "mapsplash:      948",
        "campaigngame:   0",
        "victoryhex:     , ",
        "victorytech:    0",
        "regionallies:   ",
        "regionaxis:     ",
        "fastfwddays:    0.000",
        "svictorycond:   ",
        "gamelength:     ",
        "missilenolimit: 1",
        "alliedvictory:  1",
        "restricttechtrade: 0",
        "approvaleff:    2",
        "wmdeff:         1",
        "debtfree:       0",
        "noloypenalty:   0",
        "gamespeed:      0",
        "nosphere:       0",
        "spherenn:       3",
        "balliedrepairunit: 1",
        f"bgreyscalephoto: {grey_val}",
        "regioncolkeepmil: 1",
        "infectionlevel: 0",
        "bzombies:       0",
        "&&END",
    ])
