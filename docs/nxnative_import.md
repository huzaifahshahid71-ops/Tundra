# nxnative game library import

Made by `scripts/sync_nxnative.py` on 2026-12-14 from upstream nxnative `6304ee3c50f92b400dc1fc8dd4e2c35950b70c69 2026-12-15`. Run it again to refresh.

| Result | Profiles |
|---|---|
| ready — imported, every check passed | 345 |
| review — imported; uses settings Polar ignores | 20 |
| blocked — held in `dm/games-pending` (would break the rewriter or cannot run here) | 14 |
| polar — Polar's own profile, identical upstream or kept as Polar's | 283 |
| updated — Polar's profile refreshed from upstream | 0 |

846 upstream folders hold only a Metal pipeline cache (no game.tsv) and were skipped.

Added to `dm/tools` from upstream: `nxn_compat_engine_patches.py`, `nxn_compat_nso_match.py`.

Status is about the profile only. No imported game has been run on Android: treat every one as untested until someone plays it.

## Games listed in the nxnative README

| Game | Title ID | Status | Notes |
|---|---|---|---|
| Animal Crossing: New Horizons – Nintendo Switch 2 Edition | `04006F8002326000` | ready |  |
| Bravely Default Flying Fairy HD Remaster | `0400DC401FCE6000` | ready |  |
| Cyberpunk 2077 | `0400DDB020648000` | ready |  |
| DELTARUNE | `0400303021AAC000` | ready |  |
| Devil May Cry 5 | `0400CA902660C000` | polar | upstream's profile differs (--update-shared takes it) |
| Donkey Kong Bananza | `040074A01BF12000` | polar | upstream's profile differs (--update-shared takes it) |
| eFootball Kick-Off! | `0400984020BE8000` | ready |  |
| ELDEN RING Tarnished Edition | `0400F5802371E000` | ready |  |
| Fast Fusion | `040041E0212AE000` | polar | upstream's profile differs (--update-shared takes it) |
| FINAL FANTASY VII REMAKE INTERGRADE | `040093D0233B0000` | ready |  |
| Fire Emblem Fortune's Weave | `04007EF01F8AE000` | polar | upstream's profile differs (--update-shared takes it) |
| Hogwarts Legacy | `04009570209F8000` | ready |  |
| Hollow Knight: Silksong – Nintendo Switch 2 Edition | `040013C00E930000` | ready |  |
| Hyrule Warriors: Age of Imprisonment | `04003F40232DE000` | polar |  |
| Kirby Air Riders | `040077201BE50000` | polar | upstream's profile differs (--update-shared takes it) |
| Kirby and the Forgotten Land – Nintendo Switch 2 Edition + Star-Crossed World | `04004D300C5AE001` | polar | upstream's profile differs (--update-shared takes it) |
| Kunitsu-Gami: Path of the Goddess | `04000470212CE000` | ready |  |
| Mario Kart 8 Deluxe | `0400152000022000` | ready |  |
| Mario Kart World | `0400C3F00006E000` | polar | upstream's profile differs (--update-shared takes it) |
| Mario Tennis Fever | `0400D4201C6EA000` | polar | upstream's profile differs (--update-shared takes it) |
| Metroid Prime 4: Beyond – Nintendo Switch 2 Edition | `040019A01E2F2001` | ready |  |
| Nintendo Switch 2 Welcome Tour | `040057C02159A000` | polar | upstream's profile differs (--update-shared takes it) |
| Nintendo Switch Sports Resort | `04008E001F098000` | polar |  |
| Orbitals | `040032B023CA4000` | polar | upstream's profile differs (--update-shared takes it) |
| Persona 3 Reload | `040091C0232EE000` | polar | upstream's profile differs (--update-shared takes it) |
| Pikmin 4 – Nintendo Switch 2 Edition | `0400B7C00933A000` | ready |  |
| Pokémon Legends: Z-A – Nintendo Switch 2 Edition | `0400F43008C44001` | ready |  |
| Pokémon Pokopia | `0400A3A01EE4C000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon Scarlet – Nintendo Switch 2 Edition | `0400A3D008C5C000` | ready |  |
| PRAGMATA | `0400C76024710000` | polar | upstream's profile differs (--update-shared takes it) |
| Red Dead Redemption: Nintendo Switch 2 Edition | `040000B0196AA000` | ready |  |
| Resident Evil 7 Biohazard Gold Edition | `0400101024F7A000` | ready |  |
| Resident Evil Requiem | `0400A58024718000` | ready |  |
| Splatoon Raiders | `0400380020056000` | polar | upstream's profile differs (--update-shared takes it) |
| Star Fox | `0400E88025B1A000` | polar | upstream's profile differs (--update-shared takes it) |
| Stellar Blade Complete Edition | `0400341027E14000` | ready |  |
| Super Mario Bros. Wonder – Nintendo Switch 2 Edition + Meetup in Bellabel Park | `040015100B514001` | polar | upstream's profile differs (--update-shared takes it) |
| The Adventures of Elliot: The Millennium Tales | `0400B6302227E000` | ready |  |
| The Elder Scrolls IV: Oblivion Remastered | `0400A71024D16000` | ready |  |
| The Elder Scrolls V: Skyrim Anniversary Edition | `04008C6024BB4000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: a frame-step rule needs name, size, fingerprints and stub (and may name others or called_by) (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet) |
| The Legend of Zelda: Breath of the Wild – Nintendo Switch 2 Edition | `04007EF00011E001` | ready |  |
| The Legend of Zelda: Ocarina of Time | `0400486024DEC000` | polar | upstream's profile differs (--update-shared takes it) |
| The Legend of Zelda: Tears of the Kingdom – Nintendo Switch 2 Edition | `0400F2C0115B6001` | ready | adapted: added tex_flush_upload on (upstream has it on for every game; Polar requires it with tex_dirty_upload on) |
| The Witcher 3: Wild Hunt — Nintendo Switch 2 Edition | `040012F028BC2000` | ready |  |
| Xenoblade Chronicles: Definitive Edition – Nintendo Switch 2 Edition | `0400FF500E34A001` | polar |  |
| Xenoblade Chronicles 2 – Nintendo Switch 2 Edition | `0400E95004038001` | polar | upstream's profile differs (--update-shared takes it) |
| Xenoblade Chronicles 3 – Nintendo Switch 2 Edition | `040074F013262001` | ready |  |
| Xenoblade Chronicles X: Definitive Edition – Nintendo Switch 2 Edition | `0400453019AA8001` | polar |  |
| Yoshi and the Mysterious Book | `0400245021D2C000` | polar |  |

## Every profile

