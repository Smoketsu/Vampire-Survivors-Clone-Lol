# daily_days.py: the daily TikTok clips, one add() per day, newest last (exec'd by make_specs2.py, which provides add()).
# add(date "YYYY-MM-DD", hook line (lowercase, no "!", about 50 characters at most), cuts (later shots the quick cut keeps),
#     [(stage id, seed, start game second, extra autotest args, what the frames were confirmed to show), ...])
# Rule from batch 1: every shot must show what the hook says. Do not repeat a hook from make_specs.py, batch2_days.py or here.
add("2026-11-28", "a t-rex showed up in my necromancer game", 3, [
    ("last_day", 6, 73, ["--spawn=tyrant@50x3"], "tyrants"),
    ("great_plain", 5, 74, ["--spawn=tyrant@50x3"], "tyrants"),
    ("last_day", 4, 73, ["--spawn=tyrant@50x3"], "tyrants"),
    ("fern_basin", 4, 74, ["--spawn=tyrant@50x3"], "tyrants")])
add("2026-11-29", "a giant wolf hunts my undead army", 3, [
    ("vigrid", 4, 76, ["--spawn=fenrir@50x2"], "fenrir"),
    ("valgard", 5, 76, ["--spawn=fenrir@50x2"], "fenrir"),
    ("barrow_fields", 6, 77, ["--spawn=fenrir@50x2"], "fenrir"),
    ("vigrid", 7, 77, ["--spawn=fenrir@50x2"], "fenrir")])
add("2026-11-30", "biblically accurate angels hunt my undead army", 3, [
    ("wheel_of_thrones", 4, 1050, [], "the Throne, a giant wheel of eyes (stage boss)"),
    ("wheel_of_thrones", 6, 78, ["--spawn=ophan@50x10"], "ophanim (wheels of eyes)"),
    ("wheel_of_thrones", 5, 1070, [], "the angel host under the Throne's light (the Throne itself at the frame's corner; seed 4 @1062 lost it entirely)"),
    ("empyrean", 6, 78, ["--spawn=ophan@50x10"], "ophanim")])
add("2026-12-01", "cerberus guards the underworld in my game", 2, [
    ("underworld", 4, 76, ["--spawn=cerberus@50"], "cerberus"),
    ("underworld", 6, 78, ["--spawn=cerberus@50"], "cerberus (he reaches the necromancer at ~78 s on this seed; seeds 5 and 7 kept him off screen)"),
    ("underworld", 4, 82, ["--spawn=cerberus@50"], "cerberus, later in the same run"),
    ("underworld", 6, 84, ["--spawn=cerberus@50"], "dropped from the cut (cuts = 2): he is at the frame's edge by now. Never list two back-to-back spans of one run (82 and 85 here made the long cut a second short)")])
# 2026-12-02 (spin-off, not an add(): Ossuary Tactics, "my skeletons vs the greek gods", Achilles / Zeus / Ares in three bands; spec daily/2026-12-02.json, cut by tools/make_trailer.py; board "full" at strengths 6e6 / 1e7 / 8e6 for waves 220 / 230 / 225 gives 10 s fights)
add("2026-12-03", "the army sent tanks after my undead", 3, [
    ("fort_kessler", 4, 72, ["--spawn=tank@50x2,attack_helicopter@50x2"], "a tank beside the necromancer"),
    ("fort_kessler", 6, 72, ["--spawn=tank@50x2,attack_helicopter@50x2"], "two tanks and an attack helicopter (seeds 5 and 7 kept the tanks at the frame's edge)"),
    ("fort_kessler", 4, 78, ["--spawn=tank@50x2,attack_helicopter@50x2"], "later in the same run"),
    ("fort_kessler", 6, 78, ["--spawn=tank@50x2,attack_helicopter@50x2"], "later in the same run")])
add("2026-12-04", "the oni came for my skeletons", 3, [
    ("province", 5, 74, ["--spawn=oni@50x4,shuten_doji@50"], "a column of oni and Shuten-doji (seed 4 showed only samurai)"),
    ("kurogane", 6, 74, ["--spawn=oni@50x4,shuten_doji@50"], "oni"),
    ("sun_road", 7, 74, ["--spawn=oni@50x4,shuten_doji@50"], "oni and Shuten-doji"),
    ("province", 5, 80, ["--spawn=oni@50x4,shuten_doji@50"], "later in the first run")])
