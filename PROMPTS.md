Prompts

Tool: Claude (chat on claude.ai), 18–19 December 2026. Below are my requests, in short form, and what I received.

Start
I uploaded the assignment PDF and asked what has to be done in the assignment. Received a summary of the tasks, rules and grading. (Note: section 1.5 says the document must not be given to a machine; I did this at the start before I knew the rule.)
Asked how to create a public GitHub repository, clone it and make the branch assignment-1. Received Git commands.
Asked why python was not found in the terminal. Received help to add Python to PATH.
Asked how to create the project folders (myhash, blockchain, tests) and a .gitignore.

Task 1 — SHA-256
Asked to explain each part of SHA-256: constants H0 and K, rotr and helper functions, padding, the 64 rounds, the hex result. Received explanations and formulas only, no code.
Asked to check my SHA-256 code. Claude tested it against the published values and said it works; it pointed out that the function must also accept bytes, that the avalanche effect is missing, and that input() should not be inside the library.
Asked to explain how to accept bytes (isinstance) and how to count changed bits (int, XOR, count of 1s). Received the idea only; I wrote bit_difference and the bytes check myself.
Asked whether to delete the demo block at the end of sha256.py. Answer: yes.
Tests for the hash
Claude wrote two tests in tests/test_sha256.py (empty string, "abc") and the test class lines. They are marked [AI] and were committed separately with Claude as the author. I wrote the tests for 56 characters, bytes and the avalanche effect.
Claude reminded me to keep the [AI] marks when I had removed them, and to fix the import line.