| Game | Title ID | Status | Notes |
|---|---|---|---|
| 13 Sentinels: Aegis Rim | `01003FC01670C000` | polar |  |
| 13 Sentinels: Aegis Rim (Asia) | `01008D7016438000` | polar |  |
| 13 Sentinels: Aegis Rim (Japan) | `010045C014650000` | polar |  |
| A Little to the Left | `0100354017668000` | polar |  |
| A Short Hike | `01004890117B2000` | ready |  |
| Absolum | `0100A83022A22000` | polar |  |
| ACA NEOGEO METAL SLUG | `0100EBE002B3E000` | ready |  |
| ACA NEOGEO METAL SLUG 2 | `010086300486E000` | ready |  |
| ACA NEOGEO METAL SLUG 3 | `0100BA8001DC6000` | ready |  |
| ACA NEOGEO METAL SLUG 4 | `01009CE00AFAE000` | ready |  |
| ACA NEOGEO METAL SLUG 5 | `01004C000AFDC000` | ready |  |
| ACA NEOGEO METAL SLUG X | `01008FD004DB6000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS '94 | `0100EB2001DCC000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS '95 | `01009DC001DB6000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS '96 | `01006F0004FB4000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS '97 | `0100170008728000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS '98 | `0100B42001DB4000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS '99 | `0100583001DCA000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS 2000 | `0100B97002B44000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS 2001 | `010048200AFC2000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS 2002 | `0100CFD00AFDE000` | ready |  |
| ACA NEOGEO THE KING OF FIGHTERS 2003 | `0100EF100AFE6000` | ready |  |
| Ace Angler: Fishing Spirits | `01007C50132C8000` | polar |  |
| Ace Attorney Investigations Collection | `010005501E68C000` | polar | upstream's profile differs (--update-shared takes it) |
| ACE COMBAT™7: SKIES UNKNOWN DELUXE EDITION | `010039301B7E0000` | ready |  |
| ACE COMBAT™7: SKIES UNKNOWN DELUXE EDITION | `0100E3401D660000` | ready |  |
| Advance Wars 1+2: Re-Boot Camp | `0100300012F2A000` | polar | upstream's profile differs (--update-shared takes it) |
| AI: THE SOMNIUM FILES | `010089B00D09C000` | polar |  |
| AI: THE SOMNIUM FILES - nirvanA Initiative | `0100713016CCC000` | polar | upstream's profile differs (--update-shared takes it) |
| Alba | `01007FB013B10000` | ready |  |
| Alien: Isolation | `010075D00E8BA000` | polar |  |
| Animal Crossing: New Horizons | `01006F8002326000` | polar | upstream's profile differs (--update-shared takes it) |
| Animal Crossing: New Horizons – Nintendo Switch 2 Edition | `04006F8002326000` | ready |  |
| ANIMAL WELL | `010020D01AD24000` | polar | upstream's profile differs (--update-shared takes it) |
| Another Code: Recollection | `0100CB9018F5A000` | ready |  |
| Another Crab's Treasure | `0100A21017C42000` | ready |  |
| Aokana - Four Rhythms Across the Blue | `0100990011866000` | ready |  |
| Apollo Justice: Ace Attorney Trilogy | `010020D01B890000` | polar |  |
| Arcade Archives TETRIS THE ABSOLUTE THE GRAND MASTER 2 PLUS | `0100EE601A408000` | ready |  |
| art of rally | `0100A88012504000` | ready |  |
| Assassin's Creed® Ⅲ Remastered | `01007F600B134000` | polar |  |
| Assassin’s Creed Brotherhood | `0100670014482001` | ready |  |
| Assassin’s Creed Revelations | `0100670014482002` | ready |  |
| Assassin’s Creed Revelations — The Lost Archive | `0100670014482003` | ready |  |
| Assassin’s Creed® The Ezio Collection | `0100670014482000` | ready |  |
| ASTRAL CHAIN | `01007300020FA000` | polar |  |
| Atari 50: The Anniversary Celebration | `010099801870E000` | ready |  |
| Atelier Ryza 2: Lost Legends & the Secret Fairy | `01009A9012022000` | polar |  |
| Atelier Ryza 2: Lost Legends & the Secret Fairy DX | `01004D5023B32000` | ready |  |
| Atelier Ryza 3: Alchemist of the End & the Secret Key | `010095E018944000` | polar |  |
| Atelier Ryza 3: Alchemist of the End & the Secret Key DX | `0100A4C023B34000` | ready |  |
| Atelier Ryza: Ever Darkness & the Secret Hideout DX | `0100199023B2E000` | polar | upstream's profile differs (--update-shared takes it) |
| Atelier Yumia: The Alchemist of Memories & the Envisioned Land | `0100544020572000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: function patch needs name, size, fingerprints and cuts (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet) |
| Avatar Legends™: The Fighting Game | `0100CBB027BA4000` | ready |  |
| Axiom Verge | `0100052004384000` | polar |  |
| Baba Is You | `01002CD00A51C000` | polar |  |
| Balatro | `0100CD801CE5E000` | polar | upstream's profile differs (--update-shared takes it) |
| BALL x PIT | `010086A022444000` | polar |  |
| Barony | `0100A4E00F670000` | review | keys Polar does not read: gl_capture_route |
| Bastion | `010038600B27E000` | polar |  |
| Baten Kaitos I | `0100C07018CA6001` | ready |  |
| Baten Kaitos I & II HD Remaster | `0100C07018CA6000` | ready |  |
| Baten Kaitos II | `0100C07018CA6002` | ready |  |
| Batman: Arkham Asylum | `0100E870163CA000` | polar | upstream's profile differs (--update-shared takes it) |
| Batman: Arkham City | `01003F00163CE000` | ready |  |
| Batman: Arkham Knight | `0100ACD0163D0000` | polar | upstream's profile differs (--update-shared takes it) |
| Bayonetta | `010076F0049A2000` | polar |  |
| Bayonetta 2 | `01007960049A0000` | polar |  |
| Bayonetta 3 | `01004A4010FEA000` | polar |  |
| Bayonetta Origins: Cereza and the Lost Demon | `0100CF5010FEC000` | polar | upstream's profile differs (--update-shared takes it) |
| Beyond Good & Evil - 20th Anniversary Edition | `0100E0A01DD20000` | review | ini_defaults.tsv: Polar has no dm/tools/ini_defaults.py to apply it |
| Big Brain Academy: Brain vs. Brain | `0100620012D6E000` | polar |  |
| BioShock 2 Remastered | `01002620102C6000` | polar | upstream's profile differs (--update-shared takes it) |
| BioShock Infinite: The Complete Edition | `0100D560102C8000` | ready |  |
| BioShock Remastered | `0100AD10102B2000` | polar | upstream's profile differs (--update-shared takes it) |
| Blasphemous | `0100698009C6E000` | polar |  |
| Blasphemous 2 | `010040801A4C8000` | polar | upstream's profile differs (--update-shared takes it) |
| Bloodstained: Curse of the Moon | `01004B800AF5A000` | polar |  |
| Bloodstained: Curse of the Moon 2 | `01004680124E6000` | polar |  |
| Bloodstained: Ritual of the Night | `0100BF500207C000` | polar |  |
| BLUE REFLECTION Quartet | `0100DBD024EF6000` | ready |  |
| BLUE REFLECTION Quartet | `0100DBD024EF6001` | ready |  |
| BLUE REFLECTION Quartet | `0100DBD024EF6002` | ready |  |
| BLUE REFLECTION Quartet | `0100DBD024EF6003` | ready |  |
| BLUE REFLECTION Quartet | `0100DBD024EF6004` | ready |  |
| BLUE REFLECTION Quartet | `0100DBD024EF6005` | ready |  |
| Bluey's Happy Snaps | `01005970258FE000` | ready |  |
| Bluey's Quest For The Gold Pen | `0100EF802631A000` | ready |  |
| Bluey: The Videogame | `01008C2019598000` | ready |  |
| Boomerang Fu | `010081A00EE62000` | polar |  |
| Borderlands 2: Game of the Year Edition | `010096F00FF22000` | ready |  |
| Borderlands 3 | `01009970122E4000` | ready | adapted: added tex_flush_upload on (upstream has it on for every game; Polar requires it with tex_dirty_upload on) |
| Borderlands: Game of the Year Edition | `010064800F66A000` | polar |  |
| Brain Memory Training Academy | `0100F5D01DA3A000` | polar | upstream's profile differs (--update-shared takes it) |
| Bravely Default Flying Fairy HD Remaster | `0400DC401FCE6000` | ready |  |
| BRAVELY DEFAULT Ⅱ | `01006DC010326000` | polar |  |
| Bridge Constructor Portal | `010016E004796000` | polar |  |
| Brotato | `01002EF01A316000` | ready |  |
| Burnout Paradise Remastered | `0100DBF01000A000` | polar |  |
| Cadence of Hyrule: Crypt of the NecroDancer featuring The Legend of Zelda | `01000B900D8B0000` | ready |  |
| Capcom Arcade 2nd Stadium | `0100DC60167B4000` | ready |  |
| Capcom Arcade Stadium | `01001E0013208000` | ready |  |
| CAPCOM BEAT 'EM UP BUNDLE | `010094E00B52E000` | ready |  |
| CAPCOM FIGHTING COLLECTION | `01002DD016E50000` | ready |  |
| Captain Toad: Treasure Tracker | `01009BF0072D4000` | polar |  |
| CAPTAIN TSUBASA 2: WORLD FIGHTERS | `01009720213B0000` | polar | upstream's profile differs (--update-shared takes it) |
| Castlevania Dominus Collection | `0100FA501AF90000` | ready |  |
| Castlevania: Belmont's Curse | `0100BA4026E94000` | polar | upstream's profile differs (--update-shared takes it) |
| Cat Quest III | `010088501B8F2000` | ready |  |
| Catherine: Full Body | `0100BF00112C0000` | polar |  |
| Celeste | `01002B30028F6000` | polar |  |
| Chained Echoes | `0100C510166F0000` | polar | upstream's profile differs (--update-shared takes it) |
| Chicory: A Colorful Tale | `0100DEC01622A000` | ready |  |
| CHRONO CROSS | `0100AC20128AC001` | ready |  |
| CHRONO CROSS: THE RADICAL DREAMERS EDITION | `0100AC20128AC000` | ready |  |
| Clubhouse Games: 51 Worldwide Classics | `010047700D540000` | ready |  |
| Core Keeper | `010070201D1BA000` | ready |  |
| Cozy Land | `0100777022394000` | polar | upstream's profile differs (--update-shared takes it) |
| Crash™ Team Racing Nitro-Fueled | `0100F9F00C696000` | polar | upstream's profile differs (--update-shared takes it) |
| CrossCode | `01003D90058FC000` | ready |  |
| Crypt of the NecroDancer | `0100CEA007D08000` | ready |  |
| Crysis 2 Remastered | `0100582010AE0000` | review | keys Polar does not read: mem_39bit; ini_defaults.tsv: Polar has no dm/tools/ini_defaults.py to apply it |
| Crysis 3 Remastered | `0100CD3010AE2000` | review | keys Polar does not read: mem_39bit; ini_defaults.tsv: Polar has no dm/tools/ini_defaults.py to apply it |
| Crysis Remastered | `0100E66010ADE000` | review | keys Polar does not read: mem_39bit; ini_defaults.tsv: Polar has no dm/tools/ini_defaults.py to apply it |
| Cubic Cosmos | `01000500296CA000` | ready |  |
| Cult of the Lamb | `01002E7016C46000` | polar | upstream's profile differs (--update-shared takes it) |
| Cultist Simulator: Initiate Edition | `01006F40119B6000` | ready |  |
| Cuphead | `0100A5C00D162000` | polar | upstream's profile differs (--update-shared takes it) |
| Curious Expedition | `010079500E0DA000` | ready |  |
| Curious Expedition 2 | `010033500E0DC000` | ready |  |
| Cyberpunk 2077 | `0400DDB020648000` | ready |  |
| Cytus α | `010063100B2C2000` | polar |  |
| Danganronpa 2: Goodbye Despair Anniversary Edition | `010083A014174000` | ready |  |
| Danganronpa S: Ultimate Summer Camp | `0100DF3014170000` | ready |  |
| Danganronpa V3: Killing Harmony Anniversary Edition | `010063F014176000` | ready |  |
| Danganronpa: Trigger Happy Havoc Anniversary Edition | `0100812014172000` | ready |  |
| DARK SOULS: REMASTERED | `01004AB00A260000` | polar |  |
| Darkest Dungeon | `01008F1008DA6000` | ready |  |
| Darkest Dungeon II | `0100E5E01C098000` | ready |  |
| DAVE THE DIVER | `010097F018538000` | polar | upstream's profile differs (--update-shared takes it) |
| Dead Cells | `0100646009FBE000` | polar |  |
| DEAD OR ALIVE Xtreme 3 Scarlet | `01009CC00C97C000` | ready |  |
| Death's Door | `0100B31015AF8000` | ready |  |
| Deep Rock Galactic: Survivor | `01003EC027CC8000` | ready |  |
| DELTARUNE | `0400303021AAC000` | ready |  |
| Demon Slayer -Kimetsu no Yaiba- The Hinokami Chronicles 2 | `0100AD80208A8000` | ready |  |
| Devil May Cry 3 Special Edition | `01007B600D5BC000` | polar |  |
| Devil May Cry 5 | `0400CA902660C000` | polar | upstream's profile differs (--update-shared takes it) |
| Diablo II: Resurrected | `0100726014352000` | polar |  |
| Diablo III: Eternal Collection | `01001B300B9BE000` | polar |  |
| Dicevaders | `01000C0029156000` | ready |  |
| Digimon Story Cyber Sleuth: Complete Edition | `010014E00DB56000` | polar |  |
| Digimon Story Time Stranger | `010062E01FE0C000` | polar |  |
| Disco Elysium - The Final Cut | `01006C5015E84000` | ready |  |
| Dispatch | `01008BA02525A000` | ready |  |
| Divinity: Original Sin 2 - Definitive Edition | `010027400CDC6000` | polar |  |
| Donkey Kong Bananza | `040074A01BF12000` | polar | upstream's profile differs (--update-shared takes it) |
| Donkey Kong Country Returns HD | `01009D901BC56000` | polar |  |
| Donkey Kong Country: Tropical Freeze | `0100C1F0051B6000` | polar | upstream's profile differs (--update-shared takes it) |
| DOOM | `0100416004C00000` | ready |  |
| DOOM + DOOM II | `01008CB01E52E000` | ready |  |
| DOOM 3 | `010029D00E740000` | polar |  |
| DOOM: Eternal | `0100B1A00D8CE000` | ready |  |
| Double Dragon & Kunio-kun: Retro Brawler Bundle | `0100C0E00F0AC000` | ready |  |
| Double Dragon Gaiden: Rise of the Dragons | `01005D001AE48000` | ready |  |
| DRAGON BALL FighterZ | `0100A250097F0000` | polar |  |
| DRAGON BALL XENOVERSE 2 FOR NINTENDO SWITCH | `010078D000F88000` | polar |  |
| DRAGON BALL Z: KAKAROT + A NEW POWER AWAKENS SET | `010051C0134F8000` | polar | upstream's profile differs (--update-shared takes it) |
| DRAGON BALL: Sparking! ZERO | `010035F022078000` | polar |  |
| DRAGON QUEST BUILDERS 2 | `010042000A986000` | polar |  |
| DRAGON QUEST I & II HD-2D Remake | `0100D7C01F254000` | polar |  |
| DRAGON QUEST III HD-2D Remake | `01003E601E324000` | polar |  |
| DRAGON QUEST MONSTERS: The Dark Prince | `0100A77018EA0000` | ready |  |
| DRAGON QUEST MONSTERS: The Withered World | `01000F1021FB0000` | polar | upstream's profile differs (--update-shared takes it) |
| DRAGON QUEST VII Reimagined | `0100A9D01C446000` | polar |  |
| DRAGON QUEST XI S: Echoes of an Elusive Age – Definitive Edition | `01006C300E9F0000` | polar |  |
| DREDGE | `01008CD0172D6000` | ready |  |
| Dungeons 4 - Nintendo Switch™ Edition | `0100F7901971C000` | ready |  |
| Dungeons of Dreadrock - The Dead King's Secret | `0100DC601B96E000` | ready |  |
| EA SPORTS FC 25 | `010054E01D878000` | ready |  |
| EA SPORTS FC 26 | `01004FF021942000` | ready |  |
| EA SPORTS FC 27 | `0100C49025D3E000` | polar | upstream's profile differs (--update-shared takes it) |
| eFootball Kick-Off! | `0400984020BE8000` | ready |  |
| Eigengrau | `010079701C15C000` | ready |  |
| ELDEN RING Tarnished Edition | `0400F5802371E000` | ready |  |
| ENDER LILIES: Quietus of the Knights | `0100CCF012E9A000` | polar |  |
| ENDER MAGNOLIA: Bloom in the Mist | `0100EF901E552000` | ready |  |
| ESP Ra.De. Ψ | `0100F9600E746000` | polar |  |
| Factorio | `01004200189F4000` | polar | upstream's profile differs (--update-shared takes it) |
| FANTASY LIFE i: The Girl Who Steals Time | `0100755017EE0000` | ready |  |
| Farming Simulator 26: Nintendo Switch Edition | `0100D440269E8000` | polar |  |
| Fast Fusion | `040041E0212AE000` | polar | upstream's profile differs (--update-shared takes it) |
| Fate/hollow ataraxia REMASTERED | `010070E022546000` | polar |  |
| Fate/stay night REMASTERED | `010023301E41C000` | polar |  |
| FEZ | `01008D900B984000` | ready |  |
| FIFA 23 Legacy Edition | `01001C8016B4E000` | polar |  |
| FINAL FANTASY CRYSTAL CHRONICLES Remastered Edition | `0100CE4010AAC000` | polar | upstream's profile differs (--update-shared takes it) |
| FINAL FANTASY RESONANCE | `0100606026F12000` | polar | upstream's profile differs (--update-shared takes it) |
| FINAL FANTASY RESONANCE (Asian release) | `0100B8A026F14000` | polar | upstream's profile differs (--update-shared takes it) |
| FINAL FANTASY TACTICS - The Ivalice Chronicles | `010038B015560000` | polar | upstream's profile differs (--update-shared takes it) |
| FINAL FANTASY V | `0100AA201415C000` | polar | upstream's profile differs (--update-shared takes it) |
| FINAL FANTASY VI | `0100AA001415E000` | polar | upstream's profile differs (--update-shared takes it) |
| FINAL FANTASY VII | `0100A5B00BDC6000` | ready |  |
| FINAL FANTASY VII REMAKE INTERGRADE | `040093D0233B0000` | ready |  |
| FINAL FANTASY VIII Remastered | `01008B900DC0A000` | polar |  |
| FINAL FANTASY X/X-2 HD Remaster | `0100BC300CB48000` | polar |  |
| FINAL FANTASY XII THE ZODIAC AGE | `0100EB100AB42000` | polar |  |
| Fire Emblem Engage | `0100A6301214E000` | polar | upstream's profile differs (--update-shared takes it) |
| Fire Emblem Fortune's Weave | `04007EF01F8AE000` | polar | upstream's profile differs (--update-shared takes it) |
| Fire Emblem Warriors: Three Hopes | `010071F0143EA000` | ready |  |
| Fire Emblem: Three Houses | `010055D009F78000` | polar | upstream's profile differs (--update-shared takes it) |
| Fitness Boxing 2: Rhythm & Exercise | `0100073011382000` | ready |  |
| Frostpunk | `0100B1C0249B4000` | ready |  |
| Game Boy Advance – Nintendo Classics | `010012F017576000` | ready |  |
| Game Boy – Nintendo Classics | `0100C62011050000` | ready |  |
| Ghost Trick: Phantom Detective | `010029B018432000` | polar | upstream's profile differs (--update-shared takes it) |
| Gloomhaven | `010035E0184E2000` | ready |  |
| Grand Theft Auto III – The Definitive Edition | `0100C3C012718000` | ready |  |
| Grand Theft Auto: San Andreas – The Definitive Edition | `010065A014024000` | ready |  |
| Grand Theft Auto: Vice City – The Definitive Edition | `0100182014022000` | ready |  |
| Graveyard Keeper | `0100B6800B5C8000` | ready |  |
| Graveyard Keeper 2 | `0100005027A18000` | ready |  |
| Green Hell | `0100453012FEA000` | ready |  |
| GRID Autosport | `0100DC800A602000` | review | keys Polar does not read: glslc_capture_route; feral_defaults.tsv: Polar has no dm/tools/feral_defaults.py to apply it |
| GRIME | `0100F300169B6000` | ready |  |
| GRIME II | `010003402954C000` | ready |  |
| Guacamelee! 2 | `01007E100456C000` | polar |  |
| Hades | `0100535012974000` | polar | upstream's profile differs (--update-shared takes it) |
| Hades II | `0100A00019DE0000` | polar | upstream's profile differs (--update-shared takes it) |
| Hand of Fate 2 | `01003620068EA000` | ready |  |
| Hitman: Absolution | `010037C022390000` | review | feral_defaults.tsv: Polar has no dm/tools/feral_defaults.py to apply it |
| Hogwarts Legacy | `0100F7E00C70E000` | polar | upstream's profile differs (--update-shared takes it) |
| Hogwarts Legacy | `04009570209F8000` | ready |  |
| Hollow Knight | `0100633007D48000` | polar | upstream's profile differs (--update-shared takes it) |
| Hollow Knight: Silksong | `010013C00E930000` | polar | upstream's profile differs (--update-shared takes it) |
| Hollow Knight: Silksong – Nintendo Switch 2 Edition | `040013C00E930000` | ready |  |
| Horizon Chase 2 | `0100001019F6E000` | ready |  |
| Hyrule Warriors: Age of Calamity | `01002B00111A2000` | polar | upstream's profile differs (--update-shared takes it) |
| Hyrule Warriors: Age of Imprisonment | `04003F40232DE000` | polar |  |
| Hyrule Warriors: Definitive Edition | `0100AE00096EA000` | polar |  |
| Iconoclasts | `0100BC60099FE000` | polar |  |
| Ikaruga | `01009F20086A0000` | ready |  |
| Immortals Fenyx Rising | `01004A600EC0A000` | polar | upstream's profile differs (--update-shared takes it) |
| INAZUMA ELEVEN: Victory Road | `0100B36008F90000` | ready |  |
| INSIDE | `0100D2D009028000` | ready |  |
| Into The Breach | `010057D00B612000` | ready |  |
| Islanders | `0100522014E10000` | ready |  |
| ISLANDERS: New Shores | `0100522020894000` | ready |  |
| Istanbul: Digital Edition | `01008E700CAAC000` | ready |  |
| It Takes Two | `010092A0172E4000` | polar | upstream's profile differs (--update-shared takes it) |
| Jack Jeanne | `010036D01937E000` | ready |  |
| JoJo's Bizarre Adventure: All-Star Battle R | `010017A0128C4000` | ready |  |
| JUMP FORCE Deluxe Edition | `0100183010F12000` | blocked | patches.py function-matched rules fail Polar's checks: AttributeError: 'types.SimpleNamespace' object has no attribute 'ue_cvars' (its frame-step stub reads a context field Polar's rewriter does not provide) |
| Ken Follett's The Pillars of the Earth | `010000C013C42000` | ready |  |
| Killer Queen Black | `0100F2900B3E2000` | ready |  |
| King of Tokyo | `0100204021538000` | ready |  |
| KINGDOM HEARTS - HD 1.5+2.5 ReMIX - | `010090C022978000` | ready |  |
| KINGDOM HEARTS Birth by Sleep FINAL MIX | `010090C022978004` | ready |  |
| KINGDOM HEARTS FINAL MIX | `010090C022978001` | ready |  |
| KINGDOM HEARTS II FINAL MIX | `010090C022978003` | ready |  |
| KINGDOM HEARTS Re:Chain of Memories | `010090C022978002` | ready |  |
| KINGDOM HEARTS Theater | `010090C022978005` | ready |  |
| Kirby Air Riders | `040077201BE50000` | polar | upstream's profile differs (--update-shared takes it) |
| Kirby and the Forgotten Land | `01004D300C5AE000` | polar | upstream's profile differs (--update-shared takes it) |
| Kirby and the Forgotten Land – Nintendo Switch 2 Edition + Star-Crossed World | `04004D300C5AE001` | polar | upstream's profile differs (--update-shared takes it) |
| Kirby Star Allies | `01007E3006DDA000` | polar |  |
| Kirby's Dream Buffet | `0100A8E016236000` | polar | upstream's profile differs (--update-shared takes it) |
| Kirby’s Return to Dream Land Deluxe | `01006B601380E000` | polar | upstream's profile differs (--update-shared takes it) |
| Kunitsu-Gami: Path of the Goddess | `04000470212CE000` | ready |  |
| L.A. Noire | `0100830004FB6000` | polar | upstream's profile differs (--update-shared takes it) |
| LANGRISSERⅠ&Ⅱ | `0100BAB00E8C0000` | ready |  |
| Layton's Mystery Journey: Katrielle and the Millionaires' Conspiracy – Deluxe Edition | `0100FB700D224000` | ready |  |
| LEGO Harry Potter Collection | `010052A00B5D2000` | ready |  |
| LEGO® CITY UNDERCOVER | `01003A30012C0000` | ready |  |
| LEGO® MARVEL Super Heroes | `01006F600FFC8000` | ready |  |
| LEGO® Star Wars™: The Skywalker Saga | `010042D00D900000` | polar |  |
| LEGO® Voyagers | `01005B901F8EE000` | ready |  |
| Library Of Ruina | `0100E7A019246000` | ready |  |
| LIMBO | `01009C8009026000` | ready |  |
| Little Nightmares | `01002FC00412C000` | ready |  |
| Little Nightmares II | `010097100EDD6000` | ready |  |
| Little Nightmares III | `010066101A55A000` | polar | upstream's profile differs (--update-shared takes it) |
| Lorelei and the Laser Eyes | `01009F701688E000` | ready |  |
| Love Is All Around 2 | `0100D2C024D06000` | polar |  |
| Luigi's Mansion 2 HD | `010048701995E000` | blocked | arch 32: 32-bit games need upstream's ARM32 translator, which Polar does not have |
| Luigi's Mansion 3 | `0100DCA0064A6000` | polar |  |
| LUNAR Remastered Collection | `0100DCD01E9EE000` | ready |  |
| LUNAR Remastered Collection | `0100DCD01E9EE001` | ready |  |
| LUNAR Remastered Collection | `0100DCD01E9EE002` | ready |  |
| Maid of Salvation | `01002AA026586000` | ready |  |
| Manual Samuel | `0100748009A28000` | ready |  |
| Mario & Luigi: Brothership | `01006D0017F7A000` | polar |  |
| Mario + Rabbids Kingdom Battle | `010067300059A000` | polar | upstream's profile differs (--update-shared takes it) |
| Mario + Rabbids® Sparks of Hope | `0100317013770000` | polar | upstream's profile differs (--update-shared takes it) |
| Mario Golf: Super Rush | `0100C9C00E25C000` | polar |  |
| Mario Kart 8 Deluxe | `0100152000022000` | polar | upstream's profile differs (--update-shared takes it) |
| Mario Kart 8 Deluxe | `0400152000022000` | ready |  |
| Mario Kart World | `0400C3F00006E000` | polar | upstream's profile differs (--update-shared takes it) |
| Mario Party Superstars | `01006FE013472000` | polar |  |
| Mario Strikers: Battle League | `010019401051C000` | ready |  |
| Mario Tennis Aces | `0100BDE00862A000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: function patch needs name, size, fingerprints and cuts (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet) |
| Mario Tennis Fever | `0400D4201C6EA000` | polar | upstream's profile differs (--update-shared takes it) |
| Mario vs. Donkey Kong | `0100B99019412000` | polar | upstream's profile differs (--update-shared takes it) |
| MARVEL Cosmic Invasion | `010059D020C26000` | ready |  |
| MARVEL vs. CAPCOM Fighting Collection: Arcade Classics | `010069301E220000` | ready |  |
| Mega Man Legacy Collection | `01002D4007AE0000` | polar |  |
| METAL GEAR SOLID 4: Guns of the Patriots - Master Collection Version | `0100D0B01C4F4000` | ready |  |
| METAL GEAR SOLID 4: Guns of the Patriots - Master Collection Version (Database) | `0100D0B01C4F4001` | ready |  |
| METAL GEAR SOLID 4: Guns of the Patriots - Master Collection Version (Game) | `0100D0B01C4F4002` | review | ini_defaults.tsv: Polar has no dm/tools/ini_defaults.py to apply it |
| METAL GEAR SOLID 4: Guns of the Patriots - Master Collection Version (MGS1) | `0100D0B01C4F4003` | ready |  |
| METAL GEAR SOLID: Peace Walker - Master Collection Version | `010099801C4FA000` | polar |  |
| METAL GEAR SOLID: Peace Walker - Master Collection Version (Game) | `010099801C4FA001` | polar |  |
| METAL GEAR SOLID: Peace Walker - Master Collection Version (Japan) | `0100C6F01C4F8000` | ready |  |
| METAL GEAR SOLID: Peace Walker - Master Collection Version (Japan, Game) | `0100C6F01C4F8001` | review | uses upstream helpers ported into dm/tools/nxn_compat_engine_patches.py (peace_walker_60_fps, peace_walker_60_fps_binding, peace_walker_render_thread_sync, peace_walker_render_thread_sync_binding): they load, but have not run against Polar's tools on a real dump |
| Metro 2033 Redux | `0100D4900E82C000` | polar |  |
| Metroid Dread | `010093801237C000` | polar | upstream's profile differs (--update-shared takes it) |
| Metroid Prime 4: Beyond | `010019A01E2F2000` | polar |  |
| Metroid Prime 4: Beyond – Nintendo Switch 2 Edition | `040019A01E2F2001` | ready |  |
| Metroid Prime Remastered | `010012101468C000` | polar | upstream's profile differs (--update-shared takes it) |
| Mina the Hollower | `0100DCD01F306000` | ready |  |
| Minecraft Dungeons | `01006C100EC08000` | ready |  |
| Minecraft Dungeons II | `0100A7C01B792000` | polar | upstream's profile differs (--update-shared takes it) |
| Minecraft for Nintendo Switch | `0100D71004694000` | polar |  |
| Minecraft Legends | `01007C6012CC8000` | ready |  |
| Minecraft: Nintendo Switch Edition | `01006BD001E06000` | ready |  |
| Mini Motorways | `01000D3015088000` | ready |  |
| MIO: Memories in Orbit | `01000A001E978000` | ready |  |
| MIYAMOTO | `0100A3E015E2C000` | ready |  |
| Monster Boy and the Cursed Kingdom | `01006F7001D10000` | ready |  |
| Monster Hunter Rise | `0100B04011742000` | polar | upstream's profile differs (--update-shared takes it) |
| Monster Train 2 | `010051701FB46000` | polar | upstream's profile differs (--update-shared takes it) |
| Monument Valley | `0100A0D02127E000` | ready |  |
| Monument Valley 2 | `010078C021280000` | ready |  |
| Monument Valley 3 | `0100EC70226F0000` | ready |  |
| Mortal Kombat 11 | `0100F2200C984000` | polar |  |
| My Time at Sandrock | `0100B63016916000` | polar | upstream's profile differs (--update-shared takes it) |
| NARUTO SHIPPUDEN: ULTIMATE NINJA STORM 4 ROAD TO BORUTO | `01003F800CF5C000` | ready |  |
| NARUTO SHIPPUDEN™: Ultimate Ninja® STORM 3 Full Burst | `01006BB00800A000` | polar |  |
| NARUTO X BORUTO Ultimate Ninja STORM CONNECTIONS | `0100D2D0190A4000` | polar |  |
| NBA 2K26 | `0100CBF022E18000` | ready |  |
| Need For Speed™ Hot Pursuit Remastered | `010029B0118E8000` | polar | upstream's profile differs (--update-shared takes it) |
| NEEDY STREAMER OVERLOAD | `0100918018510000` | ready |  |
| NEO: The World Ends with You | `010043B013C5C000` | ready |  |
| Neon White | `0100B9201406A000` | ready |  |
| Neva | `01001D301B83A000` | ready |  |
| New Pokémon Snap | `0100F4300BF2C000` | ready |  |
| New Super Mario Bros. U Deluxe | `0100EA80032EA000` | blocked | arch 32: 32-bit games need upstream's ARM32 translator, which Polar does not have |
| Ni no Kuni II: Revenant Kingdom PRINCE’S EDITION | `0100BE7013E06000` | ready |  |
| Ni no Kuni Wrath of the White Witch | `0100E5600D446000` | blocked | arch 32: 32-bit games need upstream's ARM32 translator, which Polar does not have |
| NieR:Automata The End of YoRHa Edition | `010056B015FE8000` | polar | upstream's profile differs (--update-shared takes it) |
| NieR:Automata The End of YoRHa Edition | `0100B8E016F76000` | polar | upstream's profile differs (--update-shared takes it) |
| Night in the Woods | `0100921006A04000` | ready |  |
| NINJA GAIDEN 3: Razor's Edge | `01002AF014F4C000` | ready |  |
| NINJA GAIDEN Σ | `0100E2F014F46000` | ready |  |
| NINJA GAIDEN Σ2 | `0100696014F4A000` | ready |  |
| NINJA GAIDEN: Ragebound | `0100781020710000` | ready |  |
| Nintendo 64 – Nintendo Classics | `0100C9A00ECE6000` | review | keys Polar does not read: jit_boot_route, nro_optional |
| Nintendo Entertainment System – Nintendo Classics | `0100D870045B6000` | ready |  |
| Nintendo Switch 2 Welcome Tour | `040057C02159A000` | polar | upstream's profile differs (--update-shared takes it) |
| Nintendo Switch Sports | `0100D2F00D5C0000` | ready |  |
| Nintendo Switch Sports Resort | `04008E001F098000` | polar |  |
| Nintendo World Championships: NES Edition | `0100AD10185F8000` | ready |  |
| Oceanhorn | `01007D7001D0E000` | polar |  |
| Oceanhorn 2: Knights of the Lost Realm | `01006CB010840000` | polar |  |
| OCTOPATH TRAVELER | `010057D006492000` | polar | upstream's profile differs (--update-shared takes it) |
| OCTOPATH TRAVELER 0 | `01005270232F2000` | polar | upstream's profile differs (--update-shared takes it) |
| OCTOPATH TRAVELER II | `0100A3501946E000` | polar |  |
| Opus Magnum: Complete Edition | `0100BE1025DA8000` | ready |  |
| OPUS: The Day We Found Earth | `010049C0075F0000` | ready |  |
| Orbitals | `040032B023CA4000` | polar | upstream's profile differs (--update-shared takes it) |
| Ori and the Blind Forest: Definitive Edition | `010061D00DB74000` | polar |  |
| Ori and the Will of the Wisps | `01008DD013200000` | polar |  |
| Outer Wilds | `01003DC0144B6000` | polar |  |
| Overcooked! 2 | `01006FD0080B2000` | ready |  |
| Overcooked! All You Can Eat | `0100F28011892000` | polar |  |
| Overcooked! Special Edition | `01009B900401E000` | ready |  |
| Paper Mario: The Origami King | `0100A3900C3E2000` | polar | upstream's profile differs (--update-shared takes it) |
| Paper Mario: The Thousand-Year Door | `0100ECD018EBE000` | polar |  |
| PARANORMASIGHT: The Mermaid's Curse | `0100FA801DB0A000` | ready |  |
| PARANORMASIGHT: The Seven Mysteries of Honjo | `01006E5019C5A000` | ready |  |
| Patrick's Parabox | `0100E44016C22000` | polar | upstream's profile differs (--update-shared takes it) |
| PAYDAY 2 | `0100274004052000` | ready |  |
| Pentiment | `010036F01AE9E000` | polar |  |
| Persona 3 Portable | `0100DCD01525A000` | ready | adapted: added tex_flush_upload on (upstream has it on for every game; Polar requires it with tex_dirty_upload on) |
| Persona 3 Reload | `040091C0232EE000` | polar | upstream's profile differs (--update-shared takes it) |
| Persona 4 Golden | `010062B01525C000` | polar |  |
| Persona 5 Royal | `01005CA01580E000` | polar | upstream's profile differs (--update-shared takes it) |
| Persona 5 Strikers | `0100801011C3E000` | polar |  |
| Persona 5 Tactica | `010087701B092000` | polar |  |
| Phoenix Wright: Ace Attorney Trilogy | `0100CB000A142000` | ready |  |
| Picross S | `0100BA0003EEA000` | ready |  |
| PICROSS S CAPCOM CLASSICS edition | `01009AD023F90000` | ready |  |
| Picross S GENESIS & Master System edition | `010089701567A000` | ready |  |
| PICROSS S SNK CLASSICS ＆ NEOGEO edition | `0100122023706000` | ready |  |
| Picross S+ | `0100D7B01AE58000` | ready |  |
| Picross S2 | `0100C9600A88E000` | ready |  |
| Picross S4 | `0100C250115DC000` | ready |  |
| Picross S5 | `0100AC30133EC000` | ready |  |
| Picross S6 | `010025901432A000` | ready |  |
| Picross S7 | `01009B2016104000` | ready |  |
| Picross S8 | `01002CE017D26000` | ready |  |
| Picross S9 | `010021A0197BA000` | ready |  |
| Pikmin 3 Deluxe | `0100F4C009322000` | blocked | arch 32: 32-bit games need upstream's ARM32 translator, which Polar does not have |
| Pikmin 4 | `0100B7C00933A000` | polar | upstream's profile differs (--update-shared takes it) |
| Pikmin 4 – Nintendo Switch 2 Edition | `0400B7C00933A000` | ready |  |
| Plants vs. Zombies: Replanted for Nintendo Switch™ | `01008C50239BE000` | ready |  |
| Pokemon Pokopia | `0400A3A01EE4C000` | polar | upstream's profile differs (--update-shared takes it) |
| POKKÉN TOURNAMENT DX | `0100B3F000BE2000` | ready |  |
| Pokémon Brilliant Diamond | `0100000011D90000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon FireRed Version | `0100554023408000` | ready |  |
| Pokémon Friends | `010008C01E742000` | ready |  |
| Pokémon LeafGreen Version | `010034D02340E000` | ready |  |
| Pokémon Legends: Arceus | `01001F5010DFA000` | polar |  |
| Pokémon Legends: Z-A | `0100F43008C44000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon Legends: Z-A – Nintendo Switch 2 Edition | `0400F43008C44001` | ready |  |
| Pokémon Scarlet | `0100A3D008C5C000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon Scarlet – Nintendo Switch 2 Edition | `0400A3D008C5C000` | ready |  |
| Pokémon Shield | `01008DB008C2C000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon Shining Pearl | `010018E011D92000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon Sword | `0100ABF008968000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon Violet | `01008F6008C5E000` | polar | upstream's profile differs (--update-shared takes it) |
| Pokémon: Let's Go, Eevee! | `0100187003A36000` | polar |  |
| Pokémon: Let's Go, Pikachu! | `010003F003A34000` | polar |  |
| Portal | `01007BB017812000` | polar |  |
| Portal 2 | `0100ABD01785C000` | polar |  |
| PRAGMATA | `0400C76024710000` | polar | upstream's profile differs (--update-shared takes it) |
| Prince of Persia: The Lost Crown | `0100210019428000` | ready |  |
| Princess Peach: Showtime! | `01007A3009184000` | polar |  |
| Professor Layton and the New World of Steam | `01007E301AA90000` | ready |  |
| R-Type Tactics I • II Cosmos | `01003A8019D74000` | ready |  |
| RADICAL DREAMERS | `0100AC20128AC002` | ready |  |
| Raging Loop | `010020400E1C2000` | polar |  |
| Rayman Legends: Definitive Edition | `01005FF002E2A000` | polar |  |
| Re:ZERO -Starting Life in Another World- The Prophecy of the Throne | `0100D800117F4000` | polar |  |
| Re:ZERO -Starting Life in Another World- The Prophecy of the Throne | `01000B20117B8000` | ready |  |
| Red Dead Redemption | `01007820196A6000` | polar |  |
| Red Dead Redemption: Nintendo Switch 2 Edition | `040000B0196AA000` | ready |  |
| Resident Evil | `010050F00BC1A000` | polar | upstream's profile differs (--update-shared takes it) |
| Resident Evil 4 | `0400569027BF4000` | polar |  |
| Resident Evil 7 Biohazard Gold Edition | `0400101024F7A000` | ready |  |
| Resident Evil Requiem | `0400A58024718000` | ready |  |
| Return of the Obra Dinn | `010032E00E6E2000` | polar |  |
| Return to Monkey Island | `010021101831E000` | ready |  |
| Rhythm Heaven Groove | `0100D9F01D474000` | polar |  |
| Ring Fit Adventure | `01002FF008C24000` | ready |  |
| Risk of Rain | `0100AAA00ACBE000` | ready |  |
| Risk of Rain 2 | `010076D00E4BA000` | ready |  |
| Risk of Rain Returns | `0100D1801A0F4000` | ready |  |
| RIVE: Ultimate Edition | `010069C00401A000` | ready |  |
| River City Girls 2 | `0100026016320000` | ready |  |
| River City: Rival Showdown | `0100C0401921A000` | ready |  |
| Rogue Legacy | `010056500AD50000` | ready |  |
| Rogue Legacy 2 | `01007DA0134C0000` | ready |  |
| ROMANCE OF THE THREE KINGDOMS 8 REMAKE | `0100C2A01A730000` | polar | upstream's profile differs (--update-shared takes it) |
| ROMANCE OF THE THREE KINGDOMS XIV with Power-Up Kit (Asia) | `0100CD4012DCA000` | ready |  |
| ROMANCE OF THE THREE KINGDOMS XIV: Diplomacy and Strategy Expansion Pack | `0100ED7012DB2000` | polar |  |
| Romancing SaGa 2: Revenge of the Seven | `010045301B86C000` | ready |  |
| Romancing SaGa 3 | `0100D0400D27A000` | blocked | patches.py function-matched rules fail Polar's checks: AttributeError: 'types.SimpleNamespace' object has no attribute 'unity_qs' (its frame-step stub reads a context field Polar's rewriter does not provide) |
| Rune Factory 3 Special | `0100E000191B4000` | ready |  |
| Rune Factory 4 Special | `010051D00E3A4000` | blocked | arch 32: 32-bit games need upstream's ARM32 translator, which Polar does not have |
| Rune Factory: Guardians of Azuma | `01003AF0200B0000` | ready |  |
| Réussir : Code de la route | `0100EA300DE6E000` | polar |  |
| Sam & Max: The Devil's Playhouse | `0100D5501857E000` | polar |  |
| SANABI | `01000AA018F24000` | ready |  |
| Sayonara Wild Hearts | `010010A00A95E000` | ready |  |
| SD GUNDAM G GENERATION CROSS RAYS | `010055700CEA8000` | polar | upstream's profile differs (--update-shared takes it) |
| Sea of Stars | `01008C0016544000` | polar | upstream's profile differs (--update-shared takes it) |
| SEGA Genesis – Nintendo Switch Online | `0100B3C014BDA000` | ready |  |
| Sega Mega Drive Classics | `0100F7300B24E000` | ready |  |
| Shadowrun Returns | `0100371013B3E000` | ready |  |
| Shadowrun: Dragonfall - Director's Cut | `01008310154C4000` | ready |  |
| Shadowrun: Hong Kong - Extended Edition | `0100C610154CA000` | ready |  |
| Shantae | `0100430013120000` | ready |  |
| Shantae Advance: Risky Revolution | `010031101D400000` | ready |  |
| Shantae: Half-Genie Hero | `0100AE0003424000` | ready |  |
| Shantae: Risky's Revenge - Director's Cut | `0100ADA012370000` | ready |  |
| Shin chan: Shiro and the Coal Town | `010049901D704000` | ready |  |
| SHIN MEGAMI TENSEI V: Vengeance | `010069C01AB82000` | polar |  |
| SHINOBI: Art of Vengeance | `010046701B488000` | ready |  |
| Shovel Knight Dig | `0100B62017E68000` | ready |  |
| Shovel Knight: Treasure Trove | `010057D0021E8000` | ready |  |
| Sid Meier's Civilization VI | `010044500C182000` | polar |  |
| Sid Meier's Civilization VII | `0100C3601518C000` | polar | upstream's profile differs (--update-shared takes it) |
| Sifu | `01007B5017A12000` | ready |  |
| Silver Pines | `0100D5B026844000` | polar |  |
| Slay the Spire | `010026300BA4A000` | polar | upstream's profile differs (--update-shared takes it) |
| SnowRunner | `0100FBD013AB6000` | ready |  |
| SONIC FORCES | `0100111004460000` | review | uses upstream helpers ported into dm/tools/nxn_compat_engine_patches.py (sonic_forces_render_binding, sonic_forces_render_divisor): they load, but have not run against Polar's tools on a real dump |
| SONIC FORCES | `01001270012B6000` | review | uses upstream helpers ported into dm/tools/nxn_compat_engine_patches.py (sonic_forces_render_binding, sonic_forces_render_divisor): they load, but have not run against Polar's tools on a real dump |
| Sonic Frontiers | `01004AD014BF0000` | ready |  |
| Sonic Frontiers Definitive Edition | `0400921025B32000` | polar |  |
| Sonic Generations | `01005EA01C0FC001` | ready |  |
| Sonic Mania | `01009AA000FAA000` | ready |  |
| SONIC PICO PARK | `0100A1A029580000` | ready |  |
| Sonic Racing: CrossWorlds | `01006E001823C000` | review | uses upstream helpers ported into dm/tools/nxn_compat_nso_match.py (adrp_add_target): they load, but have not run against Polar's tools on a real dump |
| Sonic Superstars | `01008F701C074000` | polar |  |
| SONIC X SHADOW GENERATIONS | `01005EA01C0FC000` | ready |  |
| South Park: The Fractured But Whole | `01008F2005154000` | polar | upstream's profile differs (--update-shared takes it) |
| South Park: The Stick of Truth | `010095300B6A4000` | polar |  |
| Spelunker HD Deluxe | `010042B015582000` | ready |  |
| Spelunky 2 | `01007EC013ABC000` | review | keys Polar does not read: mem_alias_align |
| Splatoon 2 | `01003BC0000A0000` | polar |  |
| Splatoon 3 | `0100C2500FC20000` | ready |  |
| Splatoon Raiders | `0400380020056000` | polar | upstream's profile differs (--update-shared takes it) |
| SpongeBob SquarePants: Titans of the Tide | `0100A0902789A000` | ready |  |
| Star Fox | `0400E88025B1A000` | polar | upstream's profile differs (--update-shared takes it) |
| STAR OCEAN First Departure R | `0100EBF00E702000` | ready |  |
| Star Ocean: The Second Story R | `010065301A2E0000` | polar | upstream's profile differs (--update-shared takes it) |
| STAR WARS™: Battlefront Classic Collection | `010040701B948000` | ready |  |
| Stardew Valley | `0100E65002BB8000` | polar |  |
| Starlink: Battle for Atlas | `01002CC003FE6000` | ready |  |
| StarVaders | `0100F57028F40000` | ready |  |
| SteamWorld Dig | `01009320084A4000` | polar |  |
| SteamWorld Dig 2 | `0100CA9002322000` | polar |  |
| SteamWorld Heist II | `010089C01E9CA000` | polar |  |
| SteamWorld Heist: Ultimate Edition | `010016100A186000` | polar |  |
| STEINS;GATE RE:BOOT | `01008BC024FDE000` | polar |  |
| Stella of The End | `01007200201C8000` | ready |  |
| Stellar Blade Complete Edition | `0400341027E14000` | ready |  |
| stitch. | `010025801CEA8000` | polar |  |
| STORY OF SEASONS: Friends of Mineral Town | `0100ED400EEC2000` | polar |  |
| STORY OF SEASONS: Grand Bazaar | `0100DAE01E4C8000` | ready |  |
| Stray | `010075101EF84000` | polar |  |
| Streets of Rage 4 | `0100EC9010258000` | polar |  |
| Subnautica | `0100429011144000` | polar | upstream's profile differs (--update-shared takes it) |
| Subnautica: Below Zero | `010014C011146000` | polar | upstream's profile differs (--update-shared takes it) |
| Suika Game | `0100800015926000` | ready |  |
| Suika Game Planet | `0100D3D02477A000` | ready |  |
| Summer Pockets REFLECTION BLUE | `0100273013ECA000` | ready |  |
| SUPER BOMBERMAN R 2 | `0100B87017D94000` | ready |  |
| Super Mario 3D All-Stars | `010049900F546000` | polar |  |
| Super Mario 3D All-Stars: Super Mario 64 | `010049900F546001` | polar | upstream's profile differs (--update-shared takes it) |
| Super Mario 3D All-Stars: Super Mario Sunshine | `010049900F546002` | polar |  |
| Super Mario 3D World + Bowser's Fury | `010028600EBDA000` | polar |  |
| Super Mario Bros. 35 | `0100277011F1A000` | ready |  |
| Super Mario Bros. Wonder | `010015100B514000` | polar |  |
| Super Mario Bros. Wonder – Nintendo Switch 2 Edition + Meetup in Bellabel Park | `040015100B514001` | polar | upstream's profile differs (--update-shared takes it) |
| Super Mario Galaxy | `010099C022B96000` | polar |  |
| Super Mario Galaxy 2 | `0100FD8022DAA000` | polar |  |
| Super Mario Maker 2 | `01009B90006DC000` | ready |  |
| Super Mario Odyssey | `0100000000010000` | polar |  |
| Super Mario Party | `010036B0034E4000` | ready |  |
| Super Mario Party Jamboree | `0100965017338000` | polar |  |
| Super Mario RPG | `0100BC0018138000` | polar | upstream's profile differs (--update-shared takes it) |
| Super Monkey Ball Banana Mania | `010001701248C000` | ready |  |
| Super Monkey Ball Banana Rumble | `010031F019294000` | polar | upstream's profile differs (--update-shared takes it) |
| Super Nintendo Entertainment System – Nintendo Classics | `01008D300C50C000` | polar |  |
| SUPER ROBOT WARS Y | `010063301BD50000` | polar | upstream's profile differs (--update-shared takes it) |
| Super Smash Bros. Ultimate | `01006A800016E000` | polar | upstream's profile differs (--update-shared takes it) |
| Tactics Ogre: Reborn | `0100E12013C1A000` | ready |  |
| Taiko no Tatsujin: Rhythm Festival | `01006B0016AD6000` | ready |  |
| Taiko Risshiden V DX | `0100346017304000` | polar | upstream's profile differs (--update-shared takes it) |
| Tales of Eternia Remastered | `010006E0230AC000` | ready |  |
| Team Sonic Racing | `010092B0091D0000` | polar | upstream's profile differs (--update-shared takes it) |
| Teenage Mutant Ninja Turtles: Shredder's Revenge | `0100FE701475A000` | polar |  |
| Teenage Mutant Ninja Turtles: Splintered Fate | `01005CF01E784000` | ready |  |
| Terraria | `0100E46006708000` | ready |  |
| TetherGeist | `0100B05026436000` | review | keys Polar does not read: nro_optional |
| Tetris® Effect: Connected | `0100DE501433A000` | review | uses upstream helpers ported into dm/tools/nxn_compat_nso_match.py (adrp_add_target): they load, but have not run against Polar's tools on a real dump |
| Tetris® Forever | `0100FAA020246000` | ready |  |
| The Adventures of Elliot: The Millennium Tales | `0400B6302227E000` | ready |  |
| The Binding of Isaac: Rebirth | `01009BC00C38A000` | polar |  |
| The Elder Scrolls IV: Oblivion Remastered | `0400A71024D16000` | ready |  |
| The Elder Scrolls V: Skyrim | `01000A10041EA000` | ready |  |
| The Elder Scrolls V: Skyrim Anniversary Edition | `04008C6024BB4000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: a frame-step rule needs name, size, fingerprints and stub (and may name others or called_by) (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet) |
| The Game Of Life 2 | `0100B620139D8000` | ready |  |
| the Game Of Life for Nintendo Switch | `010012B020FDA000` | ready |  |
| The Great Ace Attorney Chronicles | `010036E00FB20000` | polar | upstream's profile differs (--update-shared takes it) |
| The House in Fata Morgana - Dreams of the Revenants Edition | `010016101100A000` | ready |  |
| The Journey Down Trilogy | `01008EF00C900000` | ready |  |
| The Legend of Heroes: Trails from Zero | `01001920156C2000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: function patch needs name, size, fingerprints and cuts (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet); keys Polar does not read: vk_capture_route |
| The Legend of Heroes: Trails into Reverie | `01008CB0156BC000` | polar |  |
| The Legend of Zelda: Breath of the Wild | `01007EF00011E000` | polar | upstream's profile differs (--update-shared takes it) |
| The Legend of Zelda: Breath of the Wild – Nintendo Switch 2 Edition | `04007EF00011E001` | ready |  |
| The Legend of Zelda: Echoes of Wisdom | `01008CF01BAAC000` | polar | upstream's profile differs (--update-shared takes it) |
| The Legend of Zelda: Link's Awakening | `01006BB00C6F0000` | polar | upstream's profile differs (--update-shared takes it) |
| The Legend of Zelda: Ocarina of Time | `0400486024DEC000` | polar | upstream's profile differs (--update-shared takes it) |
| The Legend of Zelda: Skyward Sword HD | `01002DA013484000` | polar |  |
| The Legend of Zelda: Tears of the Kingdom | `0100F2C0115B6000` | polar | upstream's profile differs (--update-shared takes it) |
| The Legend of Zelda: Tears of the Kingdom – Nintendo Switch 2 Edition | `0400F2C0115B6001` | ready | adapted: added tex_flush_upload on (upstream has it on for every game; Polar requires it with tex_dirty_upload on) |
| The LEGO® NINJAGO® Movie Video Game | `01007FC00206E000` | ready |  |
| The Rise of the Golden Idol | `01009F301D746000` | ready |  |
| The Rogue Prince of Persia | `01008D9022462000` | polar |  |
| The Sokoban | `01003B4015BE4000` | ready |  |
| The Stanley Parable: Ultra Deluxe | `010029300E5C4000` | ready |  |
| The Talos Principle | `010092A00D43C000` | review | gro_defaults.tsv: Polar has no dm/tools/gro_defaults.py to apply it |
| The Witcher 3: Wild Hunt | `0100E67012924000` | ready |  |
| The Witcher 3: Wild Hunt — Complete Edition | `0100A0800E9C4000` | polar | upstream's profile differs (--update-shared takes it) |
| The Witcher 3: Wild Hunt — Nintendo Switch 2 Edition | `040012F028BC2000` | ready |  |
| The Wolf Among Us Remastered | `0100E000276F6000` | ready |  |
| The World Ends with You -Final Remix- | `0100C1500B82E000` | ready |  |
| Thronebreaker: The Witcher Tales | `0100E910103B4000` | polar |  |
| Ticket To Ride | `010081D01E246000` | ready |  |
| Timespinner | `0100DD300CF3A000` | ready |  |
| Tomb Raider I-III Remastered Starring Lara Croft | `010024601BB16000` | ready |  |
| Tomb Raider: Definitive Edition | `0100092021C80000` | ready |  |
| Tomodachi Life: Living the Dream | `010051F0207B2000` | ready |  |
| Tony Hawk's™ Pro Skater™ 3 + 4 | `01000AD01F94A000` | ready |  |
| Tony Hawk’s™ Pro Skater™ 1 + 2 | `0100CC00102B4000` | ready |  |
| Touhou Mystia's Izakaya | `01000BA01D500000` | ready |  |
| TowerFall | `0100A1C00359C000` | ready |  |
| Trails in the Sky 1st Chapter | `01002C9022770000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: function patch needs name, size, fingerprints and cuts (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet); uses upstream helpers ported into dm/tools/nxn_compat_engine_patches.py (sora_allocator_reservation, sora_allocator_reservation_binding): they load, but have not run against Polar's tools on a real dump |
| Trails in the Sky 1st Chapter (Asia) | `01001E9023920000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: function patch needs name, size, fingerprints and cuts (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet); uses upstream helpers ported into dm/tools/nxn_compat_engine_patches.py (sora_allocator_reservation, sora_allocator_reservation_binding): they load, but have not run against Polar's tools on a real dump |
| Trails in the Sky 2nd Chapter | `01007A2027548000` | polar |  |
| TRIANGLE STRATEGY | `0100CC80140F8000` | polar |  |
| TSUKIHIME A piece of blue glass moon | `010057A01E4D4000` | polar |  |
| TUNIC | `0100DA801624E000` | polar | upstream's profile differs (--update-shared takes it) |
| Twelve Minutes | `0100CD701434C000` | polar |  |
| Two Point Campus | `0100D4A012FF2000` | ready |  |
| Two Point Hospital | `010031200E044000` | ready |  |
| Ultimate Chicken Horse | `0100FCF002A58000` | ready |  |
| ULTRA STREET FIGHTER II: The Final Challengers | `01007330027EE000` | polar |  |
| Unavowed | `0100C18014DC0000` | ready |  |
| Uncharted Waters IV with Power-Up Kit HD Version | `0100F0E0136BE000` | ready |  |
| Undertale | `010080B00AD66000` | blocked | patches.py function-matched rules fail Polar's checks: ValueError: function patch needs name, size, fingerprints and cuts (upstream's newer rule kinds: locate / calls / fps_60, which Polar's rewriter cannot apply yet) |
| Unicorn Overlord | `010069401ADB8000` | polar |  |
| Unicorn Overlord (Asia) | `010054B01AD92000` | polar |  |
| UnMetal | `01008F4014A74000` | polar | upstream's profile differs (--update-shared takes it) |
| Unrailed 2: Back on Track | `01006D00241E6000` | ready |  |
| Unrailed! | `010042C011476000` | ready |  |
| Untitled Goose Game | `010082400BCC6000` | ready |  |
| Valkyria Chronicles 4 | `01005C600AC68000` | ready |  |
| Vampire Crawlers | `010040502453E000` | ready |  |
| Vampire Survivors | `010089A0197E4000` | ready |  |
| Voice of Cards: The Beasts of Burden | `010022D016030000` | ready |  |
| Voice of Cards: The Forsaken Maiden | `0100C39012E2A000` | ready |  |
| Voice of Cards: The Isle Dragon Roars | `010071400F836000` | ready |  |
| Volcano Princess | `01007CB025C58000` | polar |  |
| Wargroove | `01000F0002BB6000` | ready |  |
| Wargroove 2 | `0100AD401A2F0000` | ready |  |
| Warhammer Survivors | `0100CAA026246000` | polar |  |
| WarioWare: Get It Together! | `0100563010E0C000` | ready |  |
| WarioWare: Move It! | `010045B018EC2000` | ready |  |
| Well Dweller | `0100217023F6C000` | polar |  |
| What Remains of Edith Finch | `010038900DFE0000` | polar | upstream's profile differs (--update-shared takes it) |
| Wingspan | `0100E05011350000` | ready |  |
| WITCH ON THE HOLY NIGHT | `0100751018DBA000` | ready |  |
| Wolfenstein II: The New Colossus | `01009040091E0000` | ready |  |
| WORLD OF FINAL FANTASY MAXIMA | `010072000BD32000` | ready |  |
| World War Z | `010099F013898000` | ready |  |
| WRC Generations - The FIA WRC Official Game | `0100041018810000` | review | kt_defaults.tsv: Polar has no dm/tools/kt_defaults.py to apply it |
| XCOM 2 Collection | `0100D0B00FB74000` | polar |  |
| XCOM 2 Collection: War of the Chosen | `0100D0B00FB74002` | polar |  |
| XCOM 2 Collection: XCOM 2 | `0100D0B00FB74001` | polar |  |
| Xenoblade Chronicles 2 | `0100E95004038000` | polar | upstream's profile differs (--update-shared takes it) |
| Xenoblade Chronicles 2 – Nintendo Switch 2 Edition | `0400E95004038001` | polar | upstream's profile differs (--update-shared takes it) |
| Xenoblade Chronicles 2: Torna - The Golden Country | `0100C9F009F7A000` | review | uses upstream helpers ported into dm/tools/nxn_compat_engine_patches.py (bf2_camera_binding, bf2_camera_step): they load, but have not run against Polar's tools on a real dump |
| Xenoblade Chronicles 3 | `010074F013262000` | polar | upstream's profile differs (--update-shared takes it) |
| Xenoblade Chronicles 3 – Nintendo Switch 2 Edition | `040074F013262001` | ready |  |
| Xenoblade Chronicles X: Definitive Edition | `0100453019AA8000` | polar |  |
| Xenoblade Chronicles X: Definitive Edition – Nintendo Switch 2 Edition | `0400453019AA8001` | polar |  |
| Xenoblade Chronicles: Definitive Edition | `0100FF500E34A000` | polar | upstream's profile differs (--update-shared takes it) |
| Xenoblade Chronicles: Definitive Edition – Nintendo Switch 2 Edition | `0400FF500E34A001` | polar |  |
| Xuan Yuan Sword 7 | `010029F01BA3E000` | ready |  |
| Xuan Yuan Sword: Mists Beyond the Mountains | `010037C01B982000` | review | keys Polar does not read: gl_capture_route, glslc_capture_route |
| Yakuza Kiwami | `0100C9801FEE6000` | ready |  |
| Yo-kai Gakuen Y: Waiwai Gakuen Seikatsu | `010051D010FC2000` | ready |  |
| Yo-kai Watch 4 PuraPura | `010086C00AF7C000` | ready |  |
| Yoku's Island Express | `010002D00632E000` | ready |  |
| Yoshi and the Mysterious Book | `0400245021D2C000` | polar |  |
| Yoshi's Crafted World | `01006000040C2000` | polar | upstream's profile differs (--update-shared takes it) |
| ŌKAMI HD | `0100276009872000` | polar |  |