# 2026-12-05 (spin-off, not an add(): Gravewatch, "tower defense but aliens abduct your towers", the Ark map at 2x from wave 10; spec daily/2026-12-05.json, cut by tools/make_trailer.py)
add("2026-12-06", "frost giants and fire giants in the same fight", 3, [
    ("barrow_fields", 7, 74, ["--spawn=frost_giant@50x3,muspel_giant@50x2"], "both kinds beside the necromancer"),
    ("vigrid", 4, 79, ["--spawn=frost_giant@50x3,muspel_giant@50x2"], "frost giants and fire giants (at 74 they were still at the frame's edge)"),
    ("valgard", 6, 79, ["--spawn=frost_giant@50x3,muspel_giant@50x2"], "fire giants"),
    ("vigrid", 5, 80, ["--spawn=frost_giant@50x3,muspel_giant@50x2"], "frost giants and fire giants")])
add("2026-12-07", "a giant vampire bat hunts my skeletons", 3, [
    ("castle_sanguis", 6, 76, ["--spawn=chiropteran_king@50"], "the Chiropteran King (seeds 4 and 5 never brought him into frame)"),
    ("castle_sanguis", 7, 76, ["--spawn=chiropteran_king@50"], "the Chiropteran King"),
    ("castle_sanguis", 6, 81, ["--spawn=chiropteran_king@50"], "later in the same run"),
    ("castle_sanguis", 7, 81, ["--spawn=chiropteran_king@50"], "later in the same run")])
# 2026-12-09 (spin-off, not an add(): Ossuary Tactics, "my skeletons vs the dinosaurs", Scarmaw / Old Ironbrow / Old Gravejaw in three bands; spec daily/2026-12-09.json; board "acts1314" at strengths 2e11 / 4e11 / 1e12 for waves 400 / 410 / 420 gives 10 s fights)
add("2026-12-08", "a kirin charges through my army", 3, [
    ("sun_road", 4, 76, ["--spawn=kirin@50"], "the Kirin"),
    ("sun_road", 5, 76, ["--spawn=kirin@50"], "the Kirin"),
    ("sun_road", 6, 76, ["--spawn=kirin@50"], "the Kirin"),
    ("sun_road", 7, 76, ["--spawn=kirin@50"], "the Kirin")])
add("2026-12-10", "the bog mother crawled out of the swamp", 3, [
    ("witchwood", 4, 76, ["--spawn=bog_mother@50"], "the Bog Mother (seed 6 never showed her, seed 7 kept her at the bottom edge)"),
    ("witchwood", 5, 76, ["--spawn=bog_mother@50"], "the Bog Mother"),
    ("witchwood", 4, 81, ["--spawn=bog_mother@50"], "later in the same run"),
    ("witchwood", 5, 81, ["--spawn=bog_mother@50"], "later in the same run")])
add("2026-12-11", "a sand colossus woke up in the necropolis", 3, [
    ("necropolis", 6, 76, ["--spawn=sand_colossus@50"], "the Sand Colossus in a mummy horde, beside the necromancer"),
    ("necropolis", 4, 76, ["--spawn=sand_colossus@50"], "the Sand Colossus"),
    ("necropolis", 7, 76, ["--spawn=sand_colossus@50"], "the Sand Colossus leading a column of mummies"),
    ("necropolis", 6, 81, ["--spawn=sand_colossus@50"], "later in the first run (seed 5 never showed him)")])
# 2026-12-12 (spin-off, not an add(): Gravewatch, "tower defense but the dinosaurs stampede", the Last Day map at 2x from wave 10; spec daily/2026-12-12.json, cut by tools/make_trailer.py)
add("2026-12-13", "a fallen seraph leads hell's army", 3, [
    ("pandemonium", 4, 76, ["--spawn=seraph_general@50,demon_brute@50x3"], "the Fallen Seraph General and demon brutes"),
    ("pandemonium", 5, 76, ["--spawn=seraph_general@50,demon_brute@50x3"], "the Fallen Seraph General and demon brutes"),
    ("pandemonium", 6, 76, ["--spawn=seraph_general@50,demon_brute@50x3"], "the Fallen Seraph General and demon brutes"),
    ("pandemonium", 7, 76, ["--spawn=seraph_general@50,demon_brute@50x3"], "the Fallen Seraph General and demon brutes")])
add("2026-12-14", "pirates boarded my undead army", 3, [
    ("galleon", 5, 76, ["--spawn=old_hollow_eye@50,boarding_bruiser@50x4,swashbuckler@50x6"], "columns of swashbucklers and two boarding bruisers on the galleon's deck"),
    ("cutter", 6, 76, ["--spawn=old_hollow_eye@50,boarding_bruiser@50x4,swashbuckler@50x6"], "a pirate crew on the cutter"),
    ("maelstrom", 7, 76, ["--spawn=old_hollow_eye@50,boarding_bruiser@50x4,swashbuckler@50x6"], "bruisers and swashbucklers on the Maelstrom's deck"),
    ("galleon", 5, 81, ["--spawn=old_hollow_eye@50,boarding_bruiser@50x4,swashbuckler@50x6"], "later in the first run (seed 4 had few pirates in frame)")])