Task 2 — Merkle tree
Asked to explain how the Merkle tree, the Merkle root and the Merkle proof work. Received the algorithm and an example with "a", "b", "c". I wrote merkle_root and merkle_proof.
Claude wrote verify_proof_synthetic (8 lines, marked synthetic, committed separately with Claude as the author).
Asked for help to split the Merkle commits correctly (my code and Claude's code in separate commits). Received Git and PowerShell commands.

Task 3 — Blocks and the shared file
Asked to explain the block structure, the header hash, the genesis block and the shared chain.json. Received a description of the functions to write; no code.
Asked to check block.py. Claude said it was correct and explained that Python lists are passed by reference, so I added records = list(records) myself.
Asked to check chain.py and tests/test_chain.py. Both were correct.

Task 4 — Mining
Asked to explain Proof of Work and how to write mine. Received steps only; I wrote the code and the search loop.
Asked to check mine and how to put it together with the rest of chain.py.
Asked to check my mining tests.

Task 5 — Verify
Asked which checks verify must do and in which order. Received the list of checks; I wrote the code.
Asked to check verify and the verify tests.

Task 6 — Console client
Asked what the menu and its functions should contain. Received a description; I wrote main.py.
Asked to check main.py.
Demonstration and submission
Asked how to run the demonstration with two clients and how to put two terminals side by side.
Asked Claude to collect and rename my screenshots (taken from my own program).
Claude drafted the README; I checked it.
Asked Claude to remind me of my requests for this file (PROMPTS.md).

Assignment 2

Tool: Claude Code (terminal), 27 December 2026. This section was written by Claude Code from the conversation; the requests are shortened and translated from Kazakh.

Start
Uploaded the assignment PDF to Claude Code and asked how to do the assignment. Received a summary of the rules and tasks and a work plan. (Note: section 1.5 says the document must not be given to a machine.)
Asked to open the branch assignment-2. Claude Code created and pushed it.
Asked to check .gitignore after I added the wallet and new chain files. It was correct.

Task 1 - RSA
Received explanations in words, with small number examples, of modular exponentiation, the Euclidean algorithm, the modular inverse, Miller-Rabin, key generation, and encrypt/decrypt. No code was received.
Asked to check each function after writing it. All gave correct results. For is_prime Claude Code advised using random instead of secrets.
Asked to tidy rsa.py. Claude Code deleted an unused import and adjusted blank lines; it wrote no code lines.
Asked for help with Git errors (wrong folder in the terminal), then asked Claude Code to make the commits. It ran the three Task 1 commits, so it is shown as their committer.

Task 2 - Digital signature
Received an explanation in words of sign and verify with a small number example. No code was received. I wrote both functions; Claude Code tested them, moved the file to the right folder and made the commit.

Task 3 - Accounts and wallets
Agreed to let Claude Code write a part of this task. It wrote blockchain/wallet_files_generated.py (reading and writing the wallet file) and later removed its short address function from it.
Sent my wallet.py for checking. create_account and balance were correct, but my load_wallet and save_wallet repeated the helpers of Claude Code, so they were left out. Asked Claude Code to connect its helpers instead: 3 lines in wallet.py marked artificial.

Task 4 - Transactions and UTXO
Received a step-by-step description in words of transaction_id, new_transaction, faucet, sign_transaction and transfer. Sent my code and asked Claude Code to check it, save it to the file and connect it with the other modules. It added 1 import line marked generated, tested the code and made the commits.
Received the list and order of the checks for utxo.py in words and sent my apply_transaction and check_transaction for checking. The eight rules worked; Claude Code found that two waiting unstakes could remove all locked coins and that the type was not compared with the locked outputs. Asked it to fix this: 10 lines in utxo.py marked generated.
Asked how to write stake and unstake. Received an explanation in words based on my transfer function; I wrote both and Claude Code tested them.

Task 5 - Proof of Stake
Received the steps of get_stakes and choose_validator in words; I wrote both and Claude Code tested them.
Asked how to write the block functions and then asked Claude Code to write them. It wrote only a part: blockchain/block_tools_generated.py (block hash, block signature, genesis transaction), 12 lines marked bot.
Received the steps of create_block and create_genesis in words; I wrote both. Claude Code added the 2 missing imports in pos_block.py, marked bot.
Received the steps of build_utxo and add_block in words; I wrote both. Claude Code found that I had swapped the arguments of apply_transaction. Asked it to fix this and add the missing imports: 6 lines in pos_chain.py marked bot.

Task 6 - Full verification
Received the list and order of the checks in words; I wrote check_chain. Claude Code found that I had passed the arguments of verify in the wrong order. It fixed this line, added the missing imports and wrote check_total_llm: 13 lines in pos_verify.py marked llm. It also tested the four attacks.
Asked how to check the faucet and reward rules. Received an explanation in words of where the checks go; I wrote them and Claude Code put them into the file and tested them.

Task 7 - Console client and explorer
Agreed to let Claude Code write the display part. It wrote blockchain/view_generated.py (screens for blocks, transactions and accounts, reading and writing the chain file), 85 lines marked assistant.
Received the steps of the menu and the actions in words and sent my main2.py for checking. Claude Code found wrong module names in the imports and wrong arguments in the calls of transfer, stake and unstake, and fixed them: 12 lines in main2.py marked assistant. It ran the demonstration steps to test the program.

Task 5 - 100-block experiment
Asked how to write experiment.py. I wrote 6 lines (three accounts, wallet, chain, first block) from models that Claude Code pointed to in main2.py. Then asked Claude Code to write the rest: 23 lines marked bot (imports, stakes, the loop over 100 blocks, printing the result).

Task 6 - Four attacks
Agreed to let Claude Code write a part of attacks.py. It wrote the imports, the double spend and the wrong validator attack: 14 lines marked llm.
Asked Claude Code to correct my attempt at the changed amount attack; it rewrote these 3 lines (marked llm, 16 lines in the file in total). I sent the forged signature attack, 4 lines; Claude Code put it into the file.

Final parts
Asked Claude Code to do everything it is allowed to do. It wrote the waiting list and Merkle proof screens (marked assistant, 16 lines in main2.py in total), tests/test_assignment2_generated.py (44 lines marked [AI]) and the Assignment 2 section of the README. It also copied my own screenshots into report/screenshots and named them.

Report
Asked Claude Code to write the explanations; it refused and asked me questions about every task instead. I answered them in Kazakh, and the answers were saved unchanged in report/draft-2.md. I chose the code snippets from the options that Claude Code listed. It wrote the text of the statement of contribution from my answer and the Git history, and I confirmed it. It also filled the tables, translated the explanations into English and made the PDF.
