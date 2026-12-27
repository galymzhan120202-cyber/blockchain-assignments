# Report draft, Assignment 2

## Statement of contribution (first page)

Claude Code маған қалдырған бөліктердің бәрін өзім жаздым: `artificial`, `generated`, `bot`, `llm`, `assistant`, `[AI]` белгілері жоқ код жолдарын және барлық түсіндірмелерді. Белгісі бар жолдарды, тесттерді және README мен PROMPTS.md-дегі Assignment 2 бөлімдерін Claude Code жазды. Ол сондай-ақ алгоритмдерді түсіндірді, кодымды тексерді, қателерін түзетті, commit-терді жасады, түсіндірмелерімді ағылшыншаға аударды және есепті жинады.

## Git repository

Repository: https://github.com/galymzhan120202-cyber/blockchain-assignments
Branch: assignment-2
Last commit of Assignment 1: 4cb87d9fa6171b92b25ca483f43991e58733e7cd
Last commit of Assignment 2: given in the PDF report

## Contribution by task

| Task | Done by me | Done by others or by tools (which) | Commits |
|---|---|---|---|
| 1. Asymmetric encryption | power_mod, gcd, mod_inverse, is_prime, random_prime, generate_keys, encrypt, decrypt | Claude Code: no code; Claude Code explained the algorithms in words, tested the functions, deleted an unused import and adjusted blank lines; 0 code lines | 8681d4c, dcf51c5, c4fc9e4 |
| 2. Digital signature | sign, verify | Claude Code: no code; Claude Code explained the idea in words, tested the functions and moved the file; 0 code lines | d8b314a |
| 3. Accounts and wallets | create_account, balance | Claude Code: wallet file reading and writing, and connecting it; 13 of 33 code lines (39%), marked `artificial` | a366854, 689e77c, e24ccaf |
| 4. Transactions and UTXO | transaction_id, new_transaction, faucet, sign_transaction, transfer, stake, unstake, apply_transaction, check_transaction | Claude Code: imports, lock rules, fix for two waiting unstakes; 11 of 148 code lines (7%), marked `generated` | 0d8796d, ac92604, d403729, dd8a362, 6434294, 700fe21 |
| 5. Proof of Stake | get_stakes, choose_validator, create_block, create_genesis, build_utxo, add_block, 6 lines of the experiment | Claude Code: block hash, block signature, genesis transaction, imports, argument order fix, most of the experiment; 43 of 110 code lines (39%), marked `bot` | 56a2ff3, 9212cb4, fa3c85d, 06f4aba, 9b8efce, 64a1f7e, 4b17fda, b100eb3 |
| 6. Full verification | check_chain with the reward and faucet checks, forged signature attack | Claude Code: total coins check, imports, fix of the verify arguments, three attacks; 29 of 75 code lines (39%), marked `llm` | 802dca7, 1ac9977, b2bf5ce, 70b34f3, 4cc1a16, 93fc183, 7ea1de1 |
| 7. Console client and explorer | menu and actions in main2.py | Claude Code: all screens, chain file reading and writing, imports, fixes of three calls; 125 of 232 code lines (54%), marked `assistant` | 6e75bac, 5a45cd1, 601819b, dc9d571 |
| Tests | | Claude Code: whole module tests/test_assignment2_generated.py, marked `[AI]` | 99afe4e |

## Task 1. Asymmetric encryption

Code snippet (file, lines): asymmetric/rsa.py, 32-39

Written by: me

Use of tools: Claude Code: no code; Claude Code explained the algorithms in words, tested the functions, deleted an unused import and adjusted blank lines; 0 code lines. Requests are in PROMPTS.md.

Explanation (3-6 sentences):

**1. Қай кілтпен шифрлаймыз, қайсысымен ашамыз?**
Алушының ашық кілтімен шифрлаймыз, оның жеке кілтімен ашамыз. Bod хатты менің ашық кілтіммен (`e, n`) жабады, ал оны тек мен өз `d` кілтіммен аша аламын. Кодта `encrypt` ашық кілтті алады: `m^e mod n`, ал `decrypt` жеке кілтті алады: `c^d mod n`.