add("2026-12-15", "the forest itself came for my skeletons", 3, [
    ("fae_court", 6, 76, ["--spawn=treant@50x3,great_stag@50x2"], "treants and a great stag in the army's ranks"),
    ("greenwood", 4, 76, ["--spawn=treant@50x3,great_stag@50x2"], "treants and a great stag"),
    ("greenwood", 5, 76, ["--spawn=treant@50x3,great_stag@50x2"], "great stags"),
    ("fae_court", 6, 81, ["--spawn=treant@50x3,great_stag@50x2"], "later in the first run (world_tree seed 7 showed neither)")])
# 2026-12-16 (spin-off, not an add(): Ossuary Tactics, "my skeletons vs the shogun's court", Kage / Shogun Kurogane / Amaterasu in three bands; spec daily/2026-12-16.json; board "full" at strengths 1.5e4 / 2e4 / 3e4 for waves 130 / 140 / 150 gives 10 s fights)
add("2026-12-17", "samurai cavalry charged my skeletons", 3, [
    ("kurogane", 4, 76, ["--spawn=general_left@50,kiba_musha@50x4"], "the General of the Left and mounted samurai"),
    ("kurogane", 5, 76, ["--spawn=general_left@50,kiba_musha@50x4"], "the General of the Left and mounted samurai"),
    ("kurogane", 6, 76, ["--spawn=general_left@50,kiba_musha@50x4"], "the General of the Left and mounted samurai"),
    ("kurogane", 7, 76, ["--spawn=general_left@50,kiba_musha@50x4"], "the General of the Left and mounted samurai")])
add("2026-12-18", "the machines built a trojan horse", 2, [
    ("wastes", 4, 84, ["--spawn=trojan_horse@50,juggernaut@50x2"], "the Trojan Horse and two juggernauts (it is slow: at 76 it was still off screen)"),
    ("wastes", 4, 92, ["--spawn=trojan_horse@50,juggernaut@50x2"], "the Trojan Horse beside the necromancer's army"),
    ("wastes", 4, 100, ["--spawn=trojan_horse@50,juggernaut@50x2"], "later in the same run"),
    ("wastes", 7, 86, ["--spawn=trojan_horse@50,juggernaut@50x2"], "dropped from the cut (cuts = 2): seeds 6 and 7 never brought the Horse into frame")])
# 2026-12-19 (spin-off, not an add(): Gravewatch, "tower defense but the superheroes show up", Liberty Heights at 2x from wave 14; spec daily/2026-12-19.json, cut by tools/make_trailer.py)
add("2026-12-20", "something huge crawled out of the harbour", 3, [
    ("harbour", 7, 78, ["--spawn=harbourmaster@50"], "the Harbourmaster beside the necromancer"),
    ("harbour", 4, 80, ["--spawn=harbourmaster@50"], "the Harbourmaster swinging his anchor"),
    ("harbour", 5, 82, ["--spawn=harbourmaster@50"], "the Harbourmaster behind a drowned column (at 78 he was at the frame's edge)"),
    ("harbour", 7, 84, ["--spawn=harbourmaster@50"], "later in the first run (seed 6 kept him at the bottom edge)")])
add("2026-12-21", "the library has a librarian. it's a giant eye", 2, [
    ("archive", 4, 78, ["--spawn=librarian@50"], "the Librarian (a tentacled eye) and its beam, beside the necromancer"),
    ("archive", 7, 82, ["--spawn=librarian@50"], "the Librarian (at 78 it was at the left edge)"),
    ("archive", 4, 84, ["--spawn=librarian@50"], "later in the first run"),
    ("archive", 6, 82, ["--spawn=librarian@50"], "dropped from the cut (cuts = 2): seeds 5 and 6 never showed it")])
add("2026-12-22", "the factory sent its prototype after me", 3, [
    ("assembly", 7, 84, ["--spawn=beta_build@50"], "the Beta Build in the middle of the necromancer's army"),
    ("assembly", 5, 84, ["--spawn=beta_build@50"], "the Beta Build beside a conveyor"),
    ("assembly", 6, 84, ["--spawn=beta_build@50"], "the Beta Build"),
    ("assembly", 4, 87, ["--spawn=beta_build@50"], "the Beta Build (at 84 it stood under the hook text)")])