**2. `n` белгілі болса да, неге жеке кілтті таба алмайды?**
`d`-ны табу үшін `phi` керек, ал `phi` үшін `n`-ді `p` мен `q`-ға жіктеу керек. Екі санды көбейту оңай, ал үлкен көбейтіндіні кері жіктеу өте қиын: 3233 бірден жіктеледі, ал 155 таңбалы санға орасан көп есептеу керек.

Бірақ 155 таңба (512 бит) – оқу үшін ғана. Мұндай сан 1999 жылы жіктелген, сондықтан нақты жүйелерде кемінде 2048 бит (617 таңба) қолданылады.

**3. `is_prime` не үшін керек?**
`p` мен `q` жай сан болуы керек, әйтпесе `phi` қате шығып, RSA жұмыс істемейді. Жай бөліп тексерсек, 77 таңбалы сан үшін шамамен 10^38 бөлгішті қарау керек, ол миллиардтаған жылдан да ұзақ.

Miller–Rabin бөлгіш іздемейді. Ол кездейсоқ сандар алып, жай санға тән қасиет орындала ма, соны тексереді. Бір рет орындалмаса, сан анық құрама. Көп рет орындалса, жай сан деп қабылданады, `k` тексерістен кейінгі қателесу ықтималдығы `1/4^k`-дан аспайды.

## Task 2. Digital signature

Code snippet (file, lines): signature/signature.py, 5-8

Written by: me

Use of tools: Claude Code: no code; Claude Code explained the idea in words, tested the functions and moved the file; 0 code lines. Requests are in PROMPTS.md.

Explanation (3-6 sentences):

Жеке кілтпен (d), себебі ол тек Alice-те бар. Ашық кілтпен қол қойса, ол бәрінде болғандықтан, кез келген адам Alice атынан қол қоя алар еді. Кодта sign жеке кілтті алады: хэш^d mod n.

Ашық кілтпен (e, n). Ол бәрінде бар, әрі Alice-тің адресі сол, сондықтан құпияны ашудың қажеті жоқ. Кодта verify ашық кілтті алады: қолтаңба^e mod n.

Қолтаңбадан хэш A шығады, ал өзгерген мәтіннен хэш B есептеледі. Олар тең емес, сондықтан verify False қайтарады. Жаңа қолтаңба жасау үшін Alice-тің жеке кілті керек, ал ол шабуылдаушыда жоқ.

## Task 3. Accounts and wallets

Code snippet (file, lines): blockchain/wallet.py, 6-16

Written by: both; Claude Code wrote only the marked lines

Use of tools: Claude Code: wallet file reading and writing, and connecting it; 13 of 33 code lines (39%), marked `artificial`. Requests are in PROMPTS.md.

Explanation (3-6 sentences):

1. `create_account` RSA кілттер жұбын жасап, оны атымен бірге `wallet.json`-ға сақтайды да, адресті қайтарады. Адрес – ашық кілттің `n` саны, hex түрінде жазылған.
2. `chain2.json`-ды бәрі көреді. Жеке кілт сонда тұрса, кез келген адам сенің атыңнан қол қойып, монетаңды жұмсар еді.
3. `build_utxo` барлық блоктан жұмсалмаған шығыстарды жинайды. `balance` солардың ішінен осы адрестікін қосып, екі сан қайтарады: бос және құлыпталған монета.

## Task 4. Transactions and UTXO

Code snippet (file, lines): blockchain/transaction.py, 44-62

Written by: both; Claude Code wrote only the marked lines

Use of tools: Claude Code: imports, lock rules, fix for two waiting unstakes; 11 of 148 code lines (7%), marked `generated`. Requests are in PROMPTS.md.

Explanation (3-6 sentences):

4. Кіріс – Alice-тің 100 монеталық шығысы, ол толық жұмсалады. Екі жаңа шығыс пайда болады: Bod-қа 30, Alice-тің өзіне 70 (қайтарым).
5. Жұмсалған шығыс UTXO-дан өшіріледі, сондықтан екінші рет `input is already spent or does not exist` шығады. Күтіп тұрған транзакциялар мен бір транзакция ішіндегі қайталану да тексеріледі.
6. Қолтаңба дұрыс па, кіріс пен шығыс қосындысы тең бе, сома оң бүтін сан ба, құлыпталған монета жұмсалып жатқан жоқ па.

## Task 5. Proof of Stake

Code snippet (file, lines): blockchain/pos_block.py, 8-23

Written by: both; Claude Code wrote only the marked lines

Use of tools: Claude Code: block hash, block signature, genesis transaction, imports, argument order fix, most of the experiment; 43 of 110 code lines (39%), marked `bot`. Requests are in PROMPTS.md.

Explanation (3-6 sentences):

7. `seed` – алдыңғы хэш пен блок нөмірінің SHA-256 хэші. `ticket = seed % total`, мұндағы `total` – барлық stake. Адрестер ретімен stake-тер қосылады, қосынды `ticket`-тен асқан адрес таңдалады. Stake көп болса, мүмкіндік те көп.
8. Валидатор блок жасалмай тұрып таңдалады. Блоктың өз ішіндегі stake есептелсе, жасаушы оны қосып, таңдауды өзіне бұра алар еді. Әрі тексеруші де дәл сол күйден сол нәтижені алуы керек.
9. Stake кепілдік емес, ықтималдық береді. 100 блокта 4–5 блокқа ауытқу қалыпты, блок көбейген сайын үлес 50/30/20-ға жақындайды.

## Task 6. Full verification

Code snippet (file, lines): blockchain/pos_verify.py, 20-37

Written by: both; Claude Code wrote only the marked lines

Use of tools: Claude Code: total coins check, imports, fix of the verify arguments, three attacks; 29 of 75 code lines (39%), marked `llm`. Requests are in PROMPTS.md.

Explanation (3-6 sentences):

10. 0-ші блоктан, бос UTXO-дан бастайды. Әр блокта нөмірді, `prev_hash`-ті, Merkle root-ты, хэшті, валидаторды, қолтаңбаны, сыйақыны және транзакцияларды тексереді. Соңында жалпы монета санын салыстырады. Бірінші қатені қайтарады, қате болмаса `None`.
11. Транзакцияның `id`-і қайта есептегенде сәйкес келмейді. `id`-ді де түзетсе, Merkle root, одан кейін блок хэші мен келесі блоктың `prev_hash`-і бұзылады.
12. Forged signature: `transfer` қолтаңбасына 1 қостық. `check_transaction` ішіндегі `verify` ұстап, `Block 2: ... wrong signature` шығарды.

## Task 7. Console client and explorer

Code snippet (file, lines): main2.py, 74-80

Written by: both; Claude Code wrote only the marked lines

Use of tools: Claude Code: all screens, chain file reading and writing, imports, fixes of three calls; 125 of 232 code lines (54%), marked `assistant`. Requests are in PROMPTS.md.

Explanation (3-6 sentences):

13. Тізбек пен әмиянды файлдан оқиды → кімнен, кімге, қанша екенін сұрайды → UTXO құрады → `transfer` транзакция жасап, қол қояды → `check_transaction` тексереді → дұрыс болса, `waiting`-ке қосып сақтайды, әйтпесе `Rejected` шығарады. Монета блок жасалғанда ғана ауысады.
14. Екі клиент бір `chain2.json`-ды қолданады. Мәзірден әрекет таңдалған сайын файл қайта оқылады, сондықтан жаңа блок бірден көрінеді.

## Statement of contribution (last page, the same text)

Claude Code маған қалдырған бөліктердің бәрін өзім жаздым: `artificial`, `generated`, `bot`, `llm`, `assistant`, `[AI]` белгілері жоқ код жолдарын және барлық түсіндірмелерді. Белгісі бар жолдарды, тесттерді және README мен PROMPTS.md-дегі Assignment 2 бөлімдерін Claude Code жазды. Ол сондай-ақ алгоритмдерді түсіндірді, кодымды тексерді, қателерін түзетті, commit-терді жасады, түсіндірмелерімді ағылшыншаға аударды және есепті жинады.