# 2026-12-23 (spin-off, not an add(): Ossuary Tactics, "my skeletons vs valhalla", Sigrun / Odin with Fenrir in TWO bands of 1080 x 960; spec daily/2026-12-23.json; board "full" at strengths 1.5e5 / 3e5 for waves 170 / 180 gives 10 s fights)
add("2026-12-24", "a lion-headed god guards this temple", 2, [
    ("lioness_temple", 4, 92, ["--spawn=lion_warden@50"], "the Lion Warden leading the mummies (slow: not on screen before ~90 s)"),
    ("lioness_temple", 4, 104, ["--spawn=lion_warden@50"], "the Lion Warden at the left edge of a mummy column"),
    ("lioness_temple", 4, 98, ["--spawn=lion_warden@50"], "the mummy horde only: he is out of frame here"),
    ("lioness_temple", 5, 92, ["--spawn=lion_warden@50"], "dropped from the cut (cuts = 2): seed 5 never showed him")])
add("2026-12-25", "the wild hunt rides through my army", 3, [
    ("greenwood", 4, 72, ["--spawn=huntsman@50,wild_rider@50x4,hunt_hound@50x6"], "the Huntsman, wild riders and hounds"),
    ("greenwood", 5, 72, ["--spawn=huntsman@50,wild_rider@50x4,hunt_hound@50x6"], "the Huntsman, wild riders and hounds"),
    ("greenwood", 6, 72, ["--spawn=huntsman@50,wild_rider@50x4,hunt_hound@50x6"], "the Huntsman, wild riders and hounds"),
    ("greenwood", 7, 72, ["--spawn=huntsman@50,wild_rider@50x4,hunt_hound@50x6"], "the Huntsman, wild riders and hounds")])
# 2026-12-26 (spin-off, not an add(): Gravewatch, "tower defense vs the legions of olympus", Mount Olympus at 2x from wave 12; spec daily/2026-12-26.json, cut by tools/make_trailer.py)
add("2026-12-27", "the oldest werewolf in the woods found me", 3, [
    ("ravensmoor", 4, 74, ["--spawn=old_greymane@50"], "Old Greymane"),
    ("ravensmoor", 5, 74, ["--spawn=old_greymane@50"], "Old Greymane"),
    ("ravensmoor", 6, 74, ["--spawn=old_greymane@50"], "Old Greymane"),
    ("ravensmoor", 7, 74, ["--spawn=old_greymane@50"], "Old Greymane")])
add("2026-12-28", "a triceratops herd charged my skeletons", 3, [
    ("great_plain", 7, 72, ["--spawn=horncharger@50x4,clubtail@50x2"], "hornchargers hitting the front line, longnecks behind"),
    ("great_plain", 4, 77, ["--spawn=horncharger@50x4,clubtail@50x2"], "hornchargers (at 72 they stood under the hook text)"),
    ("great_plain", 7, 78, ["--spawn=horncharger@50x4,clubtail@50x2"], "later in the first run"),
    ("great_plain", 6, 78, ["--spawn=horncharger@50x4,clubtail@50x2"], "a clubtail and hornchargers (seed 5 showed none)")])
add("2026-12-29", "centaurs and the wolves of rome hunt together", 3, [
    ("ilion", 6, 72, ["--spawn=centaur_archer@50x6,wolf_of_rome@50x6"], "a column of wolves of Rome and centaur archers coming down on the necromancer"),
    ("ilion", 4, 74, ["--spawn=centaur_archer@50x6,wolf_of_rome@50x6"], "centaur archers and wolves of Rome"),
    ("ilion", 5, 74, ["--spawn=centaur_archer@50x6,wolf_of_rome@50x6"], "centaur archers and wolves of Rome"),
    ("ilion", 6, 78, ["--spawn=centaur_archer@50x6,wolf_of_rome@50x6"], "later in the first run (on olympus the pack stayed off screen)")])
# 2026-12-30 (spin-off, not an add(): Ossuary Tactics, "my skeletons vs hell's king and queen", Lilith / the Morning Star in two bands; spec daily/2026-12-30.json; board "acts89" at strengths 1e7 / 2e7 for waves 260 / 270 gives 10 s fights on the reworked game, Dec 2026)
add("2026-12-31", "the countdown hits zero and the sky falls", 3, [
    ("last_day", 6, 1194, [], "the last seconds before 0:00: meteorites falling"),
    ("last_day", 6, 1199, [], "0:00, the Extinction's white-out begins"),
    ("last_day", 6, 1204.5, [], "the white-out ends and the Fossil Host rises"),
    ("last_day", 4, 1206, [], "the Fossil Host, another run")])
add("2027-01-01", "my undead army has its own ufos", 3, [
    ("graveyard", 9, 420, ["--policy=summon", "--classes=ghost_saucer"], "ghost saucers"),
    ("crimson_march", 9, 420, ["--policy=summon", "--classes=ghost_saucer"], "ghost saucers"),
    ("sanctum", 9, 420, ["--policy=summon", "--classes=ghost_saucer"], "ghost saucers"),
    ("ravensmoor", 9, 420, ["--policy=summon", "--classes=ghost_saucer"], "ghost saucers")])
